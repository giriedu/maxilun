# Greenfield Starters

> **Status**: Reference Document
> **Used by**: `maxilun-scaffold`, `maxilun-engineer`, `maxilun-frontend`, `maxilun-craft`
> **Source of truth**: `scripts/greenfield.py`. This file explains the choices; it does not repeat the code.

```bash
<python> "<skill-dir>/scripts/greenfield.py" <target> --stack nextjs|vite-php|gas \
  --domain edtech|saas|ledger --lang id|en --name <package-name> --title "<product name>"
```

## 1. What a Starter Is

One screen that does one job: list records, filter by status, change a status, with loading, empty, saving, and error states where the stack has them. It opens on the work, with no hero, because an internal tool does not need to persuade the person using it.

It has no visual direction on purpose: neutral greys, system font, no accent hue. The token block carries `MAXILUN-STARTER-TOKENS`, and `slopscan.py` reports `starter-tokens` until `maxilun-craft` replaces it from the Brief. Do not ship it as a finished design, and do not dress it up with a palette nobody chose.

The page tells the truth about itself: sample rows are labelled as sample, and no uptime, latency, sync, or "verified" figure appears because nothing measures one.

## 2. Stacks

| | `nextjs` | `vite-php` | `gas` |
|---|---|---|---|
| Screen | `app/page.tsx` (server) with `components/RecordTable.tsx` (client) | `frontend/src/App.tsx` with the same table | `index.html`, no build step |
| Words | `lib/copy.ts` | `frontend/src/lib/copy.ts` | `COPY` in `index.html` |
| Data | `lib/data.ts`, in memory | `GET /api/items`, `PATCH /api/items/{id}`, SQLite in WAL mode | Sheet `Data`, `apiGetItems`, `apiSetDone` |
| Changes survive a reload | No, and the page says so | Yes | Yes once deployed; no when opened as a file |
| Run | `npm install && npm run dev` | `php -S localhost:8000 -t api api/index.php`, then `npm run dev` in `frontend` | Open `index.html`; to deploy, run `setupSheet()` once |

Tailwind is configured in both React stacks and reads the same tokens as the stylesheet.

## 3. Before It Goes Further

- **No login exists in any stack.** Add authentication and per-user authorization (`maxilun-sentinel`) before real data goes in. The Apps Script manifest is limited to `MYSELF` for this reason; widen it only with an access check in each `api*` function.
- **`vite-php` sends no CORS headers.** The Vite proxy keeps development on one origin. If the front end is hosted elsewhere, allow that one origin, never `*`.
- **Keep Next.js and React current.** Next.js 15.0.0 to 15.5.6 is open to remote code execution (CVE-2025-66478). Run `npm audit` after installing.
- **Sheet values are inserted as text**, never with `innerHTML`. Keep it that way when adding columns.

## 4. Replacing the Sample

1. Change the columns and rows to the real schema. Use `maxilun-data` when a database is involved.
2. Rewrite `copy.ts` or `COPY` in the words the users say, then run `../maxilun-content/scripts/prose_scan.py` on it.
3. If a demo needs sample people, choose names that fit the region and age of the real users, differ from project to project, and keep the `Data contoh` line on screen.
4. Delete the seed block in `api/config/db.php`, or `setupSheet()`, before release.
