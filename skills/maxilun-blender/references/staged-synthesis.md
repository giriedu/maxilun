# Staged 3D Synthesis Contracts (Pass 0 to Pass 9)

Each pass isolates one visual or structural concern. Complete a pass, save a checkpoint `.blend` (e.g., `checkpoints/pass_02_albedo.blend`), run `scripts/scene_gate.py`, and inspect a render before unlocking the next pass.

---

## Pass 0 — Spatial Blockout & Frustum Alignment

**Goal**: Prove composition, real-world scale, and walkway/sightline clearance using untextured primitive volumes.

- **Metric baseline**: `scene.unit_settings.system = "METRIC"`, `scale_length = 1.0`. Verify hero subjects against real physical dimensions (doorways `~2.1 m`, desk height `~0.75 m`, human eye level `~1.6 m`).
- **Camera-anchored backgrounds**: Compute distant skyline, backdrop, or terrain placement along the active camera's forward horizontal ray rather than world-axis defaults so rotated cameras never expose empty void edges.
- **Clearance envelopes**: Register explicit named clearance volumes (for corridors, vehicle lanes, or camera dolly tracks) in a scene metadata dictionary (`scene["maxilun_manifest"]`) so later modeling passes never extrude geometry into reserved pathways.
- **Clip bounds**: Set `camera.data.clip_start >= 0.05` (prevent Z-buffer precision loss) and `camera.data.clip_end >= 2.5 * farthest_visible_distance`.

## Pass 1 — Manifold Geometry & Regional Repair

**Goal**: Replace blockout proxies with clean, watertight, collision-free production meshes while preserving the Pass 0 silhouette.

- **Transform hygiene**: Apply object scale (`(1.0, 1.0, 1.0)`) before sculpting, beveling, rigging, or exporting.
- **Foundation & contact grounding**: Extend ground-touching architecture or props slightly below grade (or seat exact bottom bounds onto the floor plane) so shadows never detach from floating bases.
- **Regional editing without seam tearing**: When modifying one portion of a dense mesh, partition vertices into three strict zones: *locked exterior* (`0.0 m` drift permitted), *transition ring* (interpolated smoothly), and *active edit region*. Verify shared boundary edges remain `100%` stitched (`0` new open boundary loops).
- **Subdivision shrinkage compensation**: Catmull-Clark subdivision pulls convex profiles inward by `10–25%`. Inspect the evaluated mesh (`eval_obj.to_mesh()`), never the raw control cage, and pre-inflate control vertices or add support loops so final dimensions stay within `[-5%, +2%]` of the Pass 0 envelope.

## Pass 2 — Scene-Linear Base Values

**Goal**: Establish tonal separation and figure-ground readability with pure diffuse shading before adding specular highlights or complex lighting.

- Set temporary evaluation roughness to `1.0` and specular reflection to `0.0` (or render a diffuse-color pass) so brightness hierarchy is judged purely on albedo contrast.
- Convert every hex or sRGB art-direction swatch through exact IEC 61966-2-1 linearization (`c/12.92` for `c <= 0.04045`, else `((c + 0.055)/1.055)^2.4`) before setting `Base Color`.
- Respect physical albedo limits: dark charcoal/asphalt stays above `0.02` linear for stills and `>= 0.045` linear for animated GPU renders; bright plaster/snow caps at `<= 0.82` linear.

## Pass 3 — Surface Relief & Material Layering

**Goal**: Break CG uniformity using scale-calibrated procedural or triplanar texture stacks.

- Prefer object-space box/triplanar mapping (`BOX` projection with soft blend `0.15–0.25`) for architectural concrete, plaster, stone, and wood when bespoke UV unwraps are unnecessary.
- Layer variation idempotently using named node groups (e.g., `MXL_SurfaceStack`): macro value variation → medium grain/wear → contact grime → calibrated micro-bump.
- Keep `Bump` distance grounded in real millimeters (`0.002 m` for painted metal/plaster up to `0.045 m` for rough masonry). Leaving Blender's default `1.0 m` bump distance produces harsh black terminator artifacts.
- Mask any camera-projected reference textures by surface-normal dot product (`dot(N, view_dir) >= 0.35`) so side planes blend cleanly into procedural fallback instead of streaking.

