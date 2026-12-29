# Bento Dashboard Recipes

Operational blueprint for `maxilun-craft`, `maxilun-frontend`, and `maxilun-ui-designer`. Replaces generic AI dashboard slop (the symmetrical 4/5-card KPI strip `LAY-017`, the white-box admin monoculture `LAY-014`, and decorative pill badge proliferation `CMP-022`). Bento is one topology among several (ledger, master-detail, one dominant region); the Brief chooses, and `references/craft-layers.md` 4.1 wins over this file. Section 3 is the light operator ledger for back-office use.

---

Metric formulas, grain, and period rules come from `../../maxilun-data/references/kpi-metric-contracts.md`. Settle them before drawing a KPI.

## 1. Anatomy of an Anti-Symmetric Bento Grid

```
+-------------------------------------------------------------------------+
| MASTHEAD (organisation, period being viewed, primary action)            |
+------------------------------------+------------------------------------+
| LEAD REGION (8 cols)               | WAITING LIST (4 cols)              |
| - Records or trend to act on now   | - What is late or missing          |
| - Filter by period or owner        | - Who it waits on, and until when  |
| - Action next to each record       |                                    |
+------------------------------------+------------------------------------+
| RECENT CHANGES (8 cols)            | FIGURES FOR THE DECISION (4 cols)  |
| - Borderless row list              | - Stacked primary numbers          |
| - Tabular timestamps               | - Contextual delta (vs reference)  |
| - Monospace IDs, no card-in-card   | - Zero decorative pill capsules    |
+------------------------------------+------------------------------------+
```

### The 5 Structural Invariants
1. **Asymmetric 8:4 or 7:5 Ratio** (when bento is the chosen topology): Never slice the top row into 4 or 5 identical cards (`grid-cols-4` or `grid-cols-5`). The primary metric/trend receives a dominant 8-column Spotlight anchor with real visual data (AreaChart/BarChart).
2. **Zero Decorative Pill Proliferation (`CMP-022`)**: Ban scattering 10+ `rounded-full` pills across the viewport (`[LIVE]`, `[HOST]`, `[AI]`, `[VALID]`). Status is conveyed by plain monochrome typography or a single `w-1.5 h-1.5` green/amber dot with text label.
3. **Deep Surface Hierarchy (Anti-White Box `LAY-014`)**: Do not dump white `#ffffff` boxes on `#f8fafc`. Use a calibrated 3-step surface ramp (`bg-surface-base`, `bg-surface-elevated`, `bg-surface-subtle`) with `1px` neutral hairline borders (`oklch(0 0 0 / 0.08)` or `oklch(1 0 0 / 0.08)`).
4. **Tabular Numerals**: Every metric, percentage, score and timestamp carries `font-variant-numeric: tabular-nums` to prevent layout shake. A monospace face is a choice for developer tools; in other registers keep the UI family and use tabular figures only, mono for IDs at most.
5. **No Card Inside a Card**: Use spatial rhythm ($2\times$ spacing) and subtle border dividers instead of nesting card containers.

---

## 2. What Goes in Each Cell

A grid is only as good as its content. Before drawing a cell, write the decision it supports; a cell with no decision is removed, and the grid shrinks.

| Cell | Belongs there | Does not belong there |
|---|---|---|
| Lead region | The records or trend this person acts on today, with the action beside them | A decorative area chart with made-up points |
| Side cell | What is late, missing, or waiting, with names and due dates | "Tindakan cepat" that repeats the menu |
| Figure | A number with its unit, period, and comparison, read from a query | `+12%` with no baseline, "Stabil", "Normal" |
| Status | A state someone can change, or a failure and how to fix it | Node sync, P95 latency, hash, browser lock, polling interval |

Server health belongs on an operations screen read by the people who run the servers. A teacher, cashier, or nurse needs none of it.

Interaction code (segmented control, row disclosure, press feedback) is in `../maxilun-motion/references/ui-motion-recipes.md`. Section 3 is the one complete example in this file; adapt its structure to your schema, not its subject.

---

## 3. Light Operator Ledger (school and office back-office)

For registrars, bendahara, TU staff and wali kelas who sit in front of the screen for hours on an ordinary PC or phone. No glow, no mono-everywhere, no dark theme by default: a dense table is the lead region and one summary band states what needs attention. Fonts come from the Brief's Delivery line; offline means the system stack shown here. All values come from the `:root` token block (`references/tokens.md`); the hex fallbacks exist only so the fragment renders standalone. Data below is sample (`contoh`), replace it with the real schema.

