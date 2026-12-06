#!/usr/bin/env python3
"""scene_gate.py - Deterministic Blender script & live scene auditor for maxilun-blender.

Usage (outside Blender - static bpy script lint & self-test):
  scene_gate.py --check-script <file.py> [--json]
  scene_gate.py --selftest

Usage (inside Blender headless CLI or MCP):
  import sys; sys.path.insert(0, '<skill-dir>/scripts')
  import scene_gate as sg
  report = sg.audit_pass(4)
  sg.assert_pass(4)

Zero external dependencies (stdlib only; optional `bpy` and `bmesh` when run inside Blender).
"""
import argparse
import json
import math
import os
import re
import sys

STATIC_RULES = [
    (
        "BL5-MUSGRAVE",
        "error",
        re.compile(r"\bShaderNodeTexMusgrave\b"),
        "ShaderNodeTexMusgrave was removed in Blender 4.1+/5.x",
        "use ShaderNodeTexNoise with noise_type='MULTIFRACTAL' or 'FBM'",
    ),
    (
        "BL5-NISHITA-HARDCODED",
        "warn",
        re.compile(r"sky_type\s*=\s*['\"]NISHITA['\"]"),
        "hardcoded NISHITA sky breaks on Blender 5.x builds using MULTIPLE_SCATTERING",
        "inspect sky.bl_rna.properties['sky_type'].enum_items and prefer 'MULTIPLE_SCATTERING'",
    ),
    (
        "BL5-MIX-STRING-SOCKET",
        "warn",
        re.compile(r"ShaderNodeMix[\s\S]{0,240}?\.inputs\[['\"][AB]['\"]\]"),
        "ShaderNodeMix named sockets 'A'/'B' collide across float/vector/RGBA types",
        "index sockets explicitly by data_type (VECTOR: 4/5, RGBA: 6/7)",
    ),
    (
        "BL5-GPU-COMPOSITOR",
        "warn",
        re.compile(r"compositor_device\s*=\s*['\"]GPU['\"]"),
        "GPU compositor in headless Linux containers can fail with EGL_BAD_MATCH",
        "set scene.render.compositor_device = 'CPU' for deterministic headless renders",
    ),
    (
        "BL5-PERSISTENT-DATA",
        "warn",
        re.compile(r"use_persistent_data\s*=\s*True\b"),
        "use_persistent_data=True can cause GPU dark-surface drift on long animation sequences",
        "set use_persistent_data = False and render long sequences in 24-36 frame chunks",
    ),
    (
        "BL5-LIVE-AO-BEVEL",
        "warn",
        re.compile(r"\b(?:ShaderNodeAmbientOcclusion|ShaderNodeBevel)\b"),
        "live AO/Bevel shader nodes flicker under temporal denoisers in animated shots",
        "bake AO maps or model real chamfered geometry for moving-camera renders",
    ),
    (
        "BL5-DIRECT-FCURVES",
        "warn",
        re.compile(r"\baction\.fcurves\b"),
        "direct action.fcurves fails on Blender 5.x slotted actions",
        "traverse action.layers[].strips[].channelbags[].fcurves with fallback to action.fcurves",
    ),
    (
        "BL5-DEFAULT-BUMP-1M",
        "warn",
        re.compile(r"ShaderNodeBump[\s\S]{0,180}?inputs\[['\"]Distance['\"]\]\.default_value\s*=\s*1(?:\.0)?\b"),
        "1.0 m bump distance creates harsh black shadow terminators on real-scale meshes",
        "calibrate bump distance in millimeters (0.002 - 0.045 m)",
    ),
]


