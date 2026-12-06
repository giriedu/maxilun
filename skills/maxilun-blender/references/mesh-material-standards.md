# Mesh Topology, Material Physics & Export Standards

Quantitative thresholds enforced by `scripts/scene_gate.py` and visual inspection across modeling, shading, and export passes.

---

## 1. Watertight Mesh Quality Metrics

Measure every hero and architectural mesh on its native or evaluated polygon topology:

| Metric | Target Threshold | Failure Symptom & Remedy |
|---|---|---|
| **Non-manifold edges** | `0.0%` on closed shells (`>= 16` faces) | Broken boolean/extrude seams cause Cycles light leaks and NaN shading. Repair with `bmesh` merge-by-distance + consistent outward normal recalculation. |
| **Degenerate sliver faces** | `0` faces with `area < 1e-10 m²` | Quantized vertices spawn zero-area triangles that crash baking and deform subdiv creases. Dissolve degenerate geometry (`bmesh.ops.dissolve_degenerate`). |
| **Unintended open holes** | `0` pinholes on closed solid assets | Stray unbridged boundary loops leak volumetric fog and fail 3D/GLB culling. Cap or bridge loops explicitly; tag intentionally open curtains/sheets with `obj["maxilun_open_shell"] = True`. |
| **Quad corner distortion** | `<= 5.0%` corners outside `[30°, 150°]` | Sharp pinches wrinkle specular highlights and create shading streaks. Add support edge loops or re-topologize stretched faces. |
| **Object scale** | `(1.0, 1.0, 1.0)` within `1e-4` | Non-uniform scales warp bevel widths, normal maps, bump depth, and physics colliders. Always apply scale before texturing or exporting. |

### Narrow-Phase Collision Checks
When assembling dense interiors, streetscapes, or product kits, construct a `mathutils.bvhtree.BVHTree` from evaluated world-space meshes to verify:
- Zero mesh intrusion into registered Pass 0 clearance corridors.
- Zero unintentional overlap deeper than `0.10 m` between sibling solid structures (ignoring planned architectural contact joints such as trim collars or foundation skirts).

---

## 2. Scene-Linear Shading & Material Discipline

1. **Exact sRGB → Linear Conversion**: Never enter raw sRGB hex values directly into `Principled BSDF` inputs in Python (`bpy` expects linear floats). Use a helper:
   ```python
   def srgb_to_linear(c: float) -> float:
       return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
   ```
2. **Dark-Crush Prevention**: On GPU Cycles animations with aggressive denoising, linear albedo below `0.045` collapses into muddy black blocks over long frame ranges. Lift dark materials (`asphalt`, `charcoal`, `dark wood`) to `>= 0.045` linear and achieve visual depth through lighting ratio and AgX contrast instead.
3. **Energy Conservation**: Cap non-metallic diffuse base colors at `<= 0.82` linear so bounce light decays realistically instead of causing infinite noise amplification.
4. **No Live AO / Bevel Nodes in Animated Shots**: Screen-space or raytraced shader `Ambient Occlusion` and `Bevel` nodes fluctuate sample-to-sample under animation denoisers, creating gelatinous flickering along edges. Bake AO to static textures or model real chamfered geometry for moving cameras.

---

## 3. Target Delivery Budgets (Offline Render vs WebGL / Game Export)

| Target | Triangle Budget | Texture Resolution | Format & Packing |
|---|---|---|---|
| **Offline Cycles / EEVEE Hero Still or Film** | Guided by VRAM; keep displaced hero assets instanced | `2048–4096 px` UDIM/tiled or procedural | 16-bit PNG / multi-layer EXR (`AgX`) |
| **WebGL / Three.js Desktop (`maxilun-motion`)** | `<= 300k` scene total (`<= 80k` mobile) | `1024 px` default (`2048 px` hero closeup) | `.glb` (glTF 2.0) + Draco compression + ORM packed (`R=AO, G=Roughness, B=Metallic`) |
| **Game Engine Import (`maxilun-game`)** | LOD0..LOD2 chain per engine budget | Power-of-two (`512/1024/2048 px`) | `.glb` / `.fbx`, Y-up verified, pivot at contact base |

Always validate exported binary GLB headers (`magic == b"glTF"`, `version == 2`, non-empty `nodes` and `meshes` JSON chunk) and confirm rendered PNG/MP4 outputs have non-zero dimensions and real RGB variance rather than checking file size alone.
