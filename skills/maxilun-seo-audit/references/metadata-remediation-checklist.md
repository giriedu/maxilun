# HTML `<head>` Metadata Remediation Checklist

Prioritized audit standards for page titles, meta descriptions, canonical links, Open Graph and Twitter share cards, favicons, robots directives, and JSON-LD structured data. Validate built HTML or SSR responses directly with `scripts/metadata_audit.py`.

---

## 1. Prioritized Audit Categories

### Priority 1 — Correctness, Uniqueness & Indexing Safety (Critical)
1. **Zero duplicate singleton tags**: A document `<head>` must contain at most one `<title>`, one `<meta name="description">`, one `<link rel="canonical">`, and one `<meta name="viewport">`. Duplicates from nested layouts cause unpredictable crawler selection.
2. **Absolute canonical URLs**: `<link rel="canonical">` must point to a full `https://` URL matching the route's exact host and trailing-slash convention — never a relative path (`/pricing`).
3. **Robots conflict check**: Never combine contradictory directives (`index` + `noindex`, or `follow` + `nofollow`) across duplicate robots tags. Confirm staging `noindex` flags are stripped in production builds.
4. **Valid JSON-LD syntax**: Every `<script type="application/ld+json">` must parse cleanly as strict JSON and declare `@context` (`https://schema.org`) plus `@type` (or `@graph` containing typed nodes).

### Priority 2 — Search Snippet & Social Share Integrity (High)
1. **Title discipline**: Non-empty, route-specific, roughly `15–65` characters (`<= 60` ideal so SERPs do not truncate primary intent).
2. **Meta description discipline**: Unique per indexable route, roughly `50–165` characters, summarizing concrete page value without keyword stuffing.
3. **Open Graph & Twitter parity**: Ship `og:title`, `og:description`, `og:type`, `og:url`, and an absolute `og:image` (`1200×630` recommended), paired with `twitter:card` (`summary_large_image` or `summary`).

### Priority 3 — Icons & Viewport Completeness (Medium)
1. **Responsive viewport**: Include `<meta name="viewport" content="width=device-width, initial-scale=1">` without disabling pinch-to-zoom (`user-scalable=no` / `maximum-scale=1` harms accessibility).
2. **Favicon & manifest**: Declare at least one valid `<link rel="icon" ...>` (SVG or PNG) and optional `apple-touch-icon` / `manifest` for installed web apps.

---

## 2. Mechanical Verification Command

```bash
<python> "<skill-dir>/scripts/metadata_audit.py" path/to/dist/index.html --json
```

When auditing a client-side SPA shell that injects metadata dynamically, audit the SSR output or post-build static HTML rather than an empty template file, and label any unrendered runtime head tags `[UNVERIFIED]`.

