#!/usr/bin/env python3
"""canvas_gate - mechanical purity and geometry auditor for FigCraft MCP documents and batch payloads.

Part of maxilun-figcraft. Zero external dependencies (Python stdlib only).

Usage:
  python scripts/canvas_gate.py <inspect-or-batch.json> [--register showcase|utility] [--json] [--strict]
  python scripts/canvas_gate.py --selftest

Audits FigCraft `inspect_document` JSON, `get_node` subtree JSON, or `batch` payload JSON
for BOTH geometric defects (child/text clipping, illustration-text collision) AND visual slop
(paper-archive wireframes, AI Dribbble bubble-card templates, pastel icon-box soup CMP-021,
colored glow shadows, greeting headlines, system fallback fonts like Segoe UI/Consolas,
serif dashboards, monospace label spam, iconless nav rails, robotic placeholders, and
cloned skill-example names/titles).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

E, W, I = "error", "warn", "info"

EMOJI_RX = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF"
    "\U00002B50\U00002B06\U00002705\U0000274C\U00002728\U000026A1]"
)

PAPER_CREAM_HEXES = {
    "#FBF9F5", "#F3EFE8", "#FAF8F5", "#F5F0E6", "#F7F3EB",
    "#F9F6F0", "#F4EFE6", "#EFEAE0", "#FDFBF7", "#F6F1E7",
}

EDITORIAL_SERIFS = (
    "merriweather", "georgia", "times new roman", "newsreader",
    "source serif", "literata", "bitter", "lora", "pt serif",
    "playfair", "libre baskerville", "eb garamond", "crimson",
    "fraunces", "instrument serif", "spectral", "gelasio",
)

SYSTEM_FALLBACK_FONTS = (
    "segoe ui", "arial", "helvetica", "tahoma", "verdana",
    "calibri", "consolas", "courier new", "ms sans serif",
)

SATURATED_DEFAULTS = (
    "inter", "roboto", "open sans", "poppins", "montserrat",
    "lato", "nunito", "nunito sans", "space grotesk", "urbanist",
    "jetbrains mono", "fira code", "space mono",
)

MONO_FAMILIES = (
    "mono", "courier", "consolas", "cousine", "menlo", "monaco",
    "fira code", "inconsolata", "source code", "hack",
)

PLACEHOLDER_RX = re.compile(
    r"\b(?:lorem\s+ipsum|john\s+doe|jane\s+doe|example@(?:email|example)\.com|"
    r"contoh\s+(?:siswa|alumni|wali|pengguna|user|guru|sekolah|warga|pasien|pelanggan)\s+[a-z0-9]\b|"
    r"(?:siswa|user|pengguna|item|produk)\s+[a-d1-4]\b|"
    r"08\d{2}-x{3,}-x{3,})\b|\(placeholder\)",
    re.I,
)

GREETING_HEADLINE_RX = re.compile(
    r"^(?:selamat\s+(?:pagi|siang|sore|malam|datang)|good\s+(?:morning|afternoon|evening)|"
    r"welcome\s+back|halo,\s+[A-Z]|hi,\s+[A-Z])",
    re.I,
)

FLAT_WIREFRAME_COPY_RX = re.compile(
    r"tidak ada bayangan|tanpa bayangan|kop surat|kertas folio|no drop shadow",
    re.I,
)

OPERATIONAL_UI_RX = re.compile(
    r"\b(?:admin|dashboard|dasbor|operator|panel|agenda|surat|siswa|sekolah|"
    r"layanan|verifikasi|laporan|tabel|rekap|anggaran|transaksi|kasir|antrean|"
    r"formulir|pengajuan|tanda terima|beranda|nav|sidebar|rail|inspektur)\b",
    re.I,
)

LEGIT_MONO_RX = re.compile(
    r"^(?:[A-Z]{1,5}[-_/]\d[\w-]*|\d[\d.,:/%\s-]*|Rp\.?\s*[\d.,]+|"
    r"\d{1,2}\s+[A-Za-z]{3,4}\s+\d{2,4}(?:\s*,?\s*\d{2}[:.]\d{2})?|"
    r"[\w.-]+\.(?:pdf|xlsx?|csv|png|jpe?g|docx?)|#[0-9a-fA-F]{3,8}|"
    r"08[\d\s-]{6,}|\+?62[\d\s-]{6,})$",
    re.I,
)

CHART_HINT_RX = re.compile(
    r"\b(?:chart|grafik|sparkline|donut|radial|gauge|arc|bar\s*chart|histogram|"
    r"trend|tren|pipeline|funnel|heatmap|distribusi|ring\s*chart|progress\s*ring|"
    r"series|plot|visualisasi|volume\s+layanan|komposisi)\b",
    re.I,
)

INTENTIONAL_OVERFLOW_NAME_RX = re.compile(
    r"\b(?:lekuk|notch|cutout|decor|ornamen|lingkar|ring|bg|backdrop|mask|bleed)\b",
    re.I,
)

SPEC_BOARD_RX = re.compile(
    r"\b(?:arah desain|design system|style\s*guide|tokens?|states?|state\s*matrix|component\s*kit|kondisi\s*ui)\b",
    re.I,
)

# Recycled verbatim examples from earlier skill docs that indicate template cloning instead of fresh design.
CLONED_SKILL_TOKENS = (
    "raka pratama", "nadia kusuma", "dina kartika", "hendra wijaya",
    "volume layanan 7 hari", "antrean layanan hari ini",
)


def _color_to_rgba(color: Any) -> Tuple[float, float, float, float] | None:
    """Parse '#RRGGBB', '#RRGGBBAA', or {'r','g','b','a'} dict into 0..1 RGBA."""
    if isinstance(color, dict) and {"r", "g", "b"}.issubset(color.keys()):
        return (
            float(color.get("r", 0.0)),
            float(color.get("g", 0.0)),
            float(color.get("b", 0.0)),
            float(color.get("a", 1.0)),
        )
    if isinstance(color, str) and color.strip().startswith("#"):
        hx = color.strip().lstrip("#")
        if len(hx) == 3:
            hx = "".join(c * 2 for c in hx) + "FF"
        elif len(hx) == 6:
            hx += "FF"
        if len(hx) == 8:
            try:
                return (
                    int(hx[0:2], 16) / 255.0,
                    int(hx[2:4], 16) / 255.0,
                    int(hx[4:6], 16) / 255.0,
                    int(hx[6:8], 16) / 255.0,
                )
            except ValueError:
                return None
    return None


def _norm_hex(color: Any) -> str:
    if isinstance(color, str) and color.startswith("#"):
        return color.strip().upper()[:7]
    rgba = _color_to_rgba(color)
    if rgba:
        r, g, b, _ = rgba
        return f"#{int(round(r * 255)):02X}{int(round(g * 255)):02X}{int(round(b * 255)):02X}"
    return ""


def _rgb_sat_val(rgba: Tuple[float, float, float, float]) -> Tuple[float, float]:
    r, g, b, _ = rgba
    mx, mn = max(r, g, b), min(r, g, b)
    sat = 0.0 if mx == 0 else (mx - mn) / mx
    return sat, mx


def _is_pastel_tint(color: Any) -> bool:
    """Light tinted fill typical of CMP-021 pastel icon squares (high luminance, visible tint, not pure white/gray)."""
    rgba = _color_to_rgba(color)
    if not rgba:
        return False
    r, g, b, a = rgba
    if a < 0.08:
        return False
    mx, mn = max(r, g, b), min(r, g, b)
    chroma = mx - mn
    # Pastel tint: bright (mx >= 0.85), clearly tinted (chroma >= 0.05), not heavily saturated
    return mx >= 0.85 and 0.05 <= chroma <= 0.42 and mn >= 0.55


def _extract_fills(node: Dict[str, Any]) -> List[Dict[str, Any]]:
    fills: List[Dict[str, Any]] = []
    raw_fills = node.get("fills")
    if isinstance(raw_fills, list):
        for f in raw_fills:
            if isinstance(f, dict):
                fills.append(f)
            elif isinstance(f, str):
                fills.append({"type": "solid", "color": f})
    raw_fill = node.get("fill")
    if isinstance(raw_fill, str):
        fills.append({"type": "solid", "color": raw_fill})
    elif isinstance(raw_fill, dict):
        fills.append(raw_fill)
    return fills


def _normalize_batch_to_tree(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Convert a FigCraft MCP `batch` payload into a pseudo-document tree so it can be audited pre-flight."""
    nodes_by_ref: Dict[str, Dict[str, Any]] = {}
    roots: List[Dict[str, Any]] = []

    def build_node(item: Dict[str, Any], idx: int) -> Dict[str, Any]:
        params = item.get("params", item) if "params" in item else item
        props = params.get("props", {}) if isinstance(params.get("props"), dict) else {}
        ntype = str(params.get("type") or item.get("type") or "frame").upper()
        node: Dict[str, Any] = {
            "id": item.get("as") or f"step-{idx}",
            "name": params.get("name") or props.get("name") or f"Node_{idx}",
            "type": ntype,
            "x": params.get("x", props.get("x")),
            "y": params.get("y", props.get("y")),
            "width": params.get("width", props.get("width")),
            "height": params.get("height", props.get("height")),
            "fills": _extract_fills(props) or _extract_fills(params),
            "strokes": props.get("strokes") or params.get("strokes") or [],
            "effects": props.get("effects") or params.get("effects") or [],
            "cornerRadius": props.get("cornerRadius", params.get("cornerRadius")),
            "layout": props.get("layout", params.get("layout")),
            "fontFamily": props.get("fontFamily", params.get("fontFamily")),
            "fontStyle": props.get("fontStyle", params.get("fontStyle")),
            "fontSize": props.get("fontSize", params.get("fontSize")),
            "characters": params.get("text") or params.get("characters") or props.get("characters"),
            "children": [],
        }
        for ci, child in enumerate(params.get("children") or []):
            if isinstance(child, dict):
                node["children"].append(build_node(child, ci))
        return node

    for idx, cmd in enumerate(payload.get("commands", [])):
        if not isinstance(cmd, dict):
            continue
        cname = str(cmd.get("command") or cmd.get("action") or "").lower()
        if cname != "node.create":
            continue
        node = build_node(cmd, idx)
        if cmd.get("as"):
            nodes_by_ref[str(cmd["as"])] = node
        parent = (cmd.get("params") or {}).get("parent")
        if isinstance(parent, dict) and "$ref" in parent and str(parent["$ref"]) in nodes_by_ref:
            nodes_by_ref[str(parent["$ref"])]["children"].append(node)
        else:
            roots.append(node)

    return {"name": payload.get("label", "batch-payload"), "pages": [{"id": 1, "name": "Page 1", "children": roots}]}


