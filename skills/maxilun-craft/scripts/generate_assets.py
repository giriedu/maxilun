#!/usr/bin/env python3
"""generate_assets.py - Batch visual asset manifest planner & CLI image generator for maxilun-craft.

Zero external dependencies (Python stdlib only). Supports:
  --plan        Validate manifest and output parallel-ready asset briefs for host-native
                image generators (e.g. Antigravity image-generator subagent) with zero network calls.
  --generate    Generate all manifest images concurrently using GEMINI_API_KEY (Imagen 3) or
                OPENAI_API_KEY (gpt-image-1) from environment variables into a workspace-confined directory.
  --self-test   Deterministic offline verification (manifest validation, path-confinement, plan output).

Usage:
  generate_assets.py --manifest .maxilun/assets-manifest.json --plan
  generate_assets.py --manifest .maxilun/assets-manifest.json --out public/images --generate
  generate_assets.py --self-test
"""

from __future__ import annotations

import argparse
import base64
import concurrent.futures
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Tuple

ALLOWED_ASPECTS = {"1:1", "3:4", "4:3", "4:5", "16:9", "21:9", "9:16"}
OPENAI_SIZES = {
    "1:1": "1024x1024",
    "3:4": "1024x1536",
    "4:5": "1024x1536",
    "9:16": "1024x1536",
    "4:3": "1536x1024",
    "16:9": "1536x1024",
    "21:9": "1536x1024",
}
SAFE_FILENAME_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{0,80}\.(?:png|webp|jpg|jpeg)$")


def resolve_confined_path(root: Path, rel_path: str) -> Path:
    """Resolve output path strictly inside workspace root (blocks traversal)."""
    root_res = root.resolve()
    candidate = (root_res / rel_path).resolve()
    try:
        candidate.relative_to(root_res)
    except ValueError as exc:
        raise ValueError(f"Output path escapes workspace root: {rel_path}") from exc
    return candidate


def validate_manifest(data: Dict[str, Any]) -> Tuple[str, List[Dict[str, Any]]]:
    """Validate unified style_anchor and slot definitions."""
    if not isinstance(data, dict):
        raise ValueError("Manifest root must be a JSON object")
    style_anchor = str(data.get("style_anchor", "")).strip()
    if len(style_anchor) < 16:
        raise ValueError("Manifest requires a cohesive 'style_anchor' (>= 16 chars) shared across all assets")
    slots = data.get("assets")
    if not isinstance(slots, list) or not slots:
        raise ValueError("Manifest 'assets' must be a non-empty list")
    if len(slots) > 12:
        raise ValueError("Manifest batch size capped at 12 assets per run")

    seen_files = set()
    normalized: List[Dict[str, Any]] = []
    for idx, item in enumerate(slots):
        if not isinstance(item, dict):
            raise ValueError(f"Asset #{idx + 1} must be an object")
        filename = str(item.get("filename", "")).strip()
        if not SAFE_FILENAME_RE.match(filename):
            raise ValueError(f"Unsafe or invalid asset filename: {filename!r}")
        if filename in seen_files:
            raise ValueError(f"Duplicate filename in manifest: {filename}")
        seen_files.add(filename)

        prompt = str(item.get("prompt", "")).strip()
        if len(prompt) < 12:
            raise ValueError(f"Asset {filename} requires a descriptive 'prompt' (>= 12 chars)")

        aspect = str(item.get("aspect_ratio", "16:9")).strip()
        if aspect not in ALLOWED_ASPECTS:
            raise ValueError(f"Asset {filename} unsupported aspect_ratio {aspect!r}; allowed: {sorted(ALLOWED_ASPECTS)}")

        alt = str(item.get("alt", "")).strip()
        if not alt:
            raise ValueError(f"Asset {filename} missing accessible 'alt' text")

        role = str(item.get("role", "section")).strip()
        full_prompt = f"{style_anchor}. Subject: {prompt}. No text watermarks, crisp composition."
        normalized.append({
            "filename": filename,
            "role": role,
            "aspect_ratio": aspect,
            "alt": alt,
            "prompt": prompt,
            "composed_prompt": full_prompt,
        })
    return style_anchor, normalized


def detect_provider() -> str | None:
    if os.environ.get("GEMINI_API_KEY"):
        return "gemini"
    if os.environ.get("OPENAI_API_KEY"):
        return "openai"
    return None


