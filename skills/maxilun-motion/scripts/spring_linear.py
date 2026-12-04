#!/usr/bin/env python3
"""spring_linear.py - Analytical second-order spring ODE solver -> CSS linear() generator.

Part of maxilun-motion.
Solves the damped harmonic oscillator x'' + (c/m)x' + (k/m)(x - 1) = 0 with x(0)=0, x'(0)=0,
computes exact analytical settling time, and emits calibrated CSS `linear(...)` easing tokens
plus a progressive `@supports` cubic-bezier fallback.

Usage:
  python spring_linear.py --stiffness 260 --damping 24 --mass 1
  python spring_linear.py --stiffness 260 --damping 24 --mass 1 --json
  python spring_linear.py --self-test
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from typing import List, Tuple


def evaluate_spring(t: float, stiffness: float, damping: float, mass: float) -> float:
    """Exact analytical solution to normalized second-order spring (x(0)=0, v(0)=0, target=1)."""
    if t <= 0.0:
        return 0.0
    if stiffness <= 0.0 or mass <= 0.0:
        raise ValueError("stiffness and mass must be positive")
    if damping < 0.0:
        raise ValueError("damping must be non-negative")

    omega0 = math.sqrt(stiffness / mass)
    zeta = damping / (2.0 * math.sqrt(stiffness * mass))

    if zeta < 1.0 - 1e-7:
        omega_d = omega0 * math.sqrt(1.0 - zeta * zeta)
        env = math.exp(-zeta * omega0 * t)
        return 1.0 - env * (math.cos(omega_d * t) + ((zeta * omega0) / omega_d) * math.sin(omega_d * t))
    if abs(zeta - 1.0) <= 1e-7:
        return 1.0 - (1.0 + omega0 * t) * math.exp(-omega0 * t)

    gamma = omega0 * math.sqrt(zeta * zeta - 1.0)
    r1 = -omega0 * zeta + gamma
    r2 = -omega0 * zeta - gamma
    return 1.0 - (r1 * math.exp(r2 * t) - r2 * math.exp(r1 * t)) / (r1 - r2)


def spring_velocity(t: float, stiffness: float, damping: float, mass: float) -> float:
    """Analytical derivative dx/dt used to determine velocity settling."""
    if t <= 0.0:
        return 0.0
    omega0 = math.sqrt(stiffness / mass)
    zeta = damping / (2.0 * math.sqrt(stiffness * mass))
    if zeta < 1.0 - 1e-7:
        omega_d = omega0 * math.sqrt(1.0 - zeta * zeta)
        return (omega0 * omega0 / omega_d) * math.exp(-zeta * omega0 * t) * math.sin(omega_d * t)
    if abs(zeta - 1.0) <= 1e-7:
        return (omega0 * omega0 * t) * math.exp(-omega0 * t)
    gamma = omega0 * math.sqrt(zeta * zeta - 1.0)
    r1 = -omega0 * zeta + gamma
    r2 = -omega0 * zeta - gamma
    return (-r1 * r2 * (math.exp(r2 * t) - math.exp(r1 * t))) / (r1 - r2)


def find_settling_time(stiffness: float, damping: float, mass: float, eps: float = 0.002) -> float:
    """Finds duration T after which |x(t) - 1| <= eps and |v(t)| <= eps * omega0 stay settled."""
    omega0 = math.sqrt(stiffness / mass)
    dt = 0.002
    max_t = 12.0
    steps = int(max_t / dt)
    vals = [evaluate_spring(i * dt, stiffness, damping, mass) for i in range(steps + 1)]
    vels = [spring_velocity(i * dt, stiffness, damping, mass) for i in range(steps + 1)]

    # Scan backward to guarantee the curve never re-exits the tolerance band after T
    settled_idx = steps
    vel_tol = eps * omega0 * 2.0
    for idx in range(steps, -1, -1):
        if abs(vals[idx] - 1.0) > eps or abs(vels[idx]) > vel_tol:
            settled_idx = min(steps, idx + 1)
            break
    return max(0.08, settled_idx * dt)


def generate_linear_stops(
    stiffness: float, damping: float, mass: float, samples: int = 32
) -> Tuple[float, str, List[Tuple[float, float]]]:
    """Generates settling duration (seconds), CSS linear() string, and normalized (p, val) stops."""
    if samples < 8:
        raise ValueError("samples must be >= 8")
    duration = find_settling_time(stiffness, damping, mass)
    stops: List[Tuple[float, float]] = []
    for i in range(samples + 1):
        p = i / samples
        val = evaluate_spring(p * duration, stiffness, damping, mass)
        if i == 0:
            val = 0.0
        elif i == samples:
            val = 1.0
        stops.append((round(p, 4), round(val, 4)))

    formatted = ", ".join(
        f"{v:.4g}" if i in (0, len(stops) - 1) else f"{v:.4g} {p * 100:.2f}%"
        for i, (p, v) in enumerate(stops)
    )
    return duration, f"linear({formatted})", stops


def css_snippet(token_name: str, duration_s: float, linear_fn: str, zeta: float) -> str:
    dur_ms = int(round(duration_s * 1000))
    fallback = "cubic-bezier(0.2, 0.8, 0.2, 1)" if zeta >= 0.95 else "cubic-bezier(0.16, 1, 0.3, 1)"
    return (
        f":root {{\n"
        f"  --{token_name}-duration: {dur_ms}ms;\n"
        f"  --{token_name}-ease: {fallback};\n"
        f"}}\n"
        f"@supports (animation-timing-function: linear(0, 1)) {{\n"
        f"  :root {{\n"
        f"    --{token_name}-ease: {linear_fn};\n"
        f"  }}\n"
        f"}}\n"
        f"@media (prefers-reduced-motion: reduce) {{\n"
        f"  :root {{\n"
        f"    --{token_name}-duration: 1ms;\n"
        f"    --{token_name}-ease: linear;\n"
        f"  }}\n"
        f"}}"
    )


def _run_self_test() -> int:
    # Check boundary conditions across underdamped (zeta<1), critical (zeta=1), overdamped (zeta>1)
    cases = [
        (260.0, 20.0, 1.0),          # underdamped
        (100.0, 20.0, 1.0),          # critically damped (zeta == 1.0)
        (100.0, 40.0, 1.0),          # overdamped (zeta == 2.0)
    ]
    for k, c, m in cases:
        x0 = evaluate_spring(0.0, k, c, m)
        assert x0 == 0.0, f"Expected x(0)=0, got {x0}"
        dur, lin, stops = generate_linear_stops(k, c, m, samples=24)
        assert 0.08 <= dur <= 12.0, f"Duration out of bounds: {dur}"
        assert lin.startswith("linear(0,"), f"Malformed linear(): {lin[:32]}"
        assert lin.endswith(", 1)"), f"Malformed linear() end: {lin[-16:]}"
        assert stops[0][1] == 0.0 and stops[-1][1] == 1.0
        # Overdamped & critical should never overshoot > 1.001
        zeta = c / (2.0 * math.sqrt(k * m))
        if zeta >= 0.9999:
            peak = max(v for _, v in stops)
            assert peak <= 1.0005, f"Overdamped/critical spring must not overshoot (got {peak} for zeta={zeta})"
        else:
            peak = max(v for _, v in stops)
            assert peak > 1.001, f"Underdamped spring expected gentle overshoot (got {peak})"
    print("spring_linear.py self-test PASS (underdamped, critical, overdamped)")
    return 0


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser(description="Generate calibrated CSS linear() spring tokens")
    ap.add_argument("--stiffness", type=float, default=260.0)
    ap.add_argument("--damping", type=float, default=24.0)
    ap.add_argument("--mass", type=float, default=1.0)
    ap.add_argument("--samples", type=int, default=32)
    ap.add_argument("--token", default="spring-ui", help="CSS custom property prefix")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    ap.add_argument("--self-test", action="store_true", help="Run mathematical solver self-test")
    args = ap.parse_args(argv)

    if args.self_test:
        return _run_self_test()

    zeta = args.damping / (2.0 * math.sqrt(args.stiffness * args.mass))
    dur_s, lin, stops = generate_linear_stops(args.stiffness, args.damping, args.mass, args.samples)
    css = css_snippet(args.token, dur_s, lin, zeta)

    if args.json:
        print(json.dumps({
            "stiffness": args.stiffness,
            "damping": args.damping,
            "mass": args.mass,
            "damping_ratio_zeta": round(zeta, 5),
            "regime": "underdamped" if zeta < 0.999 else ("critical" if zeta <= 1.001 else "overdamped"),
            "duration_ms": int(round(dur_s * 1000)),
            "linear": lin,
            "css": css,
            "stops": stops,
        }, indent=2))
    else:
        print(f"Regime: {'underdamped' if zeta < 0.999 else ('critical' if zeta <= 1.001 else 'overdamped')} (zeta={zeta:.3f}) | Settling: {int(round(dur_s * 1000))}ms\n")
        print(css)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

