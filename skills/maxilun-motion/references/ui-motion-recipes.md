# UI Motion Recipes & Micro-Interaction Vault

> **Status**: Reference Document (Mandatory Load for UI/UX, Interactive Controls, Dashboards & Redesign)  
> **Specialist**: `maxilun-motion` & `maxilun-craft`  
> **Runtime Stack (3-Tier Bundle Gate)**:  
> 1. **Tier 1 (`0 KB`)**: CSS transitions, `@keyframes`, `linear()` tokens (`scripts/spring_linear.py`), and WAAPI.  
> 2. **Tier 2 (`~18 KB` gzip)**: `motion/react` with `<LazyMotion features={domAnimation} strict>` + `m.*` for enters/exits and panels.  
> 3. **Tier 3 (Lazy chunk)**: Dynamically load `domMax` only on specific routes/islands requiring `layoutId` shared transitions or pointer drag.

This vault provides production-calibrated micro-interaction recipes built to eliminate flat static controls while preserving clarity. Every recipe adheres to the 60 FPS GPU compositor invariant (`transform`, `opacity`), runs with zero layout shift (`CLS = 0`), prioritizes `motion/react` `LazyMotion` or zero-dependency React/WAAPI patterns, and honors `prefers-reduced-motion`. Animate strictly when motion clarifies spatial origin, continuous drag response, or asynchronous state transitions — there is no fixed recipe count quota (`../maxilun/references/orchestration.md`).

---

## 1. Navigation & Filtering: Sliding Pill, Segmented Control & Filter Chips

### A. Sliding Pill Tab Bar & Segmented Control (`SlidingPillNav` / `SegmentedControl`)
Replaces static tab buttons with an elastic sliding indicator (`layoutId` spring via `LazyMotion(domMax)` or CSS-variable `translate3d` indicator in zero-dependency React):

```tsx
"use client";

import * as React from "react";
import { LazyMotion, domMax, m, useReducedMotion } from "motion/react";

export interface NavTab {
  id: string;
  label: string;
  count?: number;
}

export function SlidingPillNav({
  tabs,
  activeId,
  onChange,
}: {
  tabs: NavTab[];
  activeId: string;
  onChange: (id: string) => void;
}) {
  const reduced = useReducedMotion();

  return (
    <LazyMotion features={domMax} strict>
      <nav
        aria-label="View Switcher"
        className="inline-flex items-center gap-1 p-1 rounded-[var(--r)] bg-[var(--sunken)] border border-[var(--line)]"
      >
        {tabs.map((tab) => {
          const isActive = tab.id === activeId;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={() => onChange(tab.id)}
              className={`relative px-3.5 py-1.5 text-xs font-medium rounded-[var(--r)] transition-colors duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[var(--accent)] ${
                isActive ? "text-[var(--text)]" : "text-[var(--text-2)] hover:text-[var(--text)]"
              }`}
            >
              {isActive && (
                <m.span
                  layoutId="active-nav-segment"
                  transition={
                    reduced
                      ? { duration: 0 }
                      : { type: "spring", stiffness: 380, damping: 30 }
                  }
                  className="absolute inset-0 rounded-[var(--r)] bg-[var(--surface)] border border-[var(--line)] shadow-sm"
                />
              )}
              <span className="relative z-10 inline-flex items-center gap-1.5">
                <span>{tab.label}</span>
                {typeof tab.count === "number" && (
                  <span className="font-mono tabular-nums text-xs text-[var(--text-3)]">
                    {tab.count}
                  </span>
                )}
              </span>
            </button>
          );
        })}
      </nav>
    </LazyMotion>
  );
}

/**
 * Zero-Dependency Fallback (works for any tab count via --tab-count custom property)
 */
export function SegmentedControlCSS({
  tabs,
  activeId,
  onChange,
}: {
  tabs: NavTab[];
  activeId: string;
  onChange: (id: string) => void;
}) {
  const activeIndex = Math.max(0, tabs.findIndex((t) => t.id === activeId));
  return (
    <div
      role="tablist"
      style={{ "--tab-count": Math.max(1, tabs.length) } as React.CSSProperties}
      className="relative grid grid-flow-col auto-cols-fr p-1 rounded-[var(--r)] bg-[var(--sunken)] border border-[var(--line)]"
    >
      <span
        aria-hidden="true"
        style={{
          width: "calc((100% - 8px) / var(--tab-count, 3))",
          transform: `translate3d(${activeIndex * 100}%, 0, 0)`,
          transition: "transform 220ms cubic-bezier(0.16, 1, 0.3, 1)",
        }}
        className="pointer-events-none absolute inset-y-1 left-1 rounded-[var(--r)] bg-[var(--surface)] border border-[var(--line)] motion-reduce:transition-none"
      />
      {tabs.map((tab) => (
        <button
          key={tab.id}
          role="tab"
          type="button"
          aria-selected={tab.id === activeId}
          onClick={() => onChange(tab.id)}
          className={`relative z-10 px-3 py-1.5 text-xs font-medium transition-colors duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[var(--accent)] ${
            tab.id === activeId ? "text-[var(--text)]" : "text-[var(--text-2)] hover:text-[var(--text)]"
          }`}
        >
          {tab.label}
        </button>
      ))}
    </div>
  );
}
```

