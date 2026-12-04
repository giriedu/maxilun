#!/usr/bin/env python3
"""OKLCH <-> hex, WCAG contrast and tint ramps. Stdlib only.

    python color.py oklch2hex 0.62 0.15 250
    python color.py hex2oklch #2a5bd7
    python color.py contrast #1a1a1a #f4f1ea
    python color.py ramp --hue 250 --chroma 0.02 --steps 10 [--l-min 0.97 --l-max 0.15]
    python color.py --selftest

L is 0..1 (or a percentage such as 62%), C is about 0..0.37, H is degrees.
Out-of-gamut colours are brought into sRGB by reducing chroma (hue and lightness kept).
Contrast: AA needs 4.5 for body text, 3 for large text and UI; AAA needs 7 / 4.5.
`ramp` prints `step L C H hex`; step 1 is the first end (--l-min, default 0.97), the last is --l-max (default 0.15).
For a tinted neutral use chroma 0.005-0.02; for an accent ramp 0.08-0.2. Measure text pairs with `contrast`.
"""
from __future__ import annotations

import argparse
import math
import re
import sys


def _lin(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c: float) -> float:
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def oklch_to_linear(L: float, C: float, H: float):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_,
            -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_,
            -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_)


def _in_gamut(rgb, eps: float = 1e-6) -> bool:
    return all(-eps <= v <= 1 + eps for v in rgb)


def oklch_to_rgb(L: float, C: float, H: float):
    """Return (r, g, b) in 0..1 sRGB and the chroma actually used (reduced until in gamut)."""
    L = min(max(L, 0.0), 1.0)
    rgb = oklch_to_linear(L, C, H)
    if _in_gamut(rgb):
        used = C
    else:
        lo, hi = 0.0, C
        for _ in range(40):
            mid = (lo + hi) / 2
            if _in_gamut(oklch_to_linear(L, mid, H)):
                lo = mid
            else:
                hi = mid
        used, rgb = lo, oklch_to_linear(L, lo, H)
    return tuple(min(max(_gam(min(max(v, 0.0), 1.0)), 0.0), 1.0) for v in rgb), used


def rgb_to_hex(rgb) -> str:
    return "#%02x%02x%02x" % tuple(round(v * 255) for v in rgb)


def hex_to_rgb(h: str):
    h = h.strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{3}", h):
        h = "".join(ch * 2 for ch in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"not a hex colour: {h!r}")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rgb_to_oklch(rgb):
    r, g, b = (_lin(v) for v in rgb)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    C = math.hypot(a, bb)
    H = math.degrees(math.atan2(bb, a)) % 360 if C > 1e-4 else 0.0
    return L, C, H


def luminance(rgb) -> float:
    r, g, b = (_lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg: str, bg: str) -> float:
    a, b = luminance(hex_to_rgb(fg)), luminance(hex_to_rgb(bg))
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def _lightness(v: str) -> float:
    v = v.strip()
    return float(v[:-1]) / 100 if v.endswith("%") else float(v)


def ramp(hue: float, chroma: float, steps: int, l_min: float, l_max: float):
    """Rows (step, L, C used, H, hex) with L moving from l_min to l_max."""
    rows = []
    for i in range(steps):
        L = l_min + (l_max - l_min) * (i / (steps - 1) if steps > 1 else 0)
        rgb, used = oklch_to_rgb(L, chroma, hue)
        rows.append((i + 1, L, used, hue, rgb_to_hex(rgb)))
    return rows


def selftest() -> int:
    def eq(a, b, tol, label):
        assert abs(a - b) <= tol, f"{label}: {a} != {b}"
    eq(contrast_ratio("#ffffff", "#000000"), 21.0, 1e-9, "white/black")
    eq(contrast_ratio("#777777", "#ffffff"), 4.48, 0.01, "#777 on white")
    assert rgb_to_hex(oklch_to_rgb(1, 0, 0)[0]) == "#ffffff"
    assert rgb_to_hex(oklch_to_rgb(0, 0, 0)[0]) == "#000000"
    L, C, H = rgb_to_oklch(hex_to_rgb("#ff0000"))
    eq(L, 0.628, 0.002, "red L"); eq(C, 0.2577, 0.002, "red C"); eq(H, 29.23, 0.2, "red H")
    for h in ("#2a5bd7", "#f4f1ea", "#0b6e4f", "#808080"):
        back = rgb_to_hex(oklch_to_rgb(*rgb_to_oklch(hex_to_rgb(h)))[0])
        assert back == h, f"roundtrip {h} -> {back}"
    rgb, used = oklch_to_rgb(0.6, 0.4, 140)
    assert used < 0.4 and _in_gamut(oklch_to_linear(0.6, used, 140), 1e-4), "gamut clip"
    rows = ramp(250, 0.02, 5, 0.97, 0.15)
    assert len(rows) == 5 and rows[0][4] > rows[-1][4], "ramp order"
    print("color.py selftest: ok")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true", help="assert known values and exit")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("oklch2hex", help="L C H -> #rrggbb (chroma reduced to fit sRGB)")
    p.add_argument("L"); p.add_argument("C", type=float); p.add_argument("H", type=float)
    p = sub.add_parser("hex2oklch", help="#rrggbb -> oklch(L C H)")
    p.add_argument("hex")
    p = sub.add_parser("contrast", help="WCAG ratio and AA/AAA verdicts")
    p.add_argument("fg"); p.add_argument("bg")
    p = sub.add_parser("ramp", help="print `step L C H hex` rows")
    p.add_argument("--hue", type=float, required=True)
    p.add_argument("--chroma", type=float, default=0.015)
    p.add_argument("--steps", type=int, default=10)
    p.add_argument("--l-min", default="0.97", help="lightness of step 1 (default 0.97)")
    p.add_argument("--l-max", default="0.15", help="lightness of the last step (default 0.15)")
    a = ap.parse_args(argv)

    try:
        if a.selftest:
            return selftest()
        if a.cmd == "oklch2hex":
            L = _lightness(a.L)
            rgb, used = oklch_to_rgb(L, a.C, a.H)
            note = f"  (chroma reduced {a.C:g} -> {used:.4f} to fit sRGB)" if used < a.C - 1e-6 else ""
            print(rgb_to_hex(rgb) + note)
        elif a.cmd == "hex2oklch":
            L, C, H = rgb_to_oklch(hex_to_rgb(a.hex))
            print(f"oklch({L:.4f} {C:.4f} {H:.2f})")
        elif a.cmd == "contrast":
            r = contrast_ratio(a.fg, a.bg)
            v = lambda ok: "pass" if ok else "fail"
            print(f"{r:.2f}:1  AA text {v(r >= 4.5)}  AA large/UI {v(r >= 3)}  AAA text {v(r >= 7)}  AAA large {v(r >= 4.5)}")
            return 0 if r >= 4.5 else 1
        elif a.cmd == "ramp":
            if a.steps < 1:
                raise ValueError("--steps must be >= 1")
            for step, L, C, H, hx in ramp(a.hue, a.chroma, a.steps, _lightness(a.l_min), _lightness(a.l_max)):
                print(f"{step:>2} {L:.3f} {C:.4f} {H:g} {hx}")
        else:
            ap.print_help()
            return 2
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
