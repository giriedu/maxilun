# Visual-Verified PDF Production & Extraction Pipeline

Engineering workflow for generating, auditing, and extracting structured PDF documents where visual layout fidelity, typography, and print margins matter.

---

## 1. Tooling Stack (Proportional Selection)

- **Programmatic Generation**: Use Python `reportlab` (or headless Chromium HTML-to-PDF via `render.py` when CSS Grid/Flexbox tokens already exist in the project).
- **Text & Table Extraction**: Use `pdfplumber` (or `pypdf` for lightweight metadata/page-count checks). Never assume clean text extraction proves clean visual formatting.
- **Mandatory Visual Rendering**: Convert every generated or edited PDF into page-by-page PNG images using Poppler (`pdftoppm -png -r 150 input.pdf tmp_pdf/page`) and visually inspect every rendered page before reporting done. If `pdftoppm` / Poppler is not installed on the host, report the exact missing dependency and mark visual layout verification `[UNVERIFIED]`.

---

## 2. Layout, Typography & Print Hygiene

1. **Page Geometry & Margins**: Declare explicit page dimensions (A4 `210 × 297 mm` or Letter `8.5 × 11 in`) with balanced outer margins (`>= 18–22 mm`) and running header/footer zones (`Page X of Y`, document title/version) that never collide with body tables.
2. **Typography & Punctuation Discipline**:
   - Embed readable font families cleanly; avoid orphan headings (`keepWithNext=True` / `break-after: avoid`) and prevent table rows from splitting mid-line across page breaks.
   - Use standard ASCII hyphens (`-`) in technical identifiers, CLI flags, and prose where non-breaking Unicode dashes (`U+2011`) frequently render as missing glyph boxes in strict PDF fonts.
   - Align numerical columns right with tabular figures; wrap long URLs or IDs so they never clip outside table cells.
3. **Data Honesty**: Never leave draft placeholders, unformatted markdown syntax (`**bold**`), or raw tool tokens in rendered output.

---

## 3. Clean Workspace & Final Inspection Gate

- Keep intermediate render artifacts in an isolated temporary directory (e.g., `tmp/pdf-preview/`) and remove temporary PNGs once the final PDF is verified, writing only the final stable deliverable to the requested output path.
- Before handover, confirm on the latest rendered page PNGs: zero clipped text, zero overlapping tables/charts, zero missing glyph squares, consistent page numbering, and readable contrast across every page.