### B. Animated Filter Chips (`AnimatedFilterChips`)
Tactile multi-filter bar with spring compression and instant count updates:

```tsx
"use client";

import * as React from "react";

export function AnimatedFilterChips({
  filters,
  activeFilter,
  onSelect,
}: {
  filters: { id: string; label: string; count: number }[];
  activeFilter: string;
  onSelect: (id: string) => void;
}) {
  return (
    <div className="flex flex-wrap items-center gap-2">
      {filters.map((f) => {
        const active = f.id === activeFilter;
        return (
          <button
            key={f.id}
            type="button"
            onClick={() => onSelect(f.id)}
            style={{
              transition: "transform 140ms cubic-bezier(0.16, 1, 0.3, 1), background-color 150ms ease, border-color 150ms ease",
            }}
            className={`inline-flex items-center gap-2 px-3 py-1.5 rounded-md text-xs font-medium border active:scale-[0.96] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500 ${
              active
                ? "bg-stone-100 text-stone-950 border-stone-100"
                : "bg-stone-900/60 text-stone-300 border-stone-800 hover:border-stone-700"
            }`}
          >
            <span>{f.label}</span>
            <span className="font-mono tabular-nums text-xs opacity-75">{f.count}</span>
          </button>
        );
      })}
    </div>
  );
}
```

---

## 2. Interactive Tactile Buttons (`HoldToConfirmButton`, `MagneticButton`, `SpringScaleTap`)

### A. Hold-to-Confirm Button (Destructive or High-Stakes Actions)
Prevents accidental triggers while delivering physical progress confirmation with automatic unmount cleanup:

```tsx
"use client";

import * as React from "react";

export function HoldToConfirmButton({
  onConfirm,
  label = "Hold to confirm action",
  durationMs = 900,
}: {
  onConfirm: () => void;
  label?: string;
  durationMs?: number;
}) {
  const barRef = React.useRef<HTMLSpanElement>(null);
  const rafRef = React.useRef<number | null>(null);
  const holdingRef = React.useRef(false);
  const [pct, setPct] = React.useState(0);

  const cancelHold = React.useCallback(() => {
    holdingRef.current = false;
    if (rafRef.current !== null) {
      cancelAnimationFrame(rafRef.current);
      rafRef.current = null;
    }
    if (barRef.current) {
      barRef.current.style.transform = "scaleX(0)";
    }
    setPct(0);
  }, []);

  React.useEffect(() => () => cancelHold(), [cancelHold]);

  const startHold = React.useCallback(() => {
    if (holdingRef.current) return;
    holdingRef.current = true;
    const t0 = performance.now();
    const tick = (now: number) => {
      if (!holdingRef.current) return;
      const ratio = Math.min(1, (now - t0) / durationMs);
      if (barRef.current) {
        barRef.current.style.transform = `scaleX(${ratio})`;
      }
      const nextPct = Math.round(ratio * 100);
      setPct((prev) => (nextPct !== prev ? nextPct : prev));
      if (ratio >= 1) {
        cancelHold();
        onConfirm();
        return;
      }
      rafRef.current = requestAnimationFrame(tick);
    };
    rafRef.current = requestAnimationFrame(tick);
  }, [cancelHold, durationMs, onConfirm]);

  return (
    <button
      type="button"
      role="progressbar"
      aria-label={label}
      aria-valuemin={0}
      aria-valuemax={100}
      aria-valuenow={pct}
      onPointerDown={(e) => {
        if (e.button !== 0 && e.pointerType === "mouse") return;
        startHold();
      }}
      onPointerUp={cancelHold}
      onPointerCancel={cancelHold}
      onPointerLeave={cancelHold}
      onKeyDown={(e) => {
        if ((e.key === " " || e.key === "Enter") && !e.repeat) {
          e.preventDefault();
          startHold();
        }
      }}
      onKeyUp={(e) => {
        if (e.key === " " || e.key === "Enter") {
          cancelHold();
        }
      }}
      className="relative overflow-hidden px-4 py-2 rounded-[var(--r)] border border-[var(--warn)]/40 bg-[var(--sunken)] text-[var(--warn)] text-xs font-semibold active:not(:disabled):scale-[0.97] transition-transform duration-150 motion-reduce:transition-none select-none focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[var(--warn)]"
    >
      <span
        ref={barRef}
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 bg-[var(--warn)]/25 origin-left transition-transform duration-150 ease-out motion-reduce:transition-none"
        style={{ transform: "scaleX(0)" }}
      />
      <span className="relative z-10 font-mono tabular-nums">
        {pct > 0 ? `Holding ${pct}%` : label}
      </span>
    </button>
  );
}
```

### B. Magnetic Pointer Pull (`MagneticButton`)
Subtle cursor attraction (`35%` pull factor) with analytical spring recovery:

```tsx
"use client";

import * as React from "react";
import { LazyMotion, domAnimation, m, useMotionValue, useSpring, useReducedMotion } from "motion/react";

export function MagneticButton({
  children,
  onClick,
}: {
  children: React.ReactNode;
  onClick?: () => void;
}) {
  const reduced = useReducedMotion();
  const x = useMotionValue(0);
  const y = useMotionValue(0);
  const springX = useSpring(x, { stiffness: 260, damping: 20 });
  const springY = useSpring(y, { stiffness: 260, damping: 20 });

  const handlePointerMove = (e: React.PointerEvent<HTMLButtonElement>) => {
    if (reduced || e.pointerType !== "mouse") return;
    const rect = e.currentTarget.getBoundingClientRect();
    const centerX = rect.left + rect.width / 2;
    const centerY = rect.top + rect.height / 2;
    x.set((e.clientX - centerX) * 0.28);
    y.set((e.clientY - centerY) * 0.28);
  };

  const handlePointerLeave = () => {
    x.set(0);
    y.set(0);
  };

  return (
    <LazyMotion features={domAnimation} strict>
      <m.button
        type="button"
        style={{ x: springX, y: springY }}
        whileTap={reduced ? undefined : { scale: 0.97 }}
        onPointerMove={handlePointerMove}
        onPointerLeave={handlePointerLeave}
        onClick={onClick}
        className="relative px-5 py-2.5 rounded-[var(--r)] bg-[var(--accent)] text-[var(--accent-ink)] font-semibold text-xs sm:text-sm transition-colors duration-150 hover:opacity-90 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[var(--accent)]"
      >
        {children}
      </m.button>
    </LazyMotion>
  );
}
```

---

## 3. Motion (`motion/react` `LazyMotion`) Orchestration, Bounded Drag & Imperative Controls