def _extract_pages(doc: Dict[str, Any]) -> List[Dict[str, Any]]:
    if "commands" in doc and isinstance(doc["commands"], list):
        doc = _normalize_batch_to_tree(doc)
    if "pages" in doc and isinstance(doc["pages"], list):
        return doc["pages"]
    if "children" in doc and isinstance(doc["children"], list):
        return [{"id": doc.get("id", 1), "name": doc.get("name", "Subtree"), "children": [doc]}]
    return []


def _walk(node: Dict[str, Any]) -> Iterable[Dict[str, Any]]:
    yield node
    for child in node.get("children") or []:
        if isinstance(child, dict):
            yield from _walk(child)


def _walk_with_parent(node: Dict[str, Any], parent: Dict[str, Any] | None = None) -> Iterable[Tuple[Dict[str, Any], Dict[str, Any] | None]]:
    yield node, parent
    for child in node.get("children") or []:
        if isinstance(child, dict):
            yield from _walk_with_parent(child, node)


def _layout_mode(node: Dict[str, Any]) -> str:
    lay = node.get("layout")
    if isinstance(lay, dict):
        return str(lay.get("mode") or "").lower()
    return str(lay or "").lower()


def _max_radius(val: Any) -> float:
    if isinstance(val, (int, float)):
        return float(val)
    if isinstance(val, list):
        nums = [float(x) for x in val if isinstance(x, (int, float))]
        return max(nums) if nums else 0.0
    return 0.0


