# FigCraft MCP Batch & Node Construction Patterns

Validated payload schemas, canonical design tokens, concentric auto-layout geometry, and 6-state frame handoffs for FigCraft desktop Live Canvas operations (`figcraft_figcraft-live`).

---

## 1. Atomic Batch Payload Schema

Always bundle parent frame creation, child cards, and typography into a single atomic `batch` transaction with `"onError": "abort"` using non-saturated Origin fonts (`Public Sans`, `IBM Plex Sans`, `Commit Mono`, `Newsreader`):

```json
{
  "document": 1,
  "label": "Create Asymmetric Bento Section",
  "onError": "abort",
  "commands": [
    {
      "action": "node.create",
      "type": "FRAME",
      "as": "bentoRoot",
      "params": {
        "parent": 1024,
        "name": "Bento_Container",
        "select": false,
        "width": 1200,
        "height": 560,
        "layout": "horizontal",
        "gap": 16,
        "padding": 12,
        "fills": [{"type": "SOLID", "color": "#111318"}],
        "cornerRadius": 20
      }
    },
    {
      "action": "node.create",
      "type": "FRAME",
      "as": "colPrimary",
      "params": {
        "parent": {"$ref": "bentoRoot"},
        "name": "Card_Primary_8col",
        "select": false,
        "sizingH": "fill",
        "sizingV": "fill",
        "layout": "vertical",
        "gap": 16,
        "padding": 8,
        "fills": [{"type": "SOLID", "color": "#1A1D24"}],
        "strokes": [{"type": "SOLID", "color": "#2E3440"}],
        "strokeWeight": 1,
        "cornerRadius": 8
      }
    },
    {
      "action": "node.create",
      "type": "TEXT",
      "params": {
        "parent": {"$ref": "colPrimary"},
        "name": "Headline_Text",
        "select": false,
        "characters": "Operational Metric Ledger",
        "fontSize": 24,
        "fontFamily": "Public Sans",
        "fontWeight": "600",
        "fills": [{"type": "SOLID", "color": "#F3F4F6"}]
      }
    }
  ]
}
```

---

## 2. Canonical Design Token Parity (`#RRGGBB` <-> `tokens.md`)

Map OKLCH web tokens (`maxilun-craft/references/tokens.md`) directly to 6-digit hex fills on FigCraft canvases so Figma/FigCraft artboards translate 1:1 into frontend CSS custom properties without token drift:

| Canonical CSS Token (`tokens.md`) | Dark Canvas Hex | Light Canvas Hex | Contrast / Role |
|---|---|---|---|
| `--bg` | `#111318` | `#FBF9F5` | Canvas backdrop |
| `--surface` | `#1A1D24` | `#FFFFFF` | Card, modal, table surface (visible step from `--bg`) |
| `--sunken` | `#0B0D11` | `#F3EFE8` | Code wells, chart wells, inset tracks |
| `--line` | `#2E3440` | `#DDD6CC` | 1px hairline stroke |
| `--text` | `#F3F4F6` | `#1C1917` | Primary headings & figures (`>= 7:1` reading target) |
| `--text-2` | `#A8B0BE` | `#57534E` | Secondary body copy (`>= 4.5:1` AA) |
| `--accent` | `#10B981` | `#047857` | Single calibrated brand accent / focus border |
| `--accent-ink` | `#081C15` | `#FBF9F5` | Foreground ink on filled `--accent` CTAs (`>= 4.5:1`) |

- Keep brand chrome accent ratio around 60% neutral surface, 30% structural text/borders, 10% accent.
- Avoid saturated default typefaces (`Inter`, `Geist`, `Space Grotesk`, `Plus Jakarta Sans`, `JetBrains Mono`); pick from the `tokens.md` Origin shelf (`Public Sans`, `IBM Plex Sans`, `Commit Mono`, `Newsreader`).

---

## 3. Auto-Layout Sizing & Concentric Geometry

- `sizingH: "hug"`: Container shrinks to wrap child bounds (buttons, inline status tags).
- `sizingH: "fill"`: Container stretches cleanly across parent axis (asymmetrical Bento columns, rows).
- `sizingH: "fixed"`: Explicit pixel width reserved for navigation rails or pinned inspectors.
- **Concentric Corner Math**: Every nested radius strictly obeys `radius_inner = max(0, radius_outer - padding)`:
  - Outer shell `cornerRadius: 20`, `padding: 12` $\to$ Inner card `cornerRadius: 8`, `padding: 8` $\to$ Nested control `cornerRadius: 4` (or `max(0, 8 - 8)` / `padding: 4` $\to$ `cornerRadius: 4`).
  - Never pick an inner radius greater than `radius_outer - padding`.

---

## 4. Mandatory 6-State Canvas Matrix & Cross-Skill Handoff

Before marking a FigCraft UI flow ready for implementation, instantiate explicit variant frames for all **6 surface states** (`Idle`, `Loading Skeleton` with 1:1 geometry lock, `Populated` with `tabular-nums`, `Empty + Primary CTA`, `Pending / Mutating`, `Error + Inline Recovery`), keeping pill tags `<= 2` per screen and zero emoji glyphs (`CMP-003`).

Attach this handoff footer when passing approved FigCraft frames to `maxilun-motion` and `maxilun-frontend`:

- **Layout breakpoints**: `320px`, `360px`, `768px`, `1440px` frames verified with `0` clipped text nodes.
- **Motion targets**: Identify which node groups correspond to shared-element `view-transition-name` keys or `LazyMotion` `m.*` mounts vs static chrome.
- **Token export**: Export exact `--bg`, `--surface`, `--sunken`, `--line`, `--text`, `--accent`, `--r`, `--r-lg` values aligned with `tokens.md`.
