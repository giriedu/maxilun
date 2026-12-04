# Reference analysis

Mandatory whenever the user supplies reference images, screenshots, links, or names a style they want matched. Skipping it is how output ends up "tidy but plain": the rules get applied, the reference does not.

Order: capture, Reference Sheet, take vs refuse, register and direction, Brief, build, compare, defect list, fix.

## 1. Capture

- Local image: read it at full size. If it is large, also read crops (header, hero, a component) so detail survives downscaling.
- Link to a static page: render it with `python scripts/render.py <url> --widths 1440,390 --out refs/`. Open every PNG.
- Link to a gallery or portfolio site that blocks plain fetch (Behance and similar): use the browser tool to open a real tab, wait for images, and capture the visible case-study frames. Plain fetch returns a login wall or empty shell; do not infer a design from that.
- Long pages: scroll captures, one frame per section, at the same viewport width. Name them `ref-01-hero.png`, `ref-02-bento.png`.
- Video or animation reference: capture 3 frames (start, mid, end) and write the motion in words (duration, easing family, what moves).
- Browser chrome, site navigation and overlays of the host site are not part of the design. Crop them out of analysis.
- If a link cannot be captured, say so and ask for a screenshot. Never invent what was behind the wall.

## 2. Reference Sheet

Fill one sheet per reference (or one merged sheet if they share a family). Measure instead of guessing. Hex values must come from sampling pixels or running a colour tool on a sampled pixel; a guessed hex is wrong by enough to break the feel. Use `python scripts/color.py hex2oklch <sampled>` to name and compare, and `contrast` for text pairs.

```
REFERENCE SHEET: <ref id / filename>
Surface type:        dashboard | editor | marketing hero | e-commerce | portfolio | ...
Viewport captured:   <w x h>, device assumptions

GRID AND PROPORTIONS
  Overall structure:     (rail / header / canvas / inspector / hero / bento) with ASCII sketch
  Key ratios:            panel : canvas, rail width, hero object height : hero height
  Margins and gutters:   px at the captured width (convert to scale steps)
  Radii:                 outer, card, chip, button (px); nesting rule observed?
  Alignment devices:     overlap, bleed, crop, off-grid element and by how much

SPACING RHYTHM
  Base unit guess (4 or 8), section gap, card padding, row height, list density

TYPE
  Pair:                  display family character + UI family character (describe, do not name a brand)
  Scale:                 sizes observed, ratio between steps, display : body ratio
  Behaviour:             weight, tracking, line-height, case, cropping, layering with imagery
  Numerals:              tabular? size of hero number

PALETTE (sampled, named by ROLE)
  Ground:       #______  oklch(...)
  Surface:      #______
  Ink:          #______
  Muted ink:    #______
  Accent:       #______  (used where: ______ only)
  Secondary accent: #______ (used where: ______ only)
  Status:       #______
  Relationship: e.g. one saturated ground + cream type; deep navy + one electric accent
  Text pairs measured: fg/bg -> ratio, pass/fail

DEPTH RECIPE
  Layers back to front:  e.g. ground, blobs, panel, float card
  Shadow:                offsets, blur, alpha, tint (estimate then tune against render)
  Glass:                 fill alpha, blur px, border alpha, highlight
  Glow:                  source, colour, size, what sits in front of it
  Texture / grain / noise: yes/no

IMAGERY APPROACH
  Hero object:           cut-out photo | portrait | 3D | illustration | UI screenshot
  Treatment:             crop, tilt, shadow, rim light, scale vs frame
  Illustration style:    flat / geometric / textured; palette size (describe vocabulary only)
  Slots I must specify:  list, with size, aspect, alpha, who supplies

SIGNATURE DEVICE
  The one thing that makes it memorable, in one sentence.

COMPONENT ANATOMY
  For each recurring component: parts, sizes, states, spacing
  (file tile, avatar stack, filter bar, icon rail, bento tile, thumbnail strip, inspector, info card, chip, tilted card)

DECORATIVE vs FUNCTIONAL
  Functional (carries meaning or action): ...
  Decorative (removable without loss): ...

MOTION (if observable)
  Entrance, hover, ambient, scroll behaviours

WEAKNESSES NOTICED
  Contrast failures, tiny text, colour-only status, unclear hierarchy, anything not to copy
```

Rules for the sheet:
- Describe observed patterns and measurable properties. Do not transcribe the reference's copy, brand name, logo, or illustration content into the sheet beyond what is needed to identify the file.
- Every row is filled or marked "not visible".
- If two references disagree, keep two sheets; the merge happens in section 4.

## 3. Take versus refuse

**Take (principles)**: structure and proportions; colour relationships; depth system; type behaviour and scale ratios; component anatomy; the signature device as a technique; spacing rhythm; imagery approach.

**Refuse (always)**: brand names, logos and wordmarks; headline and body copy; the illustrations and product or portrait photographs; custom icon sets drawn for that brand; exact layout of a distinctive page reproduced one-to-one; any recognisable character or person. The deliverable is original: new name, new copy, new illustration vocabulary, user-supplied or honestly placeholdered imagery.

Write a two-column table in the Brief: `Taking` and `Refusing`. If the user explicitly asks for a recreation of a reference for their own internal use, still replace the identity; say what was replaced.

## 4. Map to register and direction