def _has_vector_descendant(node: Dict[str, Any]) -> bool:
    for d in _walk(node):
        if str(d.get("type", "")).upper() in ("VECTOR", "BOOLEAN_OPERATION", "STAR", "POLYGON"):
            return True
    return False


def _has_text_descendant(node: Dict[str, Any]) -> bool:
    for d in _walk(node):
        if str(d.get("type", "")).upper() == "TEXT":
            return True
    return False


def _frame_has_chart_signal(frame: Dict[str, Any]) -> bool:
    bar_heights: List[float] = []
    for n in _walk(frame):
        name = str(n.get("name") or "")
        ntype = str(n.get("type") or "").upper()
        if CHART_HINT_RX.search(name):
            return True
        if ntype == "ELLIPSE":
            w = float(n.get("width") or 0)
            h = float(n.get("height") or 0)
            if w >= 48 and h >= 48:
                return True
        if ntype in ("RECTANGLE", "FRAME"):
            w = float(n.get("width") or 0)
            h = float(n.get("height") or 0)
            if 6 <= w <= 42 and 14 <= h <= 220 and not n.get("children"):
                bar_heights.append(round(h, 1))
    return len(bar_heights) >= 4 and len(set(bar_heights)) >= 3


def _boxes_overlap(a: Tuple[float, float, float, float], b: Tuple[float, float, float, float], pad: float = 4.0) -> bool:
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    if aw <= 0 or ah <= 0 or bw <= 0 or bh <= 0:
        return False
    return (ax + pad < bx + bw) and (bx + pad < ax + aw) and (ay + pad < by + bh) and (by + pad < ay + ah)


