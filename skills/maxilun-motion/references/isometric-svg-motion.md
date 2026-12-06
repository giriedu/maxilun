# 3D-Projected Flat Isometric SVG Motion

Author crisp, geometric flat-isometric illustrations (hardware, cards, terminals, packets, mechanical modules) that animate smoothly in live pages using inline SVG without WebGL overhead or raster video weight.

---

## 1. Core Projection Architecture

Rather than distorting flat 2D shapes with approximate CSS `skew()` transforms (which break depth ordering during rotations or flips), model each object in lightweight 3D coordinates and project vertices into SVG `<path d="...">` strings per frame:

1. **Single Hero Subject**: Center the scene on one functional mechanism with a clear cycle—start, travel, and physical settle—supported by at most `0–2` secondary props. Never add idle floating clutter with no settle.
2. **2:1 Dimetric / Isometric Basis**: Project world points `(x, y, z)` through a fixed orthographic matrix so horizontal edges sit cleanly along the `2:1` slope (`~26.57°`) and vertical edges remain strictly upright.
3. **Painter's Depth Order & True 3D Clipping**:
   - Build static background housing once in back-to-front order.
   - When an object emerges from a slot or container (e.g., receipt leaving a terminal, card sliding from a sleeve), clip its 3D polygons against the slot plane (`z >= slotZ`) *before* 2D projection. A flat 2D SVG `<clipPath>` lacks depth awareness and leaks hidden back faces through container walls.

---

## 2. Physical Motion Curves & Loop Integrity

- **Ballistic arcs**: drive horizontal travel `(x, y)` linearly in normalized phase `p` while lifting vertical altitude along a true parabola `z = lerp(z0, z1, p) + 4 * H * p * (1 - p)` so gravity reads authentically.
- **Axis rotations & continuous seams**: match the end orientation of phase `N` exactly to the opening angle of phase `N + 1` (using full `2π` turns plus exact landing tilt) so a `2.0 s` cycle loops with zero single-frame pop.
- **Physical settle**: let coins, discs, or lids decelerate naturally onto the resting plane before holding briefly (`120–240 ms`) so the eye registers completion.

---

## 3. Velocity-Scaled Motion Echo (No Isotropic Blur)

Fast flips or launches look strobed at 60 FPS without motion cues, yet CSS/SVG `feGaussianBlur` smears uniformly in all directions and breaks curved trajectories:

- Sample the 3D pose at `2–4` sub-frame offsets behind the current timestamp (`t - k * dt`) whenever angular or linear velocity exceeds a threshold, projecting lightweight translucent silhouette trails behind the leading face.
- At rest or low speed, emit zero echo copies to save DOM/paint cost.

---

## 4. Performance, Stroke Polish & Accessibility Gates

- **Consistent bold-outline stroke width**: keep stroke widths optically uniform across viewport scaling (`vector-effect="non-scaling-stroke"` or scale-compensated stroke tokens) with `stroke-linejoin="round"` to avoid razor-sharp miter spikes during acute flips.
- **60 FPS budget**: drive all pose updates from a single `requestAnimationFrame` loop (or local GSAP timeline with `ctx.revert()` cleanup), pre-allocate scratch vectors outside the loop, and pause updates via `IntersectionObserver` when scrolled off-screen.
- **Reduced motion (`prefers-reduced-motion: reduce`)**: stop the loop immediately and render one clean, well-composed hero keyframe pose with full `<title>` and `role="img"` (or `aria-hidden="true"` when purely illustrative beside descriptive copy).
- **Offline / video export parity**: when capturing the exact SVG animation to H.264 MP4 (`maxilun-cinecode`), step the timeline deterministically at fixed `dt = 1/60` rather than wall-clock time so every exported frame matches live playback.