```html
<!-- Light operator ledger: summary band + dense table, no glow, no cards -->
<div style="background:var(--bg,#faf9f6);color:var(--text,#24211d);font-family:var(--font-ui,system-ui,'Segoe UI',Roboto,sans-serif);padding:var(--s-6,24px)">
  <header style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid var(--line,#ddd8d0);padding-bottom:var(--s-3,12px)">
    <h1 style="font-size:var(--t-xl,24px);margin:0">Pembayaran SPP, kelas X-B</h1>
    <span style="font-size:var(--t-sm,13px);color:var(--text-2,#5a554d)">Data contoh</span>
  </header>

  <!-- One summary band: three facts in a row of text, not three cards -->
  <p style="margin:var(--s-4,16px) 0;font-size:var(--t-md,16px);display:flex;gap:var(--s-8,32px);flex-wrap:wrap">
    <span><strong style="font-size:var(--text-display,32px);font-variant-numeric:tabular-nums">7</strong> siswa belum lunas</span>
    <span style="color:var(--text-2,#5a554d)">Rp 3.150.000 tertunggak</span>
    <span style="color:var(--text-2,#5a554d)">Jatuh tempo terdekat 10 Des 2026</span>
  </p>

  <table style="width:100%;border-collapse:collapse;font-size:var(--t-sm,14px)">
    <caption style="text-align:left;color:var(--text-2,#5a554d);padding-bottom:var(--s-2,8px)">7 dari 36 siswa</caption>
    <thead>
      <tr style="background:var(--sunken,#f1efea);text-align:left">
        <th scope="col" style="padding:var(--s-2,8px)">Nama</th>
        <th scope="col" style="padding:var(--s-2,8px)">NISN</th>
        <th scope="col" style="padding:var(--s-2,8px);text-align:right">Tunggakan</th>
        <th scope="col" style="padding:var(--s-2,8px)">Status</th>
        <th scope="col" style="padding:var(--s-2,8px)"><span class="sr-only">Tindakan</span></th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-top:1px solid var(--line,#ddd8d0)">
        <td style="padding:var(--s-2,8px)">Ayu Lestari</td>
        <td style="padding:var(--s-2,8px);font-variant-numeric:tabular-nums">0081234567</td>
        <td style="padding:var(--s-2,8px);text-align:right;font-variant-numeric:tabular-nums">450.000</td>
        <td style="padding:var(--s-2,8px)">Terlambat 2 bulan</td>
        <td style="padding:var(--s-2,8px)"><a href="/pembayaran/catat?nisn=0081234567">Catat pembayaran</a></td>
      </tr>
      <tr style="border-top:1px solid var(--line,#ddd8d0)">
        <td style="padding:var(--s-2,8px)">Bima Pratama</td>
        <td style="padding:var(--s-2,8px);font-variant-numeric:tabular-nums">0081234890</td>
        <td style="padding:var(--s-2,8px);text-align:right;font-variant-numeric:tabular-nums">450.000</td>
        <td style="padding:var(--s-2,8px)">Terlambat 1 bulan</td>
        <td style="padding:var(--s-2,8px)"><a href="/pembayaran/catat?nisn=0081234890">Catat pembayaran</a></td>
      </tr>
    </tbody>
  </table>
</div>
```

Rules for this variant: no period control (one period shown; add one only when the data spans two or more); one row separator style; the summary band is text with one Spotlight number, not tiles; the table gets its own loading skeleton, filtered-empty and error states; on a 360px phone each row stacks into a block of name, amount and action (`references/patterns.md`, Data table).

---

## 4. Dashboard Verification Gates (Evidence-Gated)

Every check below requires tool or browser probe output (`[CONFIRMED]` or `[UNVERIFIED]`), not manual assertion:

| Gate | Requirement | Verification |
|---|---|---|
| Asymmetric Anchor (bento only) | When the Brief chose a bento topology: primary KPI/chart card anchored in `8:4` or `7:5` rather than a symmetrical `grid-cols-4`/`5` strip (`LAY-017`). Other topologies (ledger, master-detail) are checked against their own anchor | DOM grid template inspection + `render.py` desktop screenshot |
| Visual Anchor & Ledger | Real SVG AreaChart/BarChart or Operational Table occupies the Spotlight region | SVG geometry + non-empty child elements check |
| Tabular Numerals | All metrics, timestamps, and percentages apply `font-variant-numeric: tabular-nums` | Computed style / class audit |
| Pill Restraint | Max 2 `rounded-full` functional status indicators per viewport (`CMP-022`) | `slopscan` / DOM pill count |
| Masthead Purity | Zero fake breadcrumbs (`HDR-001`) and zero bulleted pill taglines (`CMP-015`) | DOM inspection + `ui-purity-linter` |
| 6-State Completeness | Every dynamic region (not every page) implements idle, loading skeleton, populated, empty + CTA, pending/mutating and error + recovery; a static region needs only the states its interactive parts have | State fixture render check per region |

