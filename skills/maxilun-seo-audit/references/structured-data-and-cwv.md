# Structured Data JSON-LD, Core Web Vitals & Agent Discovery (`/llms.txt`)

Technical standards for valid Schema.org `@graph` structured data, international canonical/hreflang graphs, INP/LCP optimization diagnostics, and machine-readable `/llms.txt` discovery.

---

## 1. JSON-LD `@graph` Structured Data Contracts

Validate rendered `<script type="application/ld+json">` blocks strictly against visible page content (never mark up hidden fields or fabricated aggregate ratings):

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebSite",
      "@id": "https://example.org/#website",
      "url": "https://example.org/",
      "name": "Example Platform"
    },
    {
      "@type": "WebPage",
      "@id": "https://example.org/docs/api#webpage",
      "url": "https://example.org/docs/api",
      "name": "API Reference",
      "isPartOf": { "@id": "https://example.org/#website" }
    }
  ]
}
```

- **Cross-Entity Linking**: Connect entities via stable `@id` IRIs rather than duplicating nested organization/author blobs per route.
- **Schema Integrity Rules**:
  - `FAQPage` / `Article` / `Product` JSON-LD text MUST appear visibly in SSR HTML.
  - Omit invented `aggregateRating` or `reviewCount` blocks (`CMP` / structured data truthfulness invariant).
  - Verify ISO-8601 dates (`datePublished`, `dateModified`) reflect real content commits or CMS timestamps.

---

## 2. Canonical, Pagination & International (`hreflang`) Matrix

- **Self-Referential Canonicals**: Every indexable URL emits one absolute HTTPS `<link rel="canonical" href="...">` matching its normalized clean path (strip UTM/tracking query params, lock consistent trailing-slash behavior, HTTP `301`/`308` on alternate hostnames).
- **Faceted Filters & Pagination**: Avoid pointing page `2..N` canonicals to page `1` if items on page `2` need indexing; use self-referencing canonicals with `noindex,follow` on arbitrary multi-filter permutations (`?sort=...&filter=...`) to preserve crawl budget.
- **Bidirectional `hreflang`**: Every language variant (`en`, `id`, plus `x-default`) must cross-reference all alternates symmetrically AND point its `canonical` to itself (never canonicalize `id` onto `en`).

---

## 3. Core Web Vitals & Crawl Parity Diagnostics

| Metric | Technical Cause in Codebase | Deterministic Fix |
|---|---|---|
| **LCP > 2.5s** | Hero media missing priority hint or loaded via client JS fetch | SSR primary headline/image HTML directly; attach `priority` / `fetchpriority="high"` to the single LCP image only |
| **CLS > 0.1** | Late web fonts (`FOUT`), unsized media, or client-injected banners | Reserve explicit `width`/`height` or CSS `aspect-ratio`, preload critical font via `next/font` + `size-adjust` |
| **INP > 200ms** | Main-thread hydration blocks, React `setState` on pointer move, or unsplit WebGL | Keep static routes server-rendered, lazy-load 3D/charts (`next/dynamic({ ssr: false })`), wrap filter transitions in `startTransition` |
| **SSR Parity** | Critical headings, internal `<a href>` links, or JSON-LD rendered only on client mount | Inspect `curl` / SSR HTML response to ensure links and copy exist prior to JS hydration |

---

## 4. `/llms.txt` AI Agent Discovery Audit

- Serve `/llms.txt` at site root (`text/plain; charset=utf-8`), H1 brand summary, blockquote scope note, and categorized Markdown links to clean canonical HTML/Markdown endpoints (`maxilun-docsmith/references/llms-txt-spec.md`).
- Confirm `robots.txt` allows indexation of public documentation/markdown routes referenced in `/llms.txt` while blocking session/token/admin URLs.

