# Photorealistic Software Photography & Measured Device Staging

Guidelines for generating editorial product visuals, launch hero stills, and social cards that depict real software inside physically plausible hardware and room environments rather than flat sticker mockups. Pair with `maxilun-blender` when full 3D path-traced staging is needed, and with `maxilun-craft` (`references/design-engineering-canvases.md`) for measured bezel specs.

---

## 1. Native Viewport Capture Before Staging

1. **Match physical screen metrics**: Render the target website or app at the exact logical viewport of the staged hardware (laptop `1440×900` / `1512×982`, phone `390×844` / `402×874`, tablet `1024×1366`) at `2x` DPR with real domain data and crisp font rendering.
2. **Compose for camera readability**: Frame the hero screen area so key typography stays legible even at angled three-quarter views or tight close-ups; avoid microscopic `10px` body tables on hero cards.
3. **Eliminate capture artifacts**: Hide OS notification popups, cursor artifacts, scrollbar overlays, and dev-server error badges before snapping the source texture.

---

## 2. Physical Device Proportions & Room Lighting

1. **Real-world units**: Construct device chassis, bezel thickness, screen glass recess, keyboard deck, and desk surfaces in metric dimensions (`millimeters` / `meters`) so camera focal length (`35 mm` desk wide, `50 mm` three-quarter hero, `85 mm` tight UI macro) produces authentic perspective foreshortening.
2. **Natural room lighting**: Light the scene with directional window key light (soft warm daylight or cool overcast), subtle opposite-side bounce fill, and realistic screen self-emission illuminating nearby desk matte surfaces (`emission strength` calibrated so screen highlights never clip pure white).
3. **Optical depth of field & surface finish**: Keep focal plane locked sharply on the primary UI callout while gently softening distant bezel corners and background desk geometry (`f/2.8–f/5.6` equivalent). Apply subtle micro-roughness to aluminum/matte tabletops and gentle anti-reflective glass sheen so specular glare never obscures UI text.

---

## 3. Deliverable Selection Matrix

| Shot Type | Focal Framing | Primary Use Case |
|---|---|---|
| **Close-up UI macro** | Tight angled crop (`85 mm`), shallow focus on key widget/type | Changelog announcements, detail polish showcases, design-system launch posts |
| **Three-quarter desk shot** | Medium angle (`50 mm`) showing laptop/phone resting on natural desk surface | Landing page hero visual, press kit, launch blog header |
| **Full-device studio frame** | Clean orthographic or gentle elevation (`50 mm`) with calibrated bezel | App Store / Play Store cards, documentation headers, comparison grids |

