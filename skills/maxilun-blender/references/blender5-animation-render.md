# Blender 4.2+ / 5.x Headless CLI, API Safety & Temporal Animation

Production notes for running `bpy` reliably across Blender 4.2 LTS and Blender 5.x on local workstations, headless Linux servers, and cloud GPU containers.

---

## 1. Blender 5.x Breaking API Replacements

Always guard scripts against APIs removed or refactored in Blender 4.2+ and 5.x:

| Legacy / Broken Pattern | Safe Blender 4.2+ / 5.x Pattern | Reason |
|---|---|---|
| `ShaderNodeTexMusgrave` | `ShaderNodeTexNoise` with `noise_type = 'MULTIFRACTAL'` / `'FBM'` | `Musgrave` node removed in 4.1+/5.x. |
| `sky.sky_type = 'NISHITA'` | Probe available enum items; prefer `'MULTIPLE_SCATTERING'` when present, else fall back to `'NISHITA'` or 360° HDRI | Sky enum updated in Blender 5.x; hardcoding crashes older or newer builds. |
| `mix.inputs["A"]` on `ShaderNodeMix` | Address sockets by `data_type` index (`VECTOR`: `inputs[4]`, `inputs[5]`; `RGBA`: `inputs[6]`, `inputs[7]`) | Duplicate socket names (`"A"`, `"B"`) resolve to the wrong float socket by default. |
| `scene.node_tree` on GPU headless | Guard version + set `scene.render.compositor_device = 'CPU'` (or configure `compositor_effects` when present) | GPU compositor in headless Linux containers frequently aborts with `EGL_BAD_MATCH`. |
| `action.fcurves` direct iteration | Support Blender 5.x slotted actions (`action.layers[].strips[].channelbags[].fcurves`) with fallback to `action.fcurves` | Direct `action.fcurves` fails on slotted actions in Blender 5.x. |
| `eval_obj.bound_box` after `SUBSURF` | Read vertices from `mesh = eval_obj.to_mesh()` then `eval_obj.to_mesh_clear()` | Headless OpenSubdiv may leave unsubdivided cage bounds cached on `bound_box`. |

---

## 2. Deterministic Sequence Rendering & Anti-Flicker Controls

Long GPU sequences fail subtly when render state drifts across frames:

1. **Disable Persistent Data on Long Sequences**: Set `scene.render.use_persistent_data = False` when rendering more than ~30 GPU frames. Cached BVH/shader buffers accumulate subtle luminance drift and dark-region collapse across long chunks.
2. **Subprocess Chunking**: Split sequences into independent `24–36` frame headless CLI batches (`blender -b scene.blend -s 1 -e 36 -a`). Each subprocess starts with a clean GPU heap and recovers trivially on preemption.
3. **Pack External Textures Before Cloud Transfer**: Run `bpy.ops.file.pack_all()` before saving a `.blend` destined for a remote worker so relative image paths never turn magenta.
4. **Temporal Denoiser Lock**: Configure `scene.cycles.use_denoising = True`, `scene.cycles.denoiser = 'OPENIMAGEDENOISE'`, and `scene.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'`. Avoid OptiX denoiser on minimal Linux containers missing `/usr/share/nvidia/nvoptix.bin`.
5. **Compute Backend Routing**:
   - Consumer / Workstation RT-Core GPUs (`RTX`, `L4`, `L40`, `T4`): select `OPTIX` backend.
   - Compute-only Datacenter GPUs (`A100`, `H100`, `V100`): select `CUDA` backend (OptiX RT cores are absent).
   - Fallback when no verified GPU is enumerated: `CPU` with explicit sample budget.
6. **Luminance Drift Audit**: After rendering a sequence, sample mean frame luminance `Y` across rendered frames. Flag any single-frame jump `> 25%` (unless an intentional cut/flash is specified) as a flicker/exposure defect.

---

## 3. Detached Long-Running Renders & Clean Verification

When running headless sequence renders on remote or local shells:
- Redirect stdout/stderr to a timestamped log file and launch with `--python-exit-code 1` so Python exceptions immediately terminate the batch with a non-zero exit code instead of silently rendering blank default cubes.
- Encode PNG frame sequences to universal H.264 MP4 with `ffmpeg -framerate <fps> -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 out.mp4` and verify stream integrity via `ffprobe`.
