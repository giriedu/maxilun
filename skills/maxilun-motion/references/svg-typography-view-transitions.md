# SVG Choreography, Variable Typography & View Transition Engineering

Studio techniques for precision SVG path morphing, GPU-safe procedural SVG distortion, animated variable font axes, typed `@property` CSS gradients/rings, and collision-free React 19 / browser View Transitions.

---

## 1. SVG Path Drawing & Matched-Vertex Morphing

### A. Length-Exact Stroke Tracing (`getTotalLength`)
Never guess magic constants like `stroke-dasharray: 1000`. Measure path length on mount (or precompute it in build/data):

```ts
export function traceSvgPath(path: SVGGeometryElement, durationMs = 420) {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    path.style.strokeDasharray = 'none';
    path.style.strokeDashoffset = '0';
    return null;
  }
  const len = Math.ceil(path.getTotalLength());
  path.style.strokeDasharray = `${len}`;
  path.style.strokeDashoffset = `${len}`;
  path.style.willChange = 'stroke-dashoffset';
  const anim = path.animate(
    [{ strokeDashoffset: `${len}` }, { strokeDashoffset: '0' }],
    { duration: durationMs, easing: 'cubic-bezier(0.16, 1, 0.3, 1)', fill: 'forwards' }
  );
  anim.finished.finally(() => {
    path.style.willChange = 'auto';
  });
  return anim;
}
```

### B. Matched Command Topology for Clean SVG Morphs
Browser SMIL `<animate attributeName="d">` or CSS `d: path("...")` morphing requires identical command verbs and vertex counts in both source and target strings (same number of `M`, `C`, `L` segments, same point count). When source and target geometries differ in segment count, resample paths or cross-fade (`opacity`) safely instead of snapping mid-frame.

---

## 2. Procedural SVG Filter Textures (`<feTurbulence>` + `<feDisplacementMap>`)

Keep procedural noise/displacement lightweight on compositor memory:
- Bound `primitiveUnits="objectBoundingBox"` and keep `numOctaves <= 2` to avoid main-thread raster stalls on 4K displays.
- Disable continuous filter seed animation under `@media (prefers-reduced-motion: reduce)` and avoid `stdDeviation >= 16` Gaussian blurs (`CMP-016`).

```xml
<svg aria-hidden="true" width="0" height="0" style="position:absolute">
  <defs>
    <filter id="tactile-paper-warp" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.025" numOctaves="2" result="noise" />
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="3" xChannelSelector="R" yChannelSelector="G" />
    </filter>
  </defs>
</svg>
```

---

## 3. Variable Font Axis Choreography & `@property` Interpolation

### A. Animating Variable Font Axes Without Line Reflow
Animate variable axes (`wght`, `wdth`, `slnt`) ONLY inside fixed-width containers or tabular counters/short labels where glyph width shifts will not wrap multi-line paragraphs (`CLS = 0`).

```css
.kinetic-var-label {
  font-variation-settings: "wght" 450, "wdth" 100;
  transition: font-variation-settings 180ms cubic-bezier(0.2, 0, 0, 1);
}

@media (hover: hover) and (prefers-reduced-motion: no-preference) {
  .kinetic-var-label:hover {
    font-variation-settings: "wght" 650, "wdth" 105;
  }
}

@media (prefers-reduced-motion: reduce) {
  .kinetic-var-label {
    transition: none;
  }
}
```

### B. Typed `@property` Registrations for GPU-Composited Rings & Borders
Register numeric or angle CSS custom properties with `inherits: false` so circular progress gauges or orbital borders transition smoothly via pure CSS without JS timers:

```css
@property --sweep-angle {
  syntax: "<angle>";
  inherits: false;
  initial-value: 0deg;
}

.arc-progress {
  --sweep-angle: 0deg;
  background: conic-gradient(var(--accent) var(--sweep-angle), var(--sunken) 0);
  transition: --sweep-angle 380ms cubic-bezier(0.16, 1, 0.3, 1);
}

@media (prefers-reduced-motion: reduce) {
  .arc-progress {
    transition: none;
  }
}
```

---

## 4. Accessible Split-Text Kinetics & Unique `view-transition-name` Rules

1. **Split-Text Screen Reader Rule (`TXT-TEL-01`)**: Every character/word splitter MUST place the unsplit full string inside `aria-label="..."` on the container (`h1`, `p`, `span`) and set `aria-hidden="true"` on every generated word/character `<span>` wrapper so assistive technologies never spell `"H - e - l - l - o"` letter by letter.
2. **Simultaneous `view-transition-name` Uniqueness**: Two currently mounted DOM nodes must never declare identical non-`none` `view-transition-name` values during snapshot capture (`document.startViewTransition` / React `<ViewTransition>`). Always assign distinct record keys (`style={{ viewTransitionName: \`card-${item.id}\` }}`) or bind a single active selection token to one element at a time.

