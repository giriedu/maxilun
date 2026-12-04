# Headless Blender (`bpy`) & Provable 3D Export Pipeline

Deterministic headless Blender (`blender --background --python script.py`) pipeline for authoring calibrated 3D product scenes, packing ORM materials, exporting web-ready glTF/GLB assets, and mechanically verifying every output.

---

## 1. Deterministic `bpy` Scene Initialization & Units

Always wipe startup defaults so renders never inherit machine-specific workspace state:

```python
import bpy
import math

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 1.0
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"  # Set "GPU" only after verifying CYCLES preferences in headless env
scene.cycles.samples = 96
scene.cycles.use_denoising = True
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium Contrast"
scene.view_settings.exposure = 0.0
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
```

---

## 2. Calibrated Lighting, Camera Turntable & Material Normalization

1. **Domain-Grounded Three-Point Rig**: Create dedicated Key (`AREA`, large soft spread `45°`), Cool Fill (`0.3x` key power), and Edge Rim (`0.6x` key power behind subject) lights instead of arbitrary flat ambient world lighting.
2. **Apply Scale & Origin Before Animation/Export**: Run `bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)` on exported hero meshes so non-uniform scales never warp normals or web physics colliders.
3. **ORM Channel Packing (66% VRAM Reduction for `web3d-asset-pipeline.md`)**: Pack grayscale Ambient Occlusion (`R`), Roughness (`G`), and Metallic (`B`) maps cleanly inside compositor or Pillow before binding `gltf_orm` nodes in Principled BSDF. Keep albedo/ORM textures `<= 1024px` (`<= 2048px` for closeup hero props) in power-of-two dimensions.

---

## 3. Web-Ready GLB Export + Draco Compression

```python
bpy.ops.export_scene.gltf(
    filepath="/abs/out/asset.glb",
    export_format="GLB",
    export_apply=True,
    export_yup=True,
    export_texcoords=True,
    export_normals=True,
    export_tangents=False,
    export_materials="EXPORT",
    export_image_format="AUTO",
    export_animations=True,
    export_draco_mesh_compression_enable=True,
    export_draco_mesh_compression_level=6,
    export_draco_position_quantization=14,
)
```

---

## 4. Provable Output Verification (Never Trust File Size Alone)

Before marking any headless Blender render or asset export `[CONFIRMED]`, verify file structure mathematically:

| Artifact | Required Deterministic Probe | Reject Condition |
|---|---|---|
| **PNG / WebP Still** | Verify `width > 0`, `height > 0`, and non-zero pixel variance across RGB channels | Solid black (`0,0,0`), solid transparent alpha `0`, or clipped all-white frame |
| **GLB Binary Container** | Read 12-byte header magic == `b"glTF"`, `version == 2`, parse JSON chunk, confirm `len(nodes) > 0` and `len(meshes) > 0` | Truncated binary, empty node tree, missing animations when rigged |
| **MP4 Turntable Render** | Run `ffprobe -v error -show_streams -show_format` -> verify `codec_name=h264`, `pix_fmt=yuv420p`, `nb_frames > 0` | `0`-frame container, `yuv444p` (unplayable in iOS/Safari), missing audio/video stream |
| **Decimated Triangle Count** | Check scene `mesh.polygons` total against `web3d-engine-playbook.md` budget (`<= 300k` desktop, `<= 80k` mobile) | Un-decimated raw sculpt exceeding web GPU budget |
