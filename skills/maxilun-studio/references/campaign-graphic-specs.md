# Multi-Platform Campaign Graphic Specs & Visual Purity Layout Rules

Deterministic canvas dimensions, safe zones, and typographic rules for social posts, carousels, posters, and multi-channel campaign batches.

---

## 1. Platform Canvas & Safe-Zone Matrix

Design each aspect ratio around its real reading distance and platform UI overlays—never blindly scale one square layout across vertical and horizontal formats:

| Format | Target Pixels | Ratio | Safe-Zone Margins (Keep Text/CTA Inside) | Primary Use |
|---|---|---|---|---|
| **Portrait Feed / Carousel** | `1080 × 1350` | `4:5` | `72 px` horizontal, `96 px` top/bottom | Instagram/LinkedIn high-retention carousels |
| **Square Post** | `1080 × 1080` | `1:1` | `72 px` all sides | Universal cross-post cards & catalog tiles |
| **Vertical Story / Reel Cover** | `1080 × 1920` | `9:16` | `96 px` left/right, `250 px` top, `340 px` bottom | Reels/TikTok/Shorts covers (avoids caption & icon chrome) |
| **Landscape Banner / Slide** | `1920 × 1080` | `16:9` | `120 px` horizontal, `96 px` vertical | YouTube thumbnails, webinar slides, widescreen headers |
| **Social Link Card (OG)** | `1200 × 630` | `1.91:1` | `64 px` all sides | Open Graph / X / LinkedIn share previews |
| **Print Poster (A4 @ 300 DPI)** | `2480 × 3508` | `1:1.414` | `140 px` margin + `36 px` bleed | Physical posters, flyers, event signage |

---

## 2. Visual Hierarchy & Purity Rules for Graphics

1. **One Focal Anchor Per Frame**: Every slide or poster gives 50%+ visual priority to one subject—a real product capture, a single decisive metric, a structured diagram, or a bold headline. Never cram four equal stat boxes onto a single social tile.
2. **Carousel Narrative Flow**:
   - *Slide 1 (Hook)*: Concrete tension, outcome, or visual contrast readable in under 2 seconds at phone thumbnail size (`>= 64 px` display type on `1080 px` canvas). No vague eyebrow dots (`CMP-023`).
   - *Middle Slides (Mechanism)*: One idea per slide, consistent baseline grid and page index (`02 / 07` in `tabular-nums`), visual progression rather than repeated text walls.
   - *Final Slide (Action)*: One specific next step matching the campaign UTM destination.
3. **Typography & Contrast Floor**:
   - Maximum **2 font families** across a campaign; never use uncalibrated system defaults or rainbow gradient text (`TYPO-008`).
   - Minimum body text `>= 28 px` on `1080 px`-wide mobile social graphics so captions stay readable without pinching.
   - Contrast `>= 4.5:1` for text over solids or photography (always apply a calibrated scrim over imagery; never rely on naked drop-shadows).
4. **Zero Emoji & Zero Fake Gloss**: Replace Unicode emoji bullet points (`CMP-003`) with geometric monochrome vector marks or clean typographic alignment. Avoid generic glowing blobs (`CMP-019`) and stock 3D spheres (`CMP-016`).

---

## 3. Multi-Platform Batch Export & Cross-Asset QC

When producing a multi-format campaign from one master brief:
1. Lock a shared token manifest (palette hex/OKLCH, font files, logo variant, CTA phrasing, campaign ID).
2. Re-compose layout zones per ratio (`4:5` stacked editorial vs `16:9` split vs `9:16` centered-safe-zone) instead of stretching or letter-boxing.
3. Run `<python> "<skill-dir>/scripts/campaign_qc.py" --check-dir <out-dir>` to verify aspect ratios, SVG accessibility (`viewBox` + `<title>`), zero placeholder strings, and zero emoji pollution before shipping.
