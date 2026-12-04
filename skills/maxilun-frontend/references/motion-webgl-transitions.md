# Motion, WebGL & View Transition Architecture (Next.js 15 + React 19)

Server-first choreography architecture for high-craft React 19 and Next.js 15 applications: keeping initial JS under budget, isolating animated islands, bounding 3D canvas lifecycles, and coordinating native View Transitions without layout shift (`CLS = 0`).

---

## 1. Donut `<MotionProvider>` (`LazyMotion` + Strict `m` Boundaries)

Never import the monolithic `motion` object from `"motion/react"` or legacy `"framer-motion"` across Server Component subtrees. Wrap interactive app roots or shells with a tiny client `"use client"` Donut provider using `LazyMotion` and enforce `m.*` inside animated islands.

```tsx
// src/components/motion/MotionProvider.tsx
'use client';

import type { ReactNode } from 'react';
import { LazyMotion, MotionConfig, domAnimation } from 'motion/react';

export function MotionProvider({ children }: { children: ReactNode }) {
  return (
    <LazyMotion features={domAnimation} strict>
      <MotionConfig reducedMotion="user">{children}</MotionConfig>
    </LazyMotion>
  );
}
```

```tsx
// src/app/layout.tsx (React Server Component — remains server-rendered!)
import type { ReactNode } from 'react';
import { MotionProvider } from '@/components/motion/MotionProvider';

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <MotionProvider>{children}</MotionProvider>
      </body>
    </html>
  );
}
```

### Tier Selection Rule
1. **Default UI choreography (`domAnimation`, ~18 KB gzipped)**: Opacity/transform entrances, `AnimatePresence` exits, modal panels, tabs. Use `m.div` + `<MotionProvider>` (`features={domAnimation}`).
2. **Layout FLIP & gestures (`domMax`, lazy chunk)**: Only load `domMax` via dynamic feature import (`features={() => import('motion/react').then((mod) => mod.domMax)}`) on the specific route/island using `layoutId` shared transitions or drag gestures.
3. **Never lift `"use client"` onto `page.tsx`**: Keep data fetching and static copy in Server Components; isolate motion wrappers to leaf Client Islands receiving plain serializable props.

---

## 2. Dynamic WebGL / Three.js Islands & Error Recovery

3D scenes (`three`, `@react-three/fiber`) must never block First Contentful Paint (`FCP`) or crash SSR.

```tsx
// src/components/scene/HeroSceneIsland.tsx
'use client';

import dynamic from 'next/dynamic';
import { Component, type ReactNode } from 'react';

interface ErrorState {
  hasError: boolean;
}

class CanvasErrorBoundary extends Component<{ fallback: ReactNode; children: ReactNode }, ErrorState> {
  state: ErrorState = { hasError: false };
  static getDerivedStateFromError(): ErrorState {
    return { hasError: true };
  }
  render() {
    return this.state.hasError ? this.props.fallback : this.props.children;
  }
}

const StaticPosterFallback = () => (
  <div
    role="img"
    aria-label="Product topology preview"
    className="h-full w-full rounded-[var(--r-lg)] border border-[var(--line)] bg-[var(--sunken)]"
  />
);

const LazyCanvasStage = dynamic(() => import('./R3FCanvasStage'), {
  ssr: false,
  loading: () => <StaticPosterFallback />,
});

export function HeroSceneIsland() {
  return (
    <div className="relative aspect-[16/9] w-full overflow-hidden rounded-[var(--r-lg)]">
      <CanvasErrorBoundary fallback={<StaticPosterFallback />}>
        <LazyCanvasStage />
      </CanvasErrorBoundary>
    </div>
  );
}
```

### Mandatory `webglcontextlost` & Disposal Contract
Inside `R3FCanvasStage.tsx`:
- Attach `canvas.addEventListener('webglcontextlost', ...)` with `event.preventDefault()` to switch into `<StaticPosterFallback />` cleanly when the OS reclaims GPU memory.
- Check `window.matchMedia('(prefers-reduced-motion: reduce)').matches` before booting `Canvas` or suspend the frameloop (`frameloop="demand"`) with a static poster when reduced motion is active.
- Dispose every custom `BufferGeometry`, `Material`, `Texture`, and `EffectComposer` pass in `useEffect` cleanup on unmount; never leak WebGL contexts across soft App Router navigations.
- Reserve exact box dimensions (`aspect-[16/9]` or explicit container height) around the dynamic import so switching from fallback to canvas causes `0` layout shift.

---

## 3. React 19 `<ViewTransition>` + `startTransition` & Uniqueness Rules

Coordinate native shared-element and route transitions with React concurrent state transitions so animations synchronize cleanly with async Server Component streaming.

```tsx
'use client';

import { ViewTransition, startTransition, useState } from 'react';

export function FilterableCatalog({ items }: { items: Array<{ id: string; title: string }> }) {
  const [selectedId, setSelectedId] = useState<string | null>(null);

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
      {items.map((item) => (
        <ViewTransition key={item.id} name={`catalog-card-${item.id}`}>
          <button
            type="button"
            onClick={() => startTransition(() => setSelectedId(item.id))}
            className="text-left rounded-[var(--r)] border border-[var(--line)] bg-[var(--surface)] p-4"
          >
            <span className="text-sm font-medium text-[var(--text)]">{item.title}</span>
          </button>
        </ViewTransition>
      ))}
    </div>
  );
}
```

### View Transition Invariants
1. **Uniqueness Constraint**: Never render two simultaneously mounted elements with the same `view-transition-name`. Suffix dynamic items by record ID (`card-${item.id}`) or transition only between mutually exclusive states (`detail` vs `list`). Duplicate names throw an immediate browser `InvalidStateError` and abort the transition.
2. **Scoped `startTransition`**: Wrap navigation or state toggles that trigger `<ViewTransition>` updates inside `startTransition(...)` so React captures old and new snapshots atomically.
3. **Reduced-Motion Guard**: In global CSS, freeze View Transition crossfades and slides to instant swaps under `@media (prefers-reduced-motion: reduce)` (`::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation-duration: 0.01ms !important; }`).
4. **Suspense Streaming Safety**: Wrap slow server-fetched panels inside `<Suspense fallback={<SkeletonBox />}>` whose fallback height and aspect ratio match the resolved payload so late streams never trigger unintended View Transition jumps.

