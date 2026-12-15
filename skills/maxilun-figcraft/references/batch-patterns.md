# FigCraft MCP Batch & Node Construction Patterns

Abstract, engine-accurate FigCraft MCP payload schemas, origin-derived token formulas, whisper-light optical elevation, zero-clipping Auto Layout rules, and 6-state handoffs for live canvas operations (`figcraft` / `figcraft_figcraft-live`).

> **Anti-Cloning Rule:** Never copy placeholder tokens, hex values, widget titles, or person names from documentation into a live project canvas. Derive every colour, font, layout topology, metric, and locale-authentic name fresh from the target product's Brief and Origin.

---

## 1. Atomic Batch Payload Schema (Real FigCraft MCP Contract)

Always bundle parent frames, children, icons, and typography into a single atomic `batch` transaction with `"onError": "abort"` and `"select": false`. Use `"command": "node.create"` with style properties inside `"props"`. Replace every `<origin-...>` placeholder with values derived from the product Brief:

```json
{
  "document": 1,
  "label": "Create Task-First Master-Detail Workspace",
  "onError": "abort",
  "commands": [
    {
      "command": "node.create",
      "as": "workbenchSheet",
      "params": {
        "type": "frame",
        "parent": 1024,
        "name": "Workspace_Sheet",
        "select": false,
        "width": 780,
        "props": {
          "layout": "vertical",
          "gap": 16,
          "padding": 24,
          "sizingH": "fill",
          "sizingV": "hug",
          "cornerRadius": 14,
          "fill": "<origin-surface-hex>",
          "strokes": [{"type": "solid", "color": "<origin-hairline-hex>"}],
          "strokeWeight": 1,
          "effects": [
            {
              "type": "dropShadow",
              "color": "<origin-neutral-shadow-rgba-alpha-<=0.08>",
              "offset": [0, 4],
              "radius": 14
            }
          ]
        },
        "children": [
          {
            "type": "frame",
            "name": "Sheet_Header",
            "props": {
              "layout": "horizontal",
              "mainAlign": "spaceBetween",
              "crossAlign": "center",
              "sizingH": "fill",
              "sizingV": "hug"
            },
            "children": [
              {
                "type": "text",
                "name": "Workspace_Title",
                "text": "<domain-workspace-title-never-a-greeting>",
                "props": {
                  "fontFamily": "<installed-modern-ui-grotesque>",
                  "fontStyle": "SemiBold",
                  "fontSize": 20,
                  "fill": "<origin-ink-primary-hex>"
                }
              },
              {
                "type": "frame",
                "name": "Primary_Action_Button",
                "props": {
                  "layout": "horizontal",
                  "gap": 8,
                  "padding": [10, 16, 10, 16],
                  "crossAlign": "center",
                  "sizingH": "hug",
                  "sizingV": "hug",
                  "cornerRadius": 10,
                  "fill": "<origin-single-solid-accent-hex>"
                },
                "children": [
                  {
                    "type": "vector",
                    "name": "Icon_Plus",
                    "width": 16,
                    "height": 16,
                    "path": "M8 3 V13 M3 8 H13",
                    "props": {
                      "strokes": [{"type": "solid", "color": "<origin-accent-ink-hex>"}],
                      "strokeWeight": 1.75
                    }
                  },
                  {
                    "type": "text",
                    "name": "Button_Label",
                    "text": "<verb-plus-object-cta>",
                    "props": {
                      "fontFamily": "<installed-modern-ui-grotesque>",
                      "fontStyle": "SemiBold",
                      "fontSize": 14,
                      "fill": "<origin-accent-ink-hex>"
                    }
                  }
                ]
              }
            ]
          }
        ]
      }
    }
  ]
}
```

---

## 2. Origin-Derived Token Formula (Zero Canned Presets)

Compute every canvas hex from OKLCH using `../maxilun-craft/scripts/color.py oklch2hex <L> <C> <H>` and verify contrast with `color.py contrast <fg> <bg>` instead of copying fixed hex tables:

| Canonical Token | OKLCH Starting Range (Light Canvas) | OKLCH Starting Range (Dark Canvas) | Contrast / Discipline |
|---|---|---|---|
| `--bg` | `L 0.96–0.98, C 0.004–0.010, H <origin>` | `L 0.14–0.17, C 0.006–0.014, H <origin>` | Never default to warm-cream `#FBF9F5` unless literal print/editorial |
| `--surface` | `L 1.00, C 0` | `L 0.19–0.22, C 0.008–0.016, H <origin>` | Distinct step from `--bg` + crisp 1px `--line` |
| `--sunken` | `L 0.93–0.95, C 0.006–0.012, H <origin>` | `L 0.11–0.13, C 0.006–0.012, H <origin>` | Inset table heads, input wells, chart tracks |
| `--line` | `L 0.88–0.91, C 0.006–0.012, H <origin>` | `L 0.28–0.32, C 0.010–0.016, H <origin>` | Subtle 1px structural hairline |
| `--text` | `L 0.18–0.22, C 0.008–0.016, H <origin>` | `L 0.93–0.96, C 0.004–0.010, H <origin>` | `>= 7:1` reading target |
| `--text-2` | `L 0.42–0.48, C 0.008–0.016, H <origin>` | `L 0.72–0.78, C 0.008–0.014, H <origin>` | `>= 4.5:1` WCAG AA |
| `--accent` | `L 0.44–0.54, C 0.12–0.18, H <brand>` | `L 0.70–0.78, C 0.10–0.15, H <brand>` | **One-Solid-Accent Budget**: max 1 solid primary CTA per screen |
| `--accent-soft` | `L 0.94–0.96, C 0.02–0.04, H <brand>` | `L 0.24–0.28, C 0.04–0.06, H <brand>` | Active rows, active nav tint, subtle selections |