def check_script_text(source: str, path: str = "<memory>") -> dict:
    """Statically audit a bpy Python script for Blender 5.x and production hazards."""
    findings = []
    for rule_id, severity, pattern, message, fix in STATIC_RULES:
        for match in pattern.finditer(source):
            line_no = source[: match.start()].count("\n") + 1
            findings.append(
                {
                    "file": path,
                    "line": line_no,
                    "rule": rule_id,
                    "severity": severity,
                    "message": message,
                    "fix": fix,
                }
            )

    if "bpy" in source and "read_factory_settings" not in source and "load_blend" not in source and "open_mainfile" not in source:
        findings.append(
            {
                "file": path,
                "line": 1,
                "rule": "BL-NON-DETERMINISTIC-INIT",
                "severity": "info",
                "message": "script imports bpy without resetting factory settings or opening an explicit checkpoint",
                "fix": "call bpy.ops.wm.read_factory_settings(use_empty=True) or open a versioned checkpoint .blend",
            }
        )

    errors = [f for f in findings if f["severity"] == "error"]
    warnings = [f for f in findings if f["severity"] == "warn"]
    return {
        "passed": len(errors) == 0,
        "file": path,
        "errors": len(errors),
        "warnings": len(warnings),
        "findings": findings,
    }


def audit_pass(pass_num: int, animated: bool = False) -> dict:
    """Audit the active Blender scene at Pass 0..9. Requires running inside Blender (`bpy`)."""
    try:
        import bpy  # type: ignore
        import bmesh  # type: ignore
    except ImportError as exc:
        return {
            "passed": False,
            "pass": pass_num,
            "violations": [f"bpy unavailable outside Blender runtime: {exc}"],
            "metrics": {},
        }

    scene = bpy.context.scene
    violations = []
    metrics = {}

    # Pass 0+: metric scale and camera sanity
    if scene.unit_settings.system != "METRIC" or abs(scene.unit_settings.scale_length - 1.0) > 1e-4:
        violations.append("Pass 0: scene must use METRIC units with scale_length == 1.0")
    cam = scene.camera
    if cam is None:
        violations.append("Pass 0: no active scene.camera assigned")
    elif cam.data.clip_start < 0.01:
        violations.append(f"Pass 0: camera clip_start too small ({cam.data.clip_start}) risking Z-fighting")

    # Pass 1+: mesh manifold, zero-area sliver faces, applied scale
    if pass_num >= 1:
        depsgraph = bpy.context.evaluated_depsgraph_get()
        nm_edges = 0
        total_edges = 0
        sliver_faces = 0
        unapplied_scale = []
        for obj in scene.objects:
            if obj.type != "MESH" or obj.hide_render:
                continue
            if any(abs(s - 1.0) > 1e-3 for s in obj.scale):
                unapplied_scale.append(obj.name)
            eval_obj = obj.evaluated_get(depsgraph)
            mesh = eval_obj.to_mesh()
            try:
                bm = bmesh.new()
                bm.from_mesh(mesh)
                total_edges += len(bm.edges)
                is_open = bool(obj.get("maxilun_open_shell", False))
                if not is_open and len(bm.faces) >= 16:
                    nm_edges += sum(1 for e in bm.edges if not e.is_manifold)
                sliver_faces += sum(1 for f in bm.faces if f.calc_area() < 1e-10)
                bm.free()
            finally:
                eval_obj.to_mesh_clear()

        nm_pct = (nm_edges / total_edges * 100.0) if total_edges else 0.0
        metrics["non_manifold_edges"] = nm_edges
        metrics["non_manifold_pct"] = round(nm_pct, 3)
        metrics["sliver_faces"] = sliver_faces
        if unapplied_scale:
            violations.append(f"Pass 1: unapplied non-unit scale on {', '.join(unapplied_scale[:6])}")
        if nm_edges > 0:
            violations.append(f"Pass 1: {nm_edges} non-manifold edge(s) on closed hero/scene meshes")
        if sliver_faces > 0:
            violations.append(f"Pass 1: {sliver_faces} zero-area degenerate sliver face(s) (<1e-10 m2)")

    # Pass 2+: scene-linear albedo bounds
    if pass_num >= 2:
        floor = 0.045 if animated else 0.02
        bad_albedo = []
        for mat in bpy.data.materials:
            if not mat.use_nodes or not mat.node_tree:
                continue
            for node in mat.node_tree.nodes:
                if node.type == "BSDF_PRINCIPLED":
                    col = node.inputs["Base Color"]
                    if not col.is_linked:
                        r, g, b = col.default_value[:3]
                        lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
                        if lum > 0.85 or (lum > 0.0 and lum < floor):
                            bad_albedo.append(f"{mat.name} (Y={lum:.4f})")
        if bad_albedo:
            violations.append(
                f"Pass 2: albedo luminance outside [{floor}, 0.85] on {', '.join(bad_albedo[:6])}"
            )

    # Pass 8+: AgX view transform
    if pass_num >= 8:
        vt = scene.view_settings.view_transform
        if vt != "AgX":
            violations.append(f"Pass 8: view_transform is '{vt}', expected 'AgX'")

    # Pass 9: temporal stability
    if pass_num >= 9:
        if scene.render.engine == "CYCLES":
            if getattr(scene.render, "use_persistent_data", False):
                violations.append("Pass 9: disable scene.render.use_persistent_data for multi-frame GPU stability")
            if scene.cycles.use_denoising and scene.cycles.denoiser != "OPENIMAGEDENOISE":
                violations.append(
                    f"Pass 9: denoiser is '{scene.cycles.denoiser}', expected 'OPENIMAGEDENOISE' for portable stability"
                )

    return {
        "passed": len(violations) == 0,
        "pass": pass_num,
        "violations": violations,
        "metrics": metrics,
    }