Coordinate parent-child stagger, constrained workbench drag (`domMax`), keyframe feedback (`useAnimate`), and `useReducedMotion()` without loading unnecessary global bundles:

### A. Parent-Child Stagger Orchestration (`StaggerBentoGrid`)
Coordinates container entry before staggering child Bento cards or Hero items (`when: "beforeChildren"`, custom index delay capped at `45ms` per item):

```tsx
"use client";

import * as React from "react";
import { LazyMotion, domAnimation, m, useReducedMotion, type Variants } from "motion/react";

const containerVariants: Variants = {
  hidden: { opacity: 0, y: 12 },
  visible: {
    opacity: 1,
    y: 0,
    transition: {
      duration: 0.28,
      ease: [0.16, 1, 0.3, 1],
      when: "beforeChildren",
      staggerChildren: 0.05,
    },
  },
};

const itemVariants: Variants = {
  hidden: { opacity: 0, y: 16 },
  visible: (index: number) => ({
    opacity: 1,
    y: 0,
    transition: {
      type: "spring",
      stiffness: 320,
      damping: 28,
      delay: Math.min(index * 0.04, 0.36),
    },
  }),
};

export function StaggerBentoGrid({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
}) {
  const reduced = useReducedMotion();
  return (
    <LazyMotion features={domAnimation} strict>
      <m.div
        variants={containerVariants}
        initial={reduced ? "visible" : "hidden"}
        whileInView="visible"
        viewport={{ once: true, margin: "-40px" }}
        className={className}
      >
        {React.Children.map(children, (child, index) => (
          <m.div variants={itemVariants} custom={index} key={index}>
            {child}
          </m.div>
        ))}
      </m.div>
    </LazyMotion>
  );
}
```

### B. Bounded Interactive Drag for Hero Workbenches (`DraggableWorkbenchCard`)
Transforms static First-Fold Hero previews into tactile sandboxes using constrained spring drag inside a localized `domMax` boundary:

```tsx
"use client";

import * as React from "react";
import { LazyMotion, domMax, m, useReducedMotion } from "motion/react";

export function DraggableWorkbenchCard({
  title,
  metric,
  children,
}: {
  title: string;
  metric: string;
  children: React.ReactNode;
}) {
  const reduced = useReducedMotion();
  return (
    <LazyMotion features={domMax} strict>
      <m.div
        drag={!reduced}
        dragConstraints={{ left: -24, right: 24, top: -16, bottom: 16 }}
        dragElastic={0.14}
        whileTap={reduced ? undefined : { scale: 0.98 }}
        transition={{ type: "spring", stiffness: 340, damping: 26 }}
        className="cursor-grab active:cursor-grabbing rounded-[var(--r-lg)] border border-[var(--line)] bg-[var(--surface)] p-4 select-none"
      >
        <div className="flex items-center justify-between pb-2.5 mb-3 border-b border-[var(--line)]">
          <span className="text-xs font-mono text-[var(--text-3)]">{title}</span>
          <span className="text-xs font-mono tabular-nums text-[var(--ok)]">{metric}</span>
        </div>
        {children}
      </m.div>
    </LazyMotion>
  );
}
```

### C. Imperative Sequence Controller & Keyframe Arrays (`useAnimate` / `DampedShake`)
Programmatically triggers multi-step keyframe arrays (`x: [0, -6, 6, -4, 4, 0]`, `scale: [1, 1.03, 1]`) with automatic unmount cleanup via `useAnimate`:

```tsx
"use client";

import * as React from "react";
import { useAnimate, useReducedMotion } from "motion/react";

export function ImperativeActionPanel({
  onValidate,
}: {
  onValidate: (code: string) => boolean;
}) {
  const [token, setToken] = React.useState("");
  const [status, setStatus] = React.useState<"idle" | "error" | "ok">("idle");
  const reduced = useReducedMotion();
  const [scope, animate] = useAnimate<HTMLFormElement>();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const ok = onValidate(token);
    if (!ok) {
      setStatus("error");
      if (!reduced && scope.current) {
        await animate(scope.current, { x: [0, -6, 6, -4, 4, 0] }, { duration: 0.32, ease: "easeInOut" });
      }
    } else {
      setStatus("ok");
      if (!reduced && scope.current) {
        await animate(scope.current, { scale: [1, 1.03, 1] }, { duration: 0.26, ease: [0.16, 1, 0.3, 1] });
      }
    }
  };

  return (
    <form
      ref={scope}
      onSubmit={handleSubmit}
      className="flex items-center gap-2 p-3 rounded-[var(--r)] border border-[var(--line)] bg-[var(--surface)]"
    >
      <label htmlFor="session-token" className="sr-only">
        Token Sesi
      </label>
      <input
        id="session-token"
        value={token}
        onChange={(e) => setToken(e.target.value)}
        placeholder="Masukkan kode token (mis: CBT-09)"
        className="min-w-0 flex-1 bg-transparent text-base sm:text-sm font-mono text-stone-100 placeholder:text-stone-500 focus:outline-none"
      />
      <button
        type="submit"
        className="px-3.5 py-1.5 rounded-md bg-emerald-600 text-stone-950 text-xs font-semibold hover:bg-emerald-500 active:scale-[0.97] transition-transform duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-400"
      >
        Verifikasi Token
      </button>
      {status === "error" && (
        <span role="alert" className="text-xs font-mono text-amber-400">
          Token tidak cocok
        </span>
      )}
    </form>
  );
}
```

```css
/* Zero-Dependency CSS Keyframe Equivalent */
@keyframes damped-shake {
  0%, 100% { transform: translate3d(0, 0, 0); }
  20% { transform: translate3d(-6px, 0, 0); }
  40% { transform: translate3d(6px, 0, 0); }
  60% { transform: translate3d(-4px, 0, 0); }
  80% { transform: translate3d(4px, 0, 0); }
}

.animate-shake {
  animation: damped-shake 320ms cubic-bezier(0.36, 0.07, 0.19, 0.97) both;
}

@media (prefers-reduced-motion: reduce) {
  .animate-shake {
    animation: none;
  }
}
```

### D. Multi-Step Drawer (`MultiStepDrawer`)
Smooth step-indexed slide transition for operational workflows without modal stacking:

```tsx
"use client";

import * as React from "react";

export function MultiStepDrawer({
  steps,
}: {
  steps: { title: string; summary: string; detail: string }[];
}) {
  const [stepIdx, setStepIdx] = React.useState(0);
  const current = steps[stepIdx] ?? steps[0];

  return (
    <div className="rounded-xl border border-stone-800 bg-stone-900/80 p-5">
      <div className="flex items-center justify-between mb-3">
        <span className="text-xs font-mono text-stone-400">
          Langkah {stepIdx + 1} dari {steps.length}
        </span>
        <div className="flex items-center gap-1.5">
          {steps.map((s, idx) => (
            <button
              key={s.title}
              type="button"
              aria-label={`Buka langkah ${idx + 1}`}
              onClick={() => setStepIdx(idx)}
              className={`h-1.5 rounded-sm transition-colors duration-150 ${
                idx === stepIdx ? "w-6 bg-emerald-400" : "w-2 bg-stone-700"
              }`}
            />
          ))}
        </div>
      </div>
      <div
        key={stepIdx}
        style={{ animation: "step-fade-in 200ms cubic-bezier(0.16, 1, 0.3, 1)" }}
      >
        <h3 className="text-sm font-semibold text-stone-100 text-balance">{current.title}</h3>
        <p className="text-xs text-stone-400 mt-1">{current.summary}</p>
        <p className="text-xs font-mono text-stone-300 mt-2 pt-2 border-t border-stone-800/80">
          {current.detail}
        </p>
      </div>
    </div>
  );
}
```

---

## 4. Cards: 3D Perspective Tilt with Specular Spotlight (`PerspectiveCard`)

Cards that respond to mouse coordinates (`--mouse-x`, `--mouse-y`) and subtle 3D parallax feel like tangible instruments rather than flat boxes:

```tsx
"use client";

import * as React from "react";

export function PerspectiveCard({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
}) {
  const cardRef = React.useRef<HTMLDivElement>(null);
  const rectRef = React.useRef<DOMRect | null>(null);
  const rafRef = React.useRef<number | null>(null);

  React.useEffect(() => {
    return () => {
      if (rafRef.current !== null) cancelAnimationFrame(rafRef.current);
    };
  }, []);

  const handlePointerEnter = (e: React.PointerEvent<HTMLDivElement>) => {
    if (e.pointerType !== "mouse" || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    rectRef.current = e.currentTarget.getBoundingClientRect();
    e.currentTarget.style.setProperty("--spot-op", "1");
    e.currentTarget.style.setProperty("--tilt-dur", "80ms");
  };

  const handlePointerMove = (e: React.PointerEvent<HTMLDivElement>) => {
    if (e.pointerType !== "mouse" || !cardRef.current || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const rect = rectRef.current ?? cardRef.current.getBoundingClientRect();
    const px = e.clientX - rect.left;
    const py = e.clientY - rect.top;
    const rx = ((py - rect.height / 2) / (rect.height / 2)) * -5;
    const ry = ((px - rect.width / 2) / (rect.width / 2)) * 5;
    if (rafRef.current !== null) cancelAnimationFrame(rafRef.current);
    rafRef.current = requestAnimationFrame(() => {
      const node = cardRef.current;
      if (!node) return;
      node.style.setProperty("--mx", `${px}px`);
      node.style.setProperty("--my", `${py}px`);
      node.style.setProperty("--rx", `${rx.toFixed(2)}deg`);
      node.style.setProperty("--ry", `${ry.toFixed(2)}deg`);
    });
  };

  const handlePointerLeave = () => {
    if (rafRef.current !== null) cancelAnimationFrame(rafRef.current);
    rectRef.current = null;
    const node = cardRef.current;
    if (!node) return;
    node.style.setProperty("--tilt-dur", "360ms");
    node.style.setProperty("--rx", "0deg");
    node.style.setProperty("--ry", "0deg");
    node.style.setProperty("--spot-op", "0");
  };

  return (
    <div
      ref={cardRef}
      onPointerEnter={handlePointerEnter}
      onPointerMove={handlePointerMove}
      onPointerLeave={handlePointerLeave}
      style={{
        transform: "perspective(1000px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg))",
        transition: "transform var(--tilt-dur, 360ms) cubic-bezier(0.16, 1, 0.3, 1)",
      }}
      className={`relative overflow-hidden rounded-[var(--r-lg)] border border-[var(--line)] bg-[var(--surface)] p-6 motion-reduce:transform-none motion-reduce:transition-none ${className}`}
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 opacity-[var(--spot-op,0)] transition-opacity duration-200 motion-reduce:hidden"
        style={{
          background: "radial-gradient(360px circle at var(--mx, 50%) var(--my, 50%), color-mix(in oklch, var(--accent) 12%, transparent), transparent 70%)",
        }}
      />
      <div className="relative z-10">{children}</div>
    </div>
  );
}
```

---

## 5. Data Ledgers, Progressive Disclosure & Live Telemetry

### A. Expandable Data Row & Accordion Item (`ExpandableDataRow` / `AccordionItem`)
Zero-CLS progressive disclosure using CSS Grid `grid-template-rows: 0fr -> 1fr` (composite-friendly without measuring DOM pixel heights):

