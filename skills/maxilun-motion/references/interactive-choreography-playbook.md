# Interactive Choreography & Advanced Motion Playbook

Production guide for scroll orchestration, spring physics, gesture-driven animation, and page transitions in modern browsers.

---

## 1. GSAP ScrollTrigger: Production-Scale Architecture

Use GSAP ScrollTrigger for scroll-driven animation that needs precise pinning, scrubbing, and multi-element orchestration.

### A. Lifecycle-Safe Pattern in React (`gsap.context`)
Wrap every initialization in `gsap.context()` to prevent memory leaks:

```tsx
import { useLayoutEffect, useRef } from 'react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function FeatureShowcase() {
  const containerRef = useRef<HTMLDivElement>(null);

  useLayoutEffect(() => {
    // gsap.context scopes selectors and guarantees complete cleanup
    const ctx = gsap.context((self) => {
      const cards = self.selector?.('.feature-card');

      const tl = gsap.timeline({
        scrollTrigger: {
          trigger: containerRef.current,
          start: 'top top',
          end: '+=200%',
          pin: true,
          scrub: 1,
          anticipatePin: 1
        }
      });

      tl.from(cards, {
        y: 80,
        opacity: 0,
        stagger: 0.2,
        ease: 'power2.out'
      });
    }, containerRef);

    return () => ctx.revert(); // Remove every ScrollTrigger when the component unmounts
  }, []);

  return (
    <div ref={containerRef} className="min-h-screen bg-stone-950 p-12">
      <div className="feature-card">Feature 1</div>
      <div className="feature-card">Feature 2</div>
    </div>
  );
}
```

### B. Responsive Isolation Across Screens (`ScrollTrigger.matchMedia`)
Do not force desktop horizontal pinning onto small phone screens:

```javascript
ScrollTrigger.matchMedia({
  // Desktop: enable horizontal scrub and pinning
  '(min-width: 1024px)': function() {
    gsap.to('.horizontal-track', {
      xPercent: -100 * (panels.length - 1),
      ease: 'none',
      scrollTrigger: {
        trigger: '.horizontal-container',
        pin: true,
        scrub: 1,
        end: () => '+=' + document.querySelector('.horizontal-track').offsetWidth
      }
    });
  },

  // Mobile: native vertical flow without pinning
  '(max-width: 1023px)': function() {
    gsap.from('.horizontal-track > div', {
      opacity: 0,
      y: 40,
      stagger: 0.15,
      scrollTrigger: {
        trigger: '.horizontal-container',
        start: 'top 80%'
      }
    });
  }
});
```

---

## 2. Motion (`motion/react` `LazyMotion`): Interface Transitions & Semantic Layout

Use `LazyMotion` (`domMax` locally scoped for shared `layoutId` or `drag`) + `m.*` rather than importing monolithic `framer-motion` bundles.

### A. Shared Element Transition via `layoutId`
Move an element from a list to its detail view inside one `<LazyMotion features={domMax} strict>` boundary:
```tsx
'use client';
import { LazyMotion, domMax, m } from 'motion/react';

export function CardItem({ item, onSelect }: CardItemProps) {
  return (
    <LazyMotion features={domMax} strict>
      <m.div
        layoutId={`card-container-${item.id}`}
        onClick={onSelect}
        className="p-6 bg-[var(--surface)] border border-[var(--line)] rounded-[var(--r-lg)] cursor-pointer"
        whileHover={{ y: -4 }}
        transition={{ type: 'spring', stiffness: 350, damping: 25 }}
      >
        <m.div layoutId={`card-badge-${item.id}`} className="text-xs font-mono text-[var(--accent)]">
          {item.category}
        </m.div>
        <m.h3 layoutId={`card-title-${item.id}`} className="text-xl font-semibold text-[var(--text)]">
          {item.title}
        </m.h3>
      </m.div>
    </LazyMotion>
  );
}
```

### B. Drag Gesture & Critically Damped Spring (Zero Overshoot on High-Frequency)
```tsx
<m.div
  drag="x"
  dragConstraints={{ left: -100, right: 100 }}
  dragElastic={0.2}
  whileTap={{ scale: 0.98 }}
  transition={{
    type: 'spring',
    stiffness: 400, // Instant response
    damping: 35,    // Critical damping suppresses excess oscillation
    mass: 1
  }}
  className="w-full bg-[var(--surface)] border border-[var(--line)] p-4 rounded-[var(--r)] select-none"
>
  Drag for quick actions
</m.div>
```

---

## 3. Rive & Lottie Runtimes: State-Machine Vector Graphics

Use state-machine vector animation when a graphic must react directly to pointer input without the cost of a full canvas:

- **Rive Runtime**:
  - Use `useRive` with state machine inputs:
  - `Boolean` for toggle states (for example: Night / Day mode).
  - `Number` for continuous scroll/cursor tracking (0.0 .. 100.0).
  - `Trigger` for one-shot actions (success/failure button click).
- **Lottie Optimization**:
  - Trim hidden paths in Adobe After Effects before exporting JSON.
  - Prefer the compressed `.lottie` / dotLottie format (saves 70% of the raw JSON size).
  - Stop loop playback when the element leaves the viewport via `IntersectionObserver`.

---

## 4. Smooth Page Transitions (MPA Cross-Document & SPA View Transitions API)

Never replace whole DOM subtrees via raw `DOMParser().parseFromString()` + `.replaceWith()` (which strips attached event listeners and risks executing unvalidated markup). Use native cross-document View Transitions for MPAs or trigger `document.startViewTransition` / React 19 `<ViewTransition>` inside a typed client router:

### Native SPA & Cross-Document Approach:
```typescript
// Trigger atomic SPA state commit inside document.startViewTransition
export function commitWithTransition(commitStateUpdate: () => Promise<void> | void) {
  if (
    !document.startViewTransition ||
    window.matchMedia('(prefers-reduced-motion: reduce)').matches
  ) {
    commitStateUpdate();
    return;
  }
  document.startViewTransition(() => commitStateUpdate());
}
```

```css
/* Native same-origin MPA transition without JavaScript scraping */
@view-transition {
  navigation: auto;
}

::view-transition-old(root),
::view-transition-new(root) {
  animation-duration: 240ms;
  animation-timing-function: cubic-bezier(0.16, 1, 0.3, 1);
}

@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*),
  ::view-transition-old(*),
  ::view-transition-new(*) {
    animation: none !important;
  }
}
```