def assert_pass(pass_num: int, animated: bool = False) -> dict:
    res = audit_pass(pass_num, animated=animated)
    print(json.dumps(res, indent=2))
    if not res["passed"]:
        raise AssertionError(f"Scene gate failed at Pass {pass_num}: {res['violations']}")
    return res


def _selftest() -> int:
    bad = (
        "import bpy\n"
        "nodes.new('ShaderNodeTexMusgrave')\n"
        "sky.sky_type = 'NISHITA'\n"
        "scene.render.use_persistent_data = True\n"
        "scene.render.compositor_device = 'GPU'\n"
        "for fc in action.fcurves: pass\n"
    )
    good = (
        "import bpy\n"
        "bpy.ops.wm.read_factory_settings(use_empty=True)\n"
        "nodes.new('ShaderNodeTexNoise')\n"
        "scene.render.use_persistent_data = False\n"
        "scene.render.compositor_device = 'CPU'\n"
    )
    r_bad = check_script_text(bad, "bad.py")
    r_good = check_script_text(good, "good.py")
    bad_rules = {f["rule"] for f in r_bad["findings"]}
    expected = {
        "BL5-MUSGRAVE",
        "BL5-NISHITA-HARDCODED",
        "BL5-PERSISTENT-DATA",
        "BL5-GPU-COMPOSITOR",
        "BL5-DIRECT-FCURVES",
    }
    if r_bad["passed"] or not expected.issubset(bad_rules):
        print(f"FAIL: expected {expected}, got {bad_rules}", file=sys.stderr)
        return 1
    if not r_good["passed"] or r_good["warnings"] > 0:
        print(f"FAIL: clean script produced findings: {r_good}", file=sys.stderr)
        return 1
    print("PASS: scene_gate.py selftest verified Blender 5.x static gates (0 false positives)")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Maxilun Blender static & live scene gate auditor")
    parser.add_argument("--check-script", help="Path to a bpy Python script to lint statically")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--selftest", action="store_true", help="Run built-in deterministic self-test")
    args = parser.parse_args(argv)

    if args.selftest:
        return _selftest()
    if args.check_script:
        if not os.path.isfile(args.check_script):
            print(f"file not found: {args.check_script}", file=sys.stderr)
            return 2
        src = open(args.check_script, encoding="utf-8", errors="ignore").read()
        res = check_script_text(src, args.check_script)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            for f in res["findings"]:
                print(f"{f['severity'].upper():5s} {f['rule']:24s} {f['file']}:{f['line']} — {f['message']}")
                print(f"      -> {f['fix']}")
            print(f"\npassed={res['passed']} | errors={res['errors']} warnings={res['warnings']}")
        return 0 if res["passed"] else 1

    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
