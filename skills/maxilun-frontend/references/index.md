# Maxilun Frontend References Index

Reference catalog for Next.js 15 App Router and React 19 architecture:

- **`references/rsc-flight-patterns.md`**: React Server Components (RSC) vs Client Component boundaries, Next.js 15 async Request APIs (`cookies()`, `headers()`, `params`), Flight payload serialization, and layout containment.
- **`references/caching-revalidation-recipes.md`**: Deterministic cache profiles (`'force-cache'`, `'no-store'`), tag-based revalidation (`revalidateTag`), Time-Based ISR (`next: { revalidate }`), and Cache-Control headers.
- **`references/server-actions-state-hierarchy.md`**: Server Actions security (public POST endpoint paradigm, Zod boundary validation), React 19 optimistic updates (`useOptimistic`), and the 4-layer state hierarchy (URL $\to$ RSC $\to$ Client Island $\to$ Optimistic).
- **`references/lightweight-reactive-islands.md`**: When a no-build, platform-primitive reactive runtime beats a React/Next island (embeds, widgets, runtime-generated UI), fine-grained reactivity mechanics, escape-by-construction template rendering and its uncovered XSS sinks, owner-scoped cleanup, and sandboxing untrusted generated UI.
- **`references/motion-webgl-transitions.md`**: Donut `<MotionProvider>` (`LazyMotion` + `strict` `m.*`), SSR-safe `next/dynamic({ ssr: false })` WebGL islands with ErrorBoundary and `webglcontextlost` fallback, React 19 `<ViewTransition>` + `startTransition` uniqueness rules, and 0-CLS Suspense skeletons.
- **`references/chrome-extension-mv3.md`**: Manifest V3 extension architecture: execution contexts, manifest and permission minimization, service worker lifecycle pitfalls, messaging, content scripts, storage, side panel, CRXJS/Vite HMR, testing, security (CSP, remote code ban), and store review checklist.