## Pass 4 — Physical Shading & Light Transport

**Goal**: Dial in realistic roughness contrast, glass/transmission, and light-bounce efficiency.

- **Matte enclosure discipline**: Ceilings, undersides, and matte plaster overhangs must hold `Roughness >= 0.85` and reduced specular weight (`<= 0.25`) to prevent grazing-angle sky reflections from turning matte surfaces mirror-like.
- **Layered glazing**: Give window panes realistic thickness or subtle proud offsets with interior backing/curtain cards so glass reflects the environment without exposing empty hollow shells.
- **GI fast paths**: On heavy multi-layered shaders, route diffuse bounce rays (`Light Path -> Is Diffuse Ray`) to a simplified average diffuse BSDF to cut fireflies and render time without changing primary camera reflections.

## Pass 5 — Physical Lighting & Color Temperature

**Goal**: Sculpt form with a deliberate warm-vs-cool contrast ratio and clean specular control.

- Separate sky illumination from sky background visibility using `Light Path -> Is Camera Ray`: run a calibrated environment intensity for indirect fill (`~0.4–0.6`) and an independent intensity for the visible backdrop (`~1.0–1.3`) so skies neither blow out interior shadows nor look muddy.
- Build a clear Kelvin hierarchy: warm practical accents (`2700–3400 K`) contrasting against cool daylight or dusk skylight (`6200–8500 K`), or calibrated studio softboxes for product scenes.
- Disable glossy ray visibility (`visible_glossy = False`) on broad invisible fill lights that would otherwise cast fake rectangular hot spots across wet floors or glossy product housings.

## Pass 6 — Atmospheric Depth

**Goal**: Introduce measurable aerial perspective without washing out foreground contrast.

- Enclose world fog inside a bounded domain mesh sized to the camera frustum rather than an infinite world volume, so distant sun/sky rays are never extinguished.
- Derive extinction density from desired horizon transmission `T` at distance `d_far`: `density = -ln(T) / d_far`, with forward-scattering anisotropy `g` in `0.45–0.70`.
- Keep `volume_bounces = 0` for clean single-scattering aerial haze unless multi-scatter clouds are the primary subject.

## Pass 7 — Dynamic Surface FX

**Goal**: Add localized motion elements (rain streaks, splashes, surface ripples, dust motes) strictly where geometry and wetness justify them.

- Set `visible_shadow = False` on falling rain/particle streaks so tiny mid-air droplets do not cast noisy dark streaks across hero faces.
- Restrict water ripples and specular wet zones to surfaces inside an explicit wet-area mask (`0..1`) and exclude sheltered overhangs using upward raycasts.

## Pass 8 — AgX Color Management & Compositing

**Goal**: Lock filmic tonal roll-off and deliver crisp final plates with all 3D datablocks frozen.

- Lock `view_transform = "AgX"` with a deliberate look (`AgX - Medium Contrast` or `AgX - Medium High Contrast`) and calibrated `exposure`.
- In headless environments (Linux/CI/cloud GPU containers), force CPU compositor execution (`compositor_device = 'CPU'`) or export clean uncomposited 16-bit PNG/EXR plates (`filter_size = 1.05 px`) for external grading/Remotion assembly.

## Pass 9 — Motion, Camera Rigs & Temporal Stability

**Goal**: Produce flicker-free, physically grounded motion across multi-frame sequences.

- Separate camera translation paths (`CAM_TrackRoot`) from subtle handheld rotation/damping (`CAM_RigOffset`) via parent hierarchies so curves stay editable.
- Pin Geometry Nodes wind, banner, or cable deformation to zero weight (`w = 0`) at anchor/wall attachments so objects never detach mid-shot.
- Render long sequences in deterministic subprocess chunks (`24–36` frames) with `use_persistent_data = False` and locked `OPENIMAGEDENOISE` (`RGB_ALBEDO_NORMAL`) so dark regions remain stable across the entire clip.