- **Reject Unchosen Defaults**: Do NOT default to midnight-navy `#0C1A30` + royal-blue `#1D5BD6` + amber `#F5B83D` unless the real institution's brand is literally navy + royal-blue + amber, and even then avoid heavy glowing shadows and pastel icon-box soup.
- **Typography Verification**: Probe an installed modern UI grotesque (`Plus Jakarta Sans`, `DM Sans`, `Figtree`, `IBM Plex Sans`, `Public Sans`, `Instrument Sans`, `Hanken Grotesk`, `Manrope`) on the very first text node and check `warnings`. Never ship raw `Segoe UI`, `Arial`, `Consolas`, or editorial serifs (`Merriweather`, `Georgia`, `Newsreader`, `Lora`) on operational/app UI.

---

## 3. Crisp Elevation, Geometry Hygiene & Icon Rules

- **Whisper-Light Elevation (No Colored Glows)**:
  - Resting operational card: `1px` `--line` stroke + `{"type": "dropShadow", "color": "#0F172A0A", "offset": [0, 2], "radius": 8}` (alpha `<= 0.08`).
  - Floating popover/sheet: `{"type": "dropShadow", "color": "#0F172A12", "offset": [0, 8], "radius": 18}` (alpha `<= 0.10`).
  - **BANNED**: Colored button glow shadows (`#1D5BD640`) and heavy muddy dark shadows (`alpha >= 0.22, radius >= 24`).
- **Crisp Radii (No Bubble-Card Monotony)**:
  - Operational desktop cards/sheets: `10–14px`; buttons/inputs: `8–10px`; concentric inner radius `max(4, outer - padding)`.
  - Reserve `20–24px` strictly for at most one mobile sheet top-curve or hero spotlight container — never 15–20 puffy `24px` bubble cards across one screen.
- **Zero Clipping & Zero Overlap**:
  - Set `sizingV: "hug"` on every card, tile, and table container whose children include wrapped text.
  - Keep `clip: false` (or `>= 16px` vertical padding) on button-row wrappers so shadows never slice off cleanly along a tight container edge.
  - Never place decorative spot illustrations in freeform/absolute coordinates overlapping text nodes.
- **Clean Vector Icons (No Pastel Icon Boxes `CMP-021`)**:
  - Place `16–20px` `"type": "vector"` icons (`strokeWeight: 1.5–1.75`) directly beside labels or inside a quiet uniform hairline/neutral surface — NEVER wrap every service icon in rainbow pastel rounded squares (`#EFF6FF`, `#FEF3C7`, `#ECFDF5`).

---

## 4. Authentic Copy, Data Consistency & Pre-Handoff Gate

- **Fresh Locale-Authentic Data**: Invent fresh, plausible names, document titles, and numbers tailored to the specific client/region. Never use `Contoh Siswa A`, `User 1`, `0812-xxxx-xxxx`, `Lambang (placeholder)`, greeting headlines (`Selamat siang, ...`), or recycled names from skill docs.
- **Internal Arithmetic Check**: Verify that every count, status breakdown, badge number, and table total on the same screen adds up identically before running `canvas_gate.py`.
- **Mandatory 6-State Matrix**: Build explicit frames for `Idle`, `Loading Skeleton`, `Populated`, `Empty + Primary CTA`, `Pending / Mutating`, and `Error + Inline Recovery` with zero emoji glyphs (`CMP-003`) and zero clipped shadows.
- **Pre-Handoff Verification**:
  1. Export document structure via `inspect_document` (`depth: 6`, including `x, y, width, height, fills, strokes, effects, cornerRadius, layout, fontFamily, fontStyle, fontSize, characters, children`).
  2. Run `python scripts/canvas_gate.py <inspect.json> --register showcase --strict` and resolve every finding (`exit 0`).
  3. Inspect 1:1 `screenshot` PNGs of every desktop (`1440px`) and mobile (`375px`) artboard.

Attach this handoff footer when passing verified FigCraft frames to `maxilun-motion` and `maxilun-frontend`:

- **Layout breakpoints**: `375px` mobile and `1440px` desktop artboards verified at 1:1 scale with `0` clipped text/shadow nodes and `canvas_gate.py` `0 errors`.
- **Motion targets**: Identify shared-element `view-transition-name` keys, `layoutId` active rail/tab indicators, subtle state transitions, and static chrome.
- **Token export**: Export exact `--bg`, `--surface`, `--sunken`, `--line`, `--text`, `--accent`, `--accent-soft`, `--r`, `--r-lg`, and whisper-light shadow tokens aligned with `tokens.md`.