def audit_document(doc: Dict[str, Any], register: str = "showcase") -> Dict[str, Any]:
    pages = _extract_pages(doc)
    findings: List[Dict[str, Any]] = []

    def add(rule: str, level: str, node_name: str, message: str, fix: str, sample: str = "") -> None:
        findings.append({
            "rule": rule,
            "level": level,
            "node": node_name,
            "message": message,
            "fix": fix,
            "sample": sample[:110],
        })

    all_nodes: List[Dict[str, Any]] = []
    top_frames: List[Dict[str, Any]] = []
    for page in pages:
        for child in page.get("children") or []:
            if isinstance(child, dict):
                top_frames.append(child)
                all_nodes.extend(_walk(child))

    if not all_nodes:
        add("empty-canvas", W, "document", "no canvas layers found to audit",
            "pass inspect_document JSON, get_node subtree JSON, or a non-empty batch payload")
        return {"register": register, "nodes_scanned": 0, "errors": 0, "warnings": 1, "findings": findings}

    all_text_nodes = [n for n in all_nodes if str(n.get("type", "")).upper() == "TEXT"]
    all_text_blob = " ".join(f"{n.get('name', '')} {n.get('characters', '')}" for n in all_nodes)
    is_operational_app = bool(OPERATIONAL_UI_RX.search(all_text_blob))

    # 1. Paper-archive warm-cream palette lock
    cream_frames: List[str] = []
    for fr in top_frames:
        for fl in _extract_fills(fr):
            hx = _norm_hex(fl.get("color"))
            if hx in PAPER_CREAM_HEXES:
                cream_frames.append(f"{fr.get('name', fr.get('id'))} ({hx})")
                break
    flat_copy_hits = [
        (str(n.get("name", "")), str(n.get("characters", "")))
        for n in all_text_nodes
        if FLAT_WIREFRAME_COPY_RX.search(str(n.get("characters") or ""))
    ]
    if cream_frames or flat_copy_hits:
        sample = ", ".join(cream_frames[:3]) or (flat_copy_hits[0][1] if flat_copy_hits else "")
        add(
            "paper-archive-slop",
            E if (len(cream_frames) >= 2 or (cream_frames and is_operational_app) or flat_copy_hits) else W,
            cream_frames[0] if cream_frames else flat_copy_hits[0][0],
            f"warm-cream paper-archive canvas lock detected ({len(cream_frames)} root frame(s) in cream hex"
            + (f", {len(flat_copy_hits)} flat-paper rule cue(s)" if flat_copy_hits else "")
            + ")",
            "derive a crisp neutral canvas ground from the product Origin; never copy hardcoded #FBF9F5/#F3EFE8 paper-archive presets",
            sample,
        )

    # 2. Typography, greeting headlines, placeholders, emojis, cloned examples
    serif_nodes: List[Tuple[str, str, str]] = []
    system_font_nodes: Dict[str, int] = {}
    saturated_fonts_seen: Dict[str, str] = {}
    mono_misuse: List[Tuple[str, str, str]] = []
    mono_total = 0
    placeholder_hits: List[Tuple[str, str]] = []
    greeting_hits: List[Tuple[str, str]] = []
    emoji_hits: List[Tuple[str, str]] = []
    cloned_hits: set[str] = set()

    for n in all_text_nodes:
        fname = str(n.get("name") or n.get("id") or "text")
        chars = str(n.get("characters") or "").strip()
        chars_low = chars.lower()
        ff = str(n.get("fontFamily") or "").strip()
        ff_low = ff.lower()
        fsize = float(n.get("fontSize") or 0)

        if any(s in ff_low for s in EDITORIAL_SERIFS):
            serif_nodes.append((fname, ff, chars))

        if ff_low in SYSTEM_FALLBACK_FONTS:
            system_font_nodes[ff] = system_font_nodes.get(ff, 0) + 1

        for sat in SATURATED_DEFAULTS:
            if ff_low == sat:
                saturated_fonts_seen.setdefault(ff, fname)

        if any(m in ff_low for m in MONO_FAMILIES):
            mono_total += 1
            if chars and not LEGIT_MONO_RX.match(chars) and len(chars) >= 3:
                mono_misuse.append((fname, ff, chars))

        if chars and PLACEHOLDER_RX.search(chars):
            placeholder_hits.append((fname, chars))

        if chars and fsize >= 18 and GREETING_HEADLINE_RX.search(chars):
            greeting_hits.append((fname, chars))

        if chars and EMOJI_RX.search(chars):
            emoji_hits.append((fname, chars))

        for tok in CLONED_SKILL_TOKENS:
            if tok in chars_low:
                cloned_hits.add(tok)

    for n in all_nodes:
        lname = str(n.get("name") or "")
        if re.search(r"\(placeholder\)", lname, re.I):
            placeholder_hits.append((lname, lname))

    if is_operational_app and serif_nodes:
        families = sorted({x[1] for x in serif_nodes})
        add(
            "serif-dashboard-cliche", E, serif_nodes[0][0],
            f"editorial serif typeface ({', '.join(families)}) used on {len(serif_nodes)} operational/app UI text node(s)",
            "use crisp modern UI grotesques installed on the host OS on app/admin UI; reserve serifs strictly for publishing/editorial brands",
            f"{serif_nodes[0][1]}: {serif_nodes[0][2]}",
        )

    if system_font_nodes:
        non_mono_sys = {k: v for k, v in system_font_nodes.items() if k.lower() != "consolas"}
        if non_mono_sys and sum(non_mono_sys.values()) >= max(3, int(len(all_text_nodes) * 0.25)):
            add(
                "system-fallback-font",
                E if register == "showcase" else W,
                "typography",
                f"uncrafted OS fallback font(s) used as primary design face: {', '.join(f'{k} ({v})' for k, v in sorted(non_mono_sys.items()))}",
                "probe installed host fonts first and choose a deliberate UI grotesque (e.g. Plus Jakarta Sans, DM Sans, IBM Plex Sans, Figtree, Public Sans, Instrument Sans, Hanken Grotesk, Manrope) instead of raw Segoe UI/Arial",
                ", ".join(sorted(non_mono_sys.keys())),
            )

    if saturated_fonts_seen:
        add(
            "saturated-default-font", W, next(iter(saturated_fonts_seen.values())),
            f"saturated default font(s) used: {', '.join(sorted(saturated_fonts_seen.keys()))}",
            "choose a deliberate UI grotesque grounded in the product Brief",
            ", ".join(sorted(saturated_fonts_seen.keys())),
        )

    if greeting_hits:
        add(
            "greeting-headline", E, greeting_hits[0][0],
            f"AI greeting headline used on screen ({greeting_hits[0][1]!r})",
            "name the workspace, place, or object (e.g. 'Antrean Persuratan', 'Daftar Legalisir') instead of greeting the user",
            greeting_hits[0][1],
        )

    if placeholder_hits:
        add(
            "robotic-placeholder-copy", E, placeholder_hits[0][0],
            f"{len(placeholder_hits)} robotic placeholder label(s)/name(s) found on canvas",
            "replace robotic placeholders with fresh locale-authentic names and a real geometric brand mark",
            ", ".join(x[1] for x in placeholder_hits[:4]),
        )

    if len(cloned_hits) >= 2:
        add(
            "skill-example-cloning", E, "copy",
            f"verbatim skill-example copy/names cloned onto canvas ({len(cloned_hits)} matches)",
            "invent fresh domain-authentic names, widget titles, and metrics specific to the target project instead of copying examples from skill docs",
            ", ".join(sorted(cloned_hits)[:4]),
        )

    if emoji_hits:
        add(
            "emoji-ui", E, emoji_hits[0][0],
            f"Unicode emoji found in {len(emoji_hits)} UI text node(s) (CMP-003)",
            "replace emoji glyphs with clean VECTOR SVG icon paths",
            emoji_hits[0][1],
        )

    mono_ratio = (mono_total / len(all_text_nodes)) if all_text_nodes else 0.0
    if len(mono_misuse) >= 4 or (len(all_text_nodes) >= 12 and mono_ratio > 0.30 and len(mono_misuse) >= 2):
        add(
            "mono-label-overuse", E, mono_misuse[0][0],
            f"monospace typeface abused on {len(mono_misuse)} non-ID label/eyebrow/prose node(s) ({mono_total}/{len(all_text_nodes)} text nodes are mono)",
            "use clean sentence-case UI sans-serif for eyebrows, headers, dates, and labels; reserve monospace strictly for raw IDs, agenda codes, and tabular figures",
            ", ".join(x[2] for x in mono_misuse[:4]),
        )
    elif len(mono_misuse) >= 2:
        add(
            "mono-label-overuse", W, mono_misuse[0][0],
            f"monospace typeface used on {len(mono_misuse)} non-ID label/eyebrow node(s)",
            "keep eyebrows and section titles in the UI sans-serif family",
            ", ".join(x[2] for x in mono_misuse[:3]),
        )

    # 3. Geometric integrity: child/text clipping AND text-illustration collisions
    clip_hits: List[Tuple[str, str, str]] = []
    overlap_hits: List[Tuple[str, str, str]] = []
    for fr in top_frames:
        for node, parent in _walk_with_parent(fr):
            if parent is None:
                continue
            lname = str(node.get("name") or node.get("id") or "")
            pname = str(parent.get("name") or parent.get("id") or "")
            ntype = str(node.get("type") or "").upper()
            if INTENTIONAL_OVERFLOW_NAME_RX.search(lname):
                continue
            pw, ph = float(parent.get("width") or 0), float(parent.get("height") or 0)
            nx, ny = float(node.get("x") or 0), float(node.get("y") or 0)
            nw, nh = float(node.get("width") or 0), float(node.get("height") or 0)
            if pw > 0 and ph > 0 and nw > 0 and nh > 0:
                if _has_text_descendant(node) or ntype == "TEXT":
                    if (ny + nh > ph + 2.0) or (nx + nw > pw + 2.0):
                        clip_hits.append((
                            f"{pname} -> {lname}",
                            f"child {nx:.0f},{ny:.0f} {nw:.0f}x{nh:.0f} exceeds parent {pw:.0f}x{ph:.0f}",
                            lname,
                        ))
        # Check sibling overlaps between TEXT/text-groups and non-text graphic/illustration frames
        # (applies to freeform frames AND absolute-positioned children inside auto-layout frames)
        for node in _walk(fr):
            children = [c for c in (node.get("children") or []) if isinstance(c, dict)]
            if len(children) < 2:
                continue
            text_kids = [
                c for c in children
                if (str(c.get("type") or "").upper() == "TEXT" or _has_text_descendant(c))
                and float(c.get("width") or 0) > 0 and float(c.get("height") or 0) > 0
            ]
            graphic_kids = [
                c for c in children
                if not _has_text_descendant(c)
                and str(c.get("type") or "").upper() in ("FRAME", "VECTOR", "GROUP")
                and not INTENTIONAL_OVERFLOW_NAME_RX.search(str(c.get("name") or ""))
                and float(c.get("width") or 0) >= 48 and float(c.get("height") or 0) >= 48
            ]
            for tk in text_kids:
                tbox = (float(tk.get("x") or 0), float(tk.get("y") or 0), float(tk.get("width") or 0), float(tk.get("height") or 0))
                for gk in graphic_kids:
                    gbox = (float(gk.get("x") or 0), float(gk.get("y") or 0), float(gk.get("width") or 0), float(gk.get("height") or 0))
                    if _boxes_overlap(tbox, gbox, pad=6.0):
                        overlap_hits.append((
                            str(node.get("name") or ""),
                            f"graphic '{gk.get('name')}' overlaps text '{tk.get('name')}'",
                            f"{gk.get('name')} x {tk.get('name')}",
                        ))

    if clip_hits:
        add(
            "text-or-child-clipping", E, clip_hits[0][0],
            f"{len(clip_hits)} text/content node(s) clipped or overflowing their parent frame bounds",
            "use sizingV='hug' on cards holding text or increase parent frame height so every line and row clears the bottom edge by >=12px",
            "; ".join(f"{h[0]} ({h[1]})" for h in clip_hits[:3]),
        )

    if overlap_hits:
        add(
            "text-illustration-overlap", E, overlap_hits[0][0],
            f"{len(overlap_hits)} graphic/illustration node(s) collide with text content",
            "separate copy and spot illustration into distinct horizontal Auto Layout columns (or reserve dedicated right-hand padding) so graphics never cover text",
            "; ".join(h[1] for h in overlap_hits[:2]),
        )

    # 4. Pastel rounded-square icon boxes (CMP-021)
    pastel_boxes: List[str] = []
    for n in all_nodes:
        if str(n.get("type") or "").upper() != "FRAME":
            continue
        w, h = float(n.get("width") or 0), float(n.get("height") or 0)
        if not (24 <= w <= 60 and 24 <= h <= 60 and abs(w - h) <= 6):
            continue
        if _has_text_descendant(n) or not _has_vector_descendant(n):
            continue
        for fl in _extract_fills(n):
            if fl.get("type") == "solid" and _is_pastel_tint(fl.get("color")):
                pastel_boxes.append(str(n.get("name") or n.get("id")))
                break
    if len(pastel_boxes) >= 3:
        add(
            "pastel-icon-box", E, pastel_boxes[0],
            f"{len(pastel_boxes)} icons wrapped inside pastel rounded-square boxes (CMP-021 AI template tell)",
            "place crisp monochrome or single-accent VECTOR icons directly on the card surface (or use a quiet hairline/neutral chip); drop rainbow pastel icon boxes",
            ", ".join(pastel_boxes[:5]),
        )

    # 5. Colored glow shadows & heavy muddy drop shadows + flat zero-depth check
    effects_count = 0
    bad_shadows: List[Tuple[str, str]] = []
    for n in all_nodes:
        effs = n.get("effects")
        if not isinstance(effs, list) or not effs:
            continue
        effects_count += len(effs)
        for ef in effs:
            if not isinstance(ef, dict):
                continue
            if "shadow" not in str(ef.get("type") or "").lower():
                continue
            rgba = _color_to_rgba(ef.get("color"))
            rad = float(ef.get("radius") or ef.get("blur") or 0)
            if rgba:
                sat, val = _rgb_sat_val(rgba)
                alpha = rgba[3]
                # Colored glow shadow (saturated hue shadow) or heavy muddy shadow
                if sat >= 0.45 and val >= 0.35 and alpha >= 0.14:
                    bad_shadows.append((str(n.get("name") or ""), f"colored glow shadow {_norm_hex(ef.get('color'))} a={alpha:.2f} r={rad:.0f}"))
                elif rad >= 24 and alpha >= 0.22:
                    bad_shadows.append((str(n.get("name") or ""), f"heavy muddy shadow a={alpha:.2f} r={rad:.0f}"))

    if bad_shadows:
        add(
            "colored-glow-shadow", E, bad_shadows[0][0],
            f"{len(bad_shadows)} colored glow or overly heavy muddy drop shadow(s) detected",
            "use whisper-light neutral/ground-tinted shadows (alpha <= 0.10, radius 8-18px) paired with crisp 1px hairline borders; ban glowing colored button/card shadows",
            "; ".join(f"{b[0]}: {b[1]}" for b in bad_shadows[:3]),
        )

    gradient_count = sum(
        1 for n in all_nodes
        for fl in _extract_fills(n)
        if "gradient" in str(fl.get("type") or "").lower()
    )
    max_r = max((_max_radius(n.get("cornerRadius")) for n in all_nodes), default=0.0)
    ui_frames = [f for f in top_frames if float(f.get("width") or 0) >= 320 and float(f.get("height") or 0) >= 480 and not SPEC_BOARD_RX.search(str(f.get("name") or ""))]
    if len(ui_frames) >= 1 and effects_count == 0 and gradient_count == 0 and max_r <= 12:
        add(
            "flat-wireframe-zero-depth",
            E if register == "showcase" else W,
            str(ui_frames[0].get("name", "canvas")),
            f"flat zero-depth wireframe: 0 effects, 0 gradients, max cornerRadius={max_r:g}px across {len(ui_frames)} UI frame(s)",
            "introduce clean visual hierarchy via subtle whisper-light elevation (alpha <= 0.08), crisp surface tonal steps, and a deliberate contrast anchor",
            f"effects=0, gradients=0, maxRadius={max_r:g}px",
        )

    # 6. Puffy bubble-card monotony (24px+ everywhere on operational UI)
    bubble_cards = [
        str(n.get("name") or "")
        for n in all_nodes
        if str(n.get("type") or "").upper() == "FRAME"
        and _max_radius(n.get("cornerRadius")) >= 20
        and float(n.get("width") or 0) >= 120
        and float(n.get("height") or 0) >= 60
        and not any(k in str(n.get("name") or "").lower() for k in ("button", "tombol", "pill", "badge", "chip", "search", "cari"))
    ]
    if is_operational_app and len(bubble_cards) >= 10:
        add(
            "bubble-radius-monotony", W, bubble_cards[0],
            f"{len(bubble_cards)} containers use puffy >=20px cornerRadius (reads as AI Dribbble bubble template)",
            "tighten operational workspace radii to crisp 10-16px cards and 6-10px controls with clean 1px hairlines; reserve >=20px only for a single outer sheet or mobile hero card",
            ", ".join(bubble_cards[:5]),
        )

    # 7. Iconless navigation rail / sidebar
    for n in all_nodes:
        if str(n.get("type") or "").upper() != "FRAME":
            continue
        lname = str(n.get("name") or "")
        if re.search(r"\b(?:rail|sidebar|navigasi|menu\s*kiri)\b", lname, re.I):
            nav_items = [
                d for d in _walk(n)
                if d is not n and str(d.get("type") or "").upper() == "FRAME"
                and re.match(r"^(?:nav|menu|item|link)\b", str(d.get("name") or ""), re.I)
            ]
            if len(nav_items) >= 4:
                with_icons = sum(1 for item in nav_items if _has_vector_descendant(item))
                if with_icons == 0:
                    add(
                        "zero-nav-icons", E, lname,
                        f"navigation sidebar '{lname}' has {len(nav_items)} nav items and 0 VECTOR icons",
                        "add consistent 16-20px VECTOR icons to every primary sidebar route",
                        f"{len(nav_items)} bare text nav items",
                    )

    # 8. Desktop dashboard: symmetric 3-card triad (LAY-008) & flat 4-col KPI strip without viz (LAY-017)
    for fr in top_frames:
        w = float(fr.get("width") or 0)
        fname = str(fr.get("name") or "")
        if SPEC_BOARD_RX.search(fname) or w < 1024:
            continue
        if re.search(r"\b(?:admin|dashboard|dasbor|agenda|panel|analitik|overview|monitoring|desktop)\b", fname, re.I):
            # Detect flat 4-col KPI strip with zero charts
            has_kpi_strip = any(
                str(n.get("type") or "").upper() == "FRAME"
                and _layout_mode(n) == "horizontal"
                and len([c for c in (n.get("children") or []) if str(c.get("type") or "").upper() == "FRAME"]) >= 4
                and re.search(r"\b(?:ringkas|kpi|stat|metric|summary)", str(n.get("name") or ""), re.I)
                for n in _walk(fr)
            )
            has_chart = _frame_has_chart_signal(fr)
            if has_kpi_strip and not has_chart:
                add(
                    "missing-data-viz", E, fname,
                    f"desktop dashboard '{fname}' uses a flat 4-column KPI strip with 0 data visualizations (LAY-017)",
                    "replace equal 4-column stat strips with an asymmetric primary task view, master-detail workbench, or 1-2 purposeful vector charts",
                    "kpi_strip=True, charts=0",
                )
            # Detect generic 3 equal-height, similar-width rounded cards side-by-side (LAY-008)
            for n in _walk(fr):
                if n is fr or str(n.get("type") or "").upper() != "FRAME" or _layout_mode(n) != "horizontal":
                    continue
                kids = [
                    c for c in (n.get("children") or [])
                    if str(c.get("type") or "").upper() == "FRAME"
                    and float(c.get("width") or 0) >= 200 and float(c.get("height") or 0) >= 160
                ]
                if len(kids) == 3:
                    hs = [float(c.get("height") or 0) for c in kids]
                    ws = [float(c.get("width") or 0) for c in kids]
                    if max(hs) - min(hs) <= 8.0 and (max(ws) / max(1.0, min(ws))) <= 1.35:
                        add(
                            "symmetric-3-card-triad", W, f"{fname} -> {n.get('name')}",
                            f"top-level 3 equal-height card row ({[int(c.get('width') or 0) for c in kids]}) reads as stock AI dashboard triad (LAY-008)",
                            "prefer a task-driven master-detail workbench or clearly ranked asymmetric hierarchy over 3 equal-height summary cards",
                            ", ".join(str(c.get("name") or "") for c in kids),
                        )
                        break

    # 9. Numbered archive service list (02 / 03 / 04 / 05)
    numbered_rows = [
        str(n.get("characters") or "").strip()
        for n in all_text_nodes
        if re.fullmatch(r"0[1-9]", str(n.get("characters") or "").strip())
    ]
    if len(set(numbered_rows)) >= 4:
        add(
            "numbered-archive-list", W, "canvas",
            f"archive-style numbered list markers detected ({', '.join(sorted(set(numbered_rows))[:6])})",
            "replace bare numbered 01/02/03/04 rows with structured icon-led rows or action tiles",
            ", ".join(sorted(set(numbered_rows))[:6]),
        )

    errors = sum(1 for f in findings if f["level"] == E)
    warnings = sum(1 for f in findings if f["level"] == W)
    return {
        "document": doc.get("name", "unnamed"),
        "register": register,
        "nodes_scanned": len(all_nodes),
        "text_nodes": len(all_text_nodes),
        "effects_count": effects_count,
        "gradient_count": gradient_count,
        "errors": errors,
        "warnings": warnings,
        "findings": findings,
    }