```tsx
"use client";

import * as React from "react";

export function ExpandableDataRow({
  id,
  primary,
  secondary,
  metric,
  detail,
}: {
  id: string;
  primary: string;
  secondary: string;
  metric: string;
  detail: string;
}) {
  const [open, setOpen] = React.useState(false);

  return (
    <div className="border-b border-stone-800/80">
      <button
        type="button"
        aria-expanded={open}
        onClick={() => setOpen((o) => !o)}
        className="w-full py-3 px-2 flex items-center justify-between text-left text-xs hover:bg-stone-800/40 rounded transition-colors duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500"
      >
        <div className="flex items-center gap-3 min-w-0">
          <span className="font-mono text-stone-400 text-xs">{id}</span>
          <span className="font-medium text-stone-200 truncate">{primary}</span>
          <span className="text-stone-400 hidden sm:inline truncate">{secondary}</span>
        </div>
        <div className="flex items-center gap-4 shrink-0">
          <span className="font-mono tabular-nums font-semibold text-stone-100">{metric}</span>
          <span
            aria-hidden="true"
            style={{
              transform: open ? "rotate(180deg)" : "rotate(0deg)",
              transition: "transform 180ms cubic-bezier(0.16, 1, 0.3, 1)",
            }}
            className="text-stone-400 font-mono"
          >
            v
          </span>
        </div>
      </button>
      <div
        className="grid transition-[grid-template-rows,opacity] duration-200 ease-out"
        style={{
          gridTemplateRows: open ? "1fr" : "0fr",
          opacity: open ? 1 : 0,
        }}
      >
        <div className="overflow-hidden">
          <div className="px-3 pb-3 pt-1 text-xs font-mono text-stone-400 bg-stone-950/40 rounded mb-2">
            {detail}
          </div>
        </div>
      </div>
    </div>
  );
}
```

### B. Animated Tabular Counter Odometer (`CounterOdometer`)
Smoothly interpolates numeric metrics with locked `tabular-nums` so adjacent columns never jitter:

```tsx
"use client";

import * as React from "react";

export function CounterOdometer({
  value,
  suffix = "",
  locale = "en-US",
}: {
  value: number;
  suffix?: string;
  locale?: string;
}) {
  const [display, setDisplay] = React.useState(value);
  const currentRef = React.useRef(value);

  React.useEffect(() => {
    if (typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      currentRef.current = value;
      setDisplay(value);
      return;
    }
    let rafId = 0;
    const start = currentRef.current;
    const delta = value - start;
    if (delta === 0) return;
    const duration = 360;
    const t0 = performance.now();

    const step = (now: number) => {
      const p = Math.min(1, (now - t0) / duration);
      const eased = 1 - Math.pow(1 - p, 3);
      const next = Math.round(start + delta * eased);
      currentRef.current = next;
      setDisplay(next);
      if (p < 1) rafId = requestAnimationFrame(step);
    };
    rafId = requestAnimationFrame(step);
    return () => cancelAnimationFrame(rafId);
  }, [value]);

  return (
    <span className="font-mono tabular-nums">
      {display.toLocaleString(locale)}
      {suffix}
    </span>
  );
}
```

### C. Reversible Action Toast (`ReversibleActionToast`) & Animated Checkmark (`CheckDraw`)
Replaces disruptive confirmation modals with an 8-second undo window and SVG stroke completion:

```tsx
"use client";

import * as React from "react";

export function CheckDraw({
  size = 18,
  className = "text-emerald-400",
}: {
  size?: number;
  className?: string;
}) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" className={className}>
      <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" className="opacity-25" />
      <path
        d="M8 12.5L10.5 15L16 9.5"
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
        style={{
          strokeDasharray: 20,
          strokeDashoffset: 0,
          animation: "check-draw 360ms cubic-bezier(0.16, 1, 0.3, 1) forwards",
        }}
      />
    </svg>
  );
}
```

```css
@keyframes check-draw {
  from { stroke-dashoffset: 20; }
  to { stroke-dashoffset: 0; }
}
@keyframes step-fade-in {
  from { opacity: 0; transform: translate3d(0, 6px, 0); }
  to { opacity: 1; transform: translate3d(0, 0, 0); }
}
@media (prefers-reduced-motion: reduce) {
  @keyframes check-draw {
    from, to { stroke-dashoffset: 0; }
  }
  @keyframes step-fade-in {
    from, to { opacity: 1; transform: none; }
  }
}
```