def _generate_gemini(prompt: str, aspect: str, api_key: str) -> bytes:
    url = "https://generativelanguage.googleapis.com/v1beta/models/imagen-3.0-generate-002:predict"
    payload = json.dumps({
        "instances": [{"prompt": prompt}],
        "parameters": {"sampleCount": 1, "aspectRatio": aspect if aspect != "21:9" else "16:9"},
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    preds = body.get("predictions") or []
    if not preds or "bytesBase64Encoded" not in preds[0]:
        raise RuntimeError("Gemini Imagen response did not contain image bytes")
    return base64.b64decode(preds[0]["bytesBase64Encoded"])


def _generate_openai(prompt: str, aspect: str, api_key: str) -> bytes:
    url = "https://api.openai.com/v1/images/generations"
    payload = json.dumps({
        "model": "gpt-image-1",
        "prompt": prompt,
        "size": OPENAI_SIZES.get(aspect, "1536x1024"),
        "n": 1,
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    items = body.get("data") or []
    if not items or "b64_json" not in items[0]:
        raise RuntimeError("OpenAI image response did not contain b64_json")
    return base64.b64decode(items[0]["b64_json"])


def generate_batch(
    assets: List[Dict[str, Any]],
    out_dir: Path,
    workspace_root: Path,
    provider: str,
) -> List[Dict[str, Any]]:
    confined_out = resolve_confined_path(workspace_root, str(out_dir))
    confined_out.mkdir(parents=True, exist_ok=True)
    api_key = os.environ.get("GEMINI_API_KEY" if provider == "gemini" else "OPENAI_API_KEY", "")
    if not api_key:
        raise RuntimeError(f"Missing API key environment variable for provider '{provider}'")

    def _run_one(item: Dict[str, Any]) -> Dict[str, Any]:
        target = resolve_confined_path(confined_out, item["filename"])
        raw = (
            _generate_gemini(item["composed_prompt"], item["aspect_ratio"], api_key)
            if provider == "gemini"
            else _generate_openai(item["composed_prompt"], item["aspect_ratio"], api_key)
        )
        target.write_bytes(raw)
        return {
            "filename": item["filename"],
            "path": str(target),
            "bytes": len(raw),
            "role": item["role"],
            "alt": item["alt"],
            "status": "generated",
        }

    results: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, len(assets))) as pool:
        futs = [pool.submit(_run_one, item) for item in assets]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())
    return sorted(results, key=lambda r: r["filename"])


def run_self_test() -> int:
    sample = {
        "style_anchor": "Sunlit editorial coastal photography, warm natural daylight, crisp turquoise and sand palette, high-craft composition",
        "assets": [
            {
                "filename": "hero-coast.png",
                "role": "hero",
                "aspect_ratio": "16:9",
                "alt": "Aerial coastal horizon at golden hour with clear space on the left for hero copy",
                "prompt": "Wide coastal cliffs overlooking calm blue ocean with sunlit boats on the right and open bright sky on the left",
            },
            {
                "filename": "card-island.png",
                "role": "card",
                "aspect_ratio": "4:3",
                "alt": "Wooden pier reaching over clear tropical lagoon water",
                "prompt": "Minimal timber jetty extending over clear turquoise bay water in morning light",
            },
        ],
    }
    anchor, normalized = validate_manifest(sample)
    assert len(normalized) == 2 and anchor in normalized[0]["composed_prompt"]

    # Path traversal must be rejected
    with tempfile.TemporaryDirectory() as tmpd:
        root = Path(tmpd)
        try:
            resolve_confined_path(root, "../outside.png")
            raise AssertionError("Traversal path should have failed")
        except ValueError:
            pass
        safe_p = resolve_confined_path(root, "public/images/hero-coast.png")
        assert str(safe_p).startswith(str(root.resolve()))

    # Invalid filename must be rejected
    try:
        validate_manifest({
            "style_anchor": sample["style_anchor"],
            "assets": [{"filename": "../evil.png", "prompt": "Invalid path test prompt", "alt": "bad"}],
        })
        raise AssertionError("Invalid filename should have failed")
    except ValueError:
        pass

    print("generate_assets.py self-test PASSED (manifest validation, style anchor lock, workspace confinement)")
    return 0


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description="Maxilun Craft batch visual asset planner & CLI generator")
    parser.add_argument("--manifest", help="Path to assets-manifest.json")
    parser.add_argument("--out", default="public/images", help="Workspace-relative output directory")
    parser.add_argument("--workspace", default=".", help="Workspace root directory for confinement")
    parser.add_argument("--plan", action="store_true", help="Print parallel-ready briefs without network calls")
    parser.add_argument("--generate", action="store_true", help="Generate images via GEMINI_API_KEY or OPENAI_API_KEY")
    parser.add_argument("--provider", choices=["auto", "gemini", "openai"], default="auto")
    parser.add_argument("--self-test", action="store_true", help="Run offline self-test")
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    if not args.manifest:
        parser.error("--manifest is required unless --self-test is used")

    manifest_path = Path(args.manifest)
    if not manifest_path.is_file():
        print(f"Manifest not found: {manifest_path}", file=sys.stderr)
        return 2

    try:
        raw = json.loads(manifest_path.read_text(encoding="utf-8"))
        style_anchor, assets = validate_manifest(raw)
    except Exception as exc:
        print(f"Invalid manifest: {exc}", file=sys.stderr)
        return 1

    workspace_root = Path(args.workspace).resolve()
    try:
        out_resolved = resolve_confined_path(workspace_root, args.out)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.plan or not args.generate:
        plan = {
            "mode": "plan",
            "style_anchor": style_anchor,
            "output_dir": str(out_resolved),
            "detected_cli_provider": detect_provider() or "none (use host-native image-generator subagent in parallel)",
            "batch_count": len(assets),
            "assets": [
                {
                    "filename": a["filename"],
                    "target_path": str(out_resolved / a["filename"]),
                    "role": a["role"],
                    "aspect_ratio": a["aspect_ratio"],
                    "alt": a["alt"],
                    "prompt": a["composed_prompt"],
                }
                for a in assets
            ],
        }
        print(json.dumps(plan, indent=2, ensure_ascii=True))
        return 0

    provider = detect_provider() if args.provider == "auto" else args.provider
    if not provider:
        print(
            "No CLI image provider key found (GEMINI_API_KEY or OPENAI_API_KEY). "
            "Use --plan and dispatch parallel calls to the host-native image-generator subagent, "
            "or fall back to Tier 3 (maxilun-blender) / Tier 4 (multi-layer SVG).",
            file=sys.stderr,
        )
        return 2

    try:
        generated = generate_batch(assets, Path(args.out), workspace_root, provider)
    except (urllib.error.URLError, RuntimeError, ValueError) as exc:
        print(f"Asset generation failed: {exc}", file=sys.stderr)
        return 1

    print(json.dumps({"provider": provider, "generated": generated}, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