def selftest() -> int:
    # 1. Round-1 slop: warm-cream paper archive wireframe
    paper_doc = {
        "name": "slop-paper-archive",
        "pages": [{
            "id": 1, "name": "Page 1",
            "children": [{
                "id": 10, "name": "Desktop / 04 Buku Agenda (admin)", "type": "FRAME",
                "width": 1440, "height": 900, "fills": [{"type": "solid", "color": "#FBF9F5"}],
                "effects": [], "cornerRadius": 8,
                "children": [
                    {
                        "id": 11, "name": "Rail", "type": "FRAME", "layout": "vertical",
                        "children": [
                            {"id": 12, "name": "Nav Buku Agenda", "type": "FRAME", "children": [{"id": 120, "type": "TEXT", "fontFamily": "Nunito Sans", "characters": "Buku Agenda"}]},
                            {"id": 13, "name": "Nav Surat Masuk", "type": "FRAME", "children": [{"id": 130, "type": "TEXT", "fontFamily": "Nunito Sans", "characters": "Surat Masuk"}]},
                            {"id": 14, "name": "Nav Legalisir", "type": "FRAME", "children": [{"id": 140, "type": "TEXT", "fontFamily": "Nunito Sans", "characters": "Legalisir"}]},
                            {"id": 15, "name": "Nav Aduan", "type": "FRAME", "children": [{"id": 150, "type": "TEXT", "fontFamily": "Nunito Sans", "characters": "Aduan"}]},
                        ],
                    },
                    {"id": 20, "name": "Judul", "type": "TEXT", "fontFamily": "Merriweather", "characters": "Buku Agenda Surat"},
                    {"id": 21, "name": "E1", "type": "TEXT", "fontFamily": "Liberation Mono", "characters": "SUDAH MENGAJUKAN?"},
                    {"id": 22, "name": "E2", "type": "TEXT", "fontFamily": "Liberation Mono", "characters": "TANDA TERIMA PENGAJUAN"},
                    {"id": 23, "name": "E3", "type": "TEXT", "fontFamily": "Liberation Mono", "characters": "RINCIAN SURAT"},
                    {"id": 24, "name": "E4", "type": "TEXT", "fontFamily": "Liberation Mono", "characters": "UBAH STATUS"},
                    {"id": 25, "name": "Row1", "type": "TEXT", "fontFamily": "Nunito Sans", "characters": "Contoh Siswa A"},
                    {"id": 26, "name": "Rule4", "type": "TEXT", "fontFamily": "Nunito Sans", "characters": "Tidak ada bayangan lembut."},
                    {
                        "id": 30, "name": "Ringkasan", "type": "FRAME", "layout": {"mode": "horizontal"},
                        "children": [
                            {"id": 31, "name": "K1", "type": "FRAME"},
                            {"id": 32, "name": "K2", "type": "FRAME"},
                            {"id": 33, "name": "K3", "type": "FRAME"},
                            {"id": 34, "name": "K4", "type": "FRAME"},
                        ],
                    },
                ],
            }],
        }],
    }
    r1 = {f["rule"] for f in audit_document(paper_doc)["findings"]}
    for req in ("paper-archive-slop", "serif-dashboard-cliche", "robotic-placeholder-copy",
                "mono-label-overuse", "flat-wireframe-zero-depth", "zero-nav-icons", "missing-data-viz"):
        assert req in r1, f"round-1 missed {req} (got {sorted(r1)})"

    # 2. Round-2 slop: AI Dribbble template with Segoe UI, greeting, clipped tiles, pastel icon boxes, colored glow shadow, cloned names
    dribbble_doc = {
        "name": "slop-ai-dribbble",
        "pages": [{
            "id": 1, "name": "Page 1",
            "children": [{
                "id": 200, "name": "Desktop / 04 Dasbor admin", "type": "FRAME",
                "width": 1440, "height": 900, "fills": [{"type": "solid", "color": "#F3F6FA"}],
                "children": [
                    {"id": 201, "name": "H1", "type": "TEXT", "fontFamily": "Segoe UI", "fontSize": 28, "characters": "Selamat siang, Nadia"},
                    {"id": 202, "name": "N1", "type": "TEXT", "fontFamily": "Segoe UI", "fontSize": 14, "characters": "Raka Pratama"},
                    {"id": 203, "name": "N2", "type": "TEXT", "fontFamily": "Segoe UI", "fontSize": 14, "characters": "Nadia Kusuma"},
                    {"id": 204, "name": "T1", "type": "TEXT", "fontFamily": "Segoe UI", "fontSize": 14, "characters": "Volume layanan 7 hari"},
                    {
                        "id": 210, "name": "ClippedTile", "type": "FRAME", "width": 160, "height": 100,
                        "effects": [{"type": "dropShadow", "color": "#1D5BD650", "offset": [0, 8], "radius": 20}],
                        "children": [
                            {"id": 211, "name": "TextWrap", "type": "FRAME", "x": 16, "y": 72, "width": 128, "height": 58,
                             "children": [{"id": 212, "type": "TEXT", "fontFamily": "Segoe UI", "characters": "Clipped copy"}]},
                        ],
                    },
                    {"id": 220, "name": "Pastel1", "type": "FRAME", "width": 40, "height": 40, "fills": [{"type": "solid", "color": "#EFF6FF"}], "children": [{"id": 221, "type": "VECTOR"}]},
                    {"id": 222, "name": "Pastel2", "type": "FRAME", "width": 40, "height": 40, "fills": [{"type": "solid", "color": "#FEF3C7"}], "children": [{"id": 223, "type": "VECTOR"}]},
                    {"id": 224, "name": "Pastel3", "type": "FRAME", "width": 40, "height": 40, "fills": [{"type": "solid", "color": "#ECFDF5"}], "children": [{"id": 225, "type": "VECTOR"}]},
                ],
            }],
        }],
    }
    r2 = {f["rule"] for f in audit_document(dribbble_doc)["findings"]}
    for req in ("greeting-headline", "system-fallback-font", "text-or-child-clipping",
                "pastel-icon-box", "colored-glow-shadow", "skill-example-cloning"):
        assert req in r2, f"round-2 missed {req} (got {sorted(r2)})"

    # 3. Clean bespoke senior-crafted product workbench (0 errors, 0 warnings)
    clean_doc = {
        "name": "bespoke-workbench",
        "pages": [{
            "id": 1, "name": "Page 1",
            "children": [{
                "id": 300, "name": "Desktop / Antrean Persuratan", "type": "FRAME",
                "width": 1440, "height": 900, "fills": [{"type": "solid", "color": "#F7F8FA"}],
                "cornerRadius": 16,
                "children": [
                    {
                        "id": 301, "name": "Rail", "type": "FRAME", "layout": {"mode": "vertical"},
                        "width": 232, "height": 900, "x": 0, "y": 0,
                        "fills": [{"type": "solid", "color": "#13221D"}],
                        "children": [
                            {"id": 302, "name": "Nav Antrean", "type": "FRAME", "children": [{"id": 3021, "type": "VECTOR"}, {"id": 3022, "type": "TEXT", "fontFamily": "Plus Jakarta Sans", "characters": "Antrean"}]},
                            {"id": 303, "name": "Nav Surat Masuk", "type": "FRAME", "children": [{"id": 3031, "type": "VECTOR"}, {"id": 3032, "type": "TEXT", "fontFamily": "Plus Jakarta Sans", "characters": "Surat Masuk"}]},
                            {"id": 304, "name": "Nav Legalisir", "type": "FRAME", "children": [{"id": 3041, "type": "VECTOR"}, {"id": 3042, "type": "TEXT", "fontFamily": "Plus Jakarta Sans", "characters": "Legalisir"}]},
                            {"id": 305, "name": "Nav Arsip", "type": "FRAME", "children": [{"id": 3051, "type": "VECTOR"}, {"id": 3052, "type": "TEXT", "fontFamily": "Plus Jakarta Sans", "characters": "Arsip"}]},
                        ],
                    },
                    {
                        "id": 310, "name": "Workbench Sheet", "type": "FRAME",
                        "x": 248, "y": 24, "width": 780, "height": 852,
                        "fills": [{"type": "solid", "color": "#FFFFFF"}],
                        "effects": [{"type": "dropShadow", "color": "#0F172A0D", "offset": [0, 4], "radius": 14}],
                        "cornerRadius": 14,
                        "children": [
                            {"id": 311, "name": "Title", "type": "TEXT", "x": 24, "y": 24, "width": 320, "height": 32, "fontFamily": "Plus Jakarta Sans", "fontSize": 22, "characters": "Antrean Persuratan"},
                            {"id": 312, "name": "Code", "type": "TEXT", "x": 24, "y": 72, "width": 120, "height": 20, "fontFamily": "IBM Plex Mono", "fontSize": 13, "characters": "SK-2026-0418"},
                            {"id": 313, "name": "Applicant", "type": "TEXT", "x": 160, "y": 72, "width": 200, "height": 20, "fontFamily": "Plus Jakarta Sans", "fontSize": 14, "characters": "Fajar Nugroho"},
                        ],
                    },
                ],
            }],
        }],
    }
    good_res = audit_document(clean_doc, register="showcase")
    assert good_res["errors"] == 0 and good_res["warnings"] == 0, f"clean doc failed: {good_res['findings']}"

    print(f"selftest ok: round-1 caught {len(r1)} rules, round-2 caught {len(r2)} rules, clean workbench 0E/0W")
    return 0


