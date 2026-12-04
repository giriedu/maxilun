# Motion Graphics & Specialized Remotion Packages

Advanced code-defined video composition patterns across Remotion's official packages (`@remotion/transitions`, `@remotion/paths`, `@remotion/three`, `@remotion/captions`, `@remotion/noise`) plus deterministic SVG data-storytelling rules.

---

## 1. Scene Sequencing & Physical Transitions (`@remotion/transitions`)

Always mount scenes with `TransitionSeries` + explicit `linearTiming` or `springTiming` so overlapping cross-scene motion stays frame-deterministic:

```tsx
import { TransitionSeries, linearTiming, springTiming } from '@remotion/transitions';
import { slide } from '@remotion/transitions/slide';
import { wipe } from '@remotion/transitions/wipe';

export function StorySequence() {
  return (
    <TransitionSeries>
      <TransitionSeries.Sequence durationInFrames={90}>
        <OpeningFrame />
      </TransitionSeries.Sequence>
      <TransitionSeries.Transition
        presentation={slide({ direction: 'from-right' })}
        timing={springTiming({ config: { damping: 200 }, durationInFrames: 24 })}
      />
      <TransitionSeries.Sequence durationInFrames={150}>
        <TelemetryShowcase />
      </TransitionSeries.Sequence>
      <TransitionSeries.Transition
        presentation={wipe({ direction: 'from-left' })}
        timing={linearTiming({ durationInFrames: 18 })}
      />
      <TransitionSeries.Sequence durationInFrames={90}>
        <ClosingFrame />
      </TransitionSeries.Sequence>
    </TransitionSeries>
  );
}
```

Remember: transition frames overlap adjacent sequences (`totalDuration = sum(durations) - sum(transitions)`). Compute exact `<Composition durationInFrames={...}>` accounting for overlap so the tail never freezes or truncates.

---

## 2. Vector Path Reveals & Shape Morphing (`@remotion/paths`)

Use `evolvePath(progress, path)` instead of CSS `@keyframes` `stroke-dashoffset`:

```tsx
import { evolvePath } from '@remotion/paths';
import { interpolate, useCurrentFrame, useVideoConfig } from 'remotion';

export function RouteTrace({ d }: { d: string }) {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const progress = interpolate(frame, [0, Math.round(1.2 * fps)], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const evolved = evolvePath(progress, d);

  return (
    <path
      d={d}
      fill="none"
      stroke="var(--accent)"
      strokeWidth={3}
      strokeLinecap="round"
      strokeDasharray={evolved.strokeDasharray}
      strokeDashoffset={evolved.strokeDashoffset}
    />
  );
}
```

---

## 3. Deterministic Noise & 3D Video Canvases (`@remotion/noise`, `@remotion/three`)

1. **Seeded Organic Motion (`noise2D` / `noise3D`)**: Never use `Math.random()` inside video frames. Feed `(seed, frame / fps * frequency, 0)` into `@remotion/noise` `noise2D` for repeatable handheld camera drift, wave turbulence, or floating particle offsets.
2. **Remotion Three (`<ThreeCanvas>`)**:
   - Pass explicit `width` and `height` from `useVideoConfig()`.
   - Disable `useFrame` clock drift: derive camera spline parameters and shader `uTime` purely from `useCurrentFrame() / fps`!
   - When capturing high-polygon or heavy WebGL renders headless, specify `--gl=angle` (or GPU flags documented for Chrome/Remotion headless) so frame rendering completes within Chromium's timeout.

---

## 4. Accessible Word-Synced Captions (`@remotion/captions` + `voice-synthesis-direction.md`)

Enforce broadcast readability metrics aligned with `maxilun-content/references/voice-synthesis-direction.md`:
- Wrap lines cleanly via word/phrase grouping (`createTikTokStyleCaptions` / `<= 42` chars per line, **max 2 lines** per block).
- Lock caption box inside the `>= 10%` bottom safe margin (`>= 108px` bottom inset on 1080p, `>= 180px` on 1080x1920 vertical video).
- Contrast scrim (`rgba(12, 14, 18, 0.78)` or canonical `--sunken`) guarantees `>= 4.5:1` ratio regardless of moving footage underneath.

---

## 5. Data-Driven SVG Charts with Mandatory Provenance

When animating quantitative charts (`Examples/DataVizScene.tsx`):
- Drive bar heights, area paths, and `tabular-nums` counter ticks from explicit `inputProps` + `spring()`/`interpolate()`.
- Render a compact factual **source or illustrative label** in the lower safe region (e.g., `Source: Production Billing Ledger (Q4 2026)` or `Illustrative sample data — swap via inputProps`). Never render invented precision claims without provenance.