1. Decide `register: utility` or `register: showcase` for each surface (see `showcase-registers.md`). The reference suggests; the product's users and frequency of use decide.
2. Pick the closest pattern id from `showcase-registers.md` (for example P1 staged-panel-on-backdrop, P4 colour-flood-hero-with-cropped-wordmark) or state that none fits and describe the new pattern in the Brief.
3. Pick a direction id with `python scripts/direction.py` and record deviations from it (hue, radius, type pair) that the reference requires.
4. Merge multiple sheets: one ground, one accent family, one signature device. If references each bring their own device, pick the strongest and demote the others to a detail.

## 5. Brief citing the sheet

The Brief must contain, in this order:

- Register and pattern id, direction id.
- Reference Sheet summary: the 5-8 measured facts that drive the build (ratios, palette by role with measured values, depth recipe, type behaviour, signature device).
- Taking / Refusing table.
- Imagery slots with size, aspect, alpha requirement, owner (user supplies, or labelled placeholder).
- Adaptation notes where the product or users diverge from the reference.
- Guardrails: contrast pairs to be measured, mobile downgrade, reduced-motion behaviour.
- The comparison viewport (same as the capture, plus 390 mobile).

## 6. Compare against the references

After building, render at the same viewport as the capture:

```
python scripts/render.py page.html --widths 1440,390 --greyscale --squint --out out/
```

Open the render beside the reference (same crop) and walk the checklist. Record a defect list: item, observed, reference, severity, fix. Fix, re-render, repeat until no high-severity defects remain. Maximum two full passes, then report what is left and why.

### Comparison checklist

Structure
- [ ] Same overall skeleton and region proportions (within about 10%)?
- [ ] Signature device present and dominant?
- [ ] Element overlaps and bleeds match (what covers what, by how much)?
- [ ] Squint render: the same one or two things pop as in the reference?

Spacing and shape
- [ ] Gutters, card padding and row heights at the same rhythm?
- [ ] Radii at the same scale and nested correctly?
- [ ] Density equal (not emptier, not busier)?

Type
- [ ] Display : body size ratio within 15% of the reference?
- [ ] Tracking, line-height, weight behaviour match (tight display, relaxed body)?
- [ ] Cropped or layered type works and remains legible?
- [ ] Numerals tabular where the reference uses them?

Colour
- [ ] Ground, accent and ink match the measured sheet within perceptual tolerance (check with `color.py hex2oklch` on sampled pixels from the render)?
- [ ] Accent used only where the reference uses it?
- [ ] Greyscale render keeps hierarchy?

Depth
- [ ] Layer order matches; shadows have the same softness and tint?
- [ ] Glass, glow and blob effects present at the same intensity (not louder)?
- [ ] Only one glow source?

Imagery
- [ ] Hero object scale and placement match?
- [ ] Slots are real images or honestly labelled placeholders (no fake photos)?
- [ ] No reference imagery or copy leaked in?

Quality gates (must hold even when the reference does not)
- [ ] Text contrast AA measured on every pair, including worst gradient region.
- [ ] Focus visible, touch targets 44px on mobile.
- [ ] `prefers-reduced-motion` and `prefers-reduced-transparency` handled.
- [ ] 390px layout intentional, no horizontal scroll, blur layers within budget.
- [ ] Not a template: copy, numbers and imagery specific to this product.

Defect list format:

```
| # | Region | Observed | Reference | Severity | Fix |
|---|--------|----------|-----------|----------|-----|
| 1 | hero   | wordmark 14vw | 26vw  | high     | raise clamp, crop bottom |
```

## 7. References that conflict with the real users

A reference is an aesthetic, not a requirement. When it clashes with who uses the product, keep the principle and change the execution, and tell the user why in one short paragraph.

Typical conflicts and honest adaptations:

| Reference trait | Conflict | Adaptation |
|---|---|---|
| Dark neon glass console | Village clinic staff, older users, bright rooms, cheap screens | Keep the layered depth and one accent, but use a light ground with high contrast text, larger type (16px+), solid cards instead of blur, no glow; neon becomes a single clear status accent |
| Tiny grey 11px metadata | Low-vision users, sunlight on mobile | Raise to 12-13px minimum, ink at 4.5+ contrast; keep hierarchy through weight and spacing |
| Heavy blur and parallax | Mid-range Android, patchy connections | Apply downgrade rules in `showcase-registers.md`: solid fills, static blobs, no loops |
| Giant cropped wordmark | Long or unfamiliar brand name, non-Latin script | Crop less, shorten display text to the logotype, keep the full name legible elsewhere in H1 or nav |
| Colour-only status chips | Colour vision deficiency | Add icon or text label |
| Icon-only rail | Non-technical staff | Add labels (expanded rail or tooltips plus visible text on first use) |
| Image-first hero with a stock-look product | No real photography available | Honest placeholder with a spec, or a typographic hero; never a fake image |
| Playful illustration card upgrade | Serious or regulated domain (health, legal, finance) | Replace with a plain, factual card; keep layout and placement |
| Dense analytics panels | Occasional users | Reduce to 3-5 widgets, plain-language labels, one primary action |
| Western names and currencies in samples | Indonesian users | Use locale-appropriate names, IDR formatting, local date formats, Bahasa Indonesia labels where the product ships in it |

Process:
1. State the conflict in the Brief under "Adaptation notes".
2. Name what is kept (the principle) and what changes (the execution).
3. Never silently drop the reference's character: if the adaptation removes the signature device, offer a safer variant of the device (for example solid colour flood instead of glow) so the result still feels related.
4. If the user insists on the literal reference against their users' needs, build it as asked on showcase surfaces, keep the functional surfaces accessible, and flag the risk once.