def main(argv: List[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    ap = argparse.ArgumentParser(description="Mechanical purity and geometry auditor for FigCraft canvas JSON / batch payloads.")
    ap.add_argument("path", nargs="?", help="Path to inspect_document JSON, get_node JSON, or batch JSON")
    ap.add_argument("--register", choices=("showcase", "utility"), default="showcase",
                    help="Visual register (default: showcase)")
    ap.add_argument("--json", action="store_true", help="Output machine-readable JSON report")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors")
    ap.add_argument("--selftest", action="store_true", help="Run built-in self-test")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    if not args.path:
        ap.error("path is required unless --selftest is set")

    p = Path(args.path)
    if not p.exists():
        print(f"File not found: {p}", file=sys.stderr)
        return 2

    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"Failed to parse JSON {p}: {exc}", file=sys.stderr)
        return 2

    result = audit_document(data, register=args.register)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"canvas_gate ({result['register']}): {result['document']} — "
              f"{result['nodes_scanned']} nodes, {result['errors']} error(s), {result['warnings']} warning(s)")
        for f in result["findings"]:
            tag = f["level"].upper()
            sample = f" [{f['sample']}]" if f["sample"] else ""
            print(f"  [{tag}] {f['rule']} @ {f['node']}: {f['message']}{sample}")
            print(f"         Fix: {f['fix']}")

    if result["errors"] > 0 or (args.strict and result["warnings"] > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
