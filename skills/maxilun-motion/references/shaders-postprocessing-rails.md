# Shaders, Post-Processing, Instancing & Scroll Camera Rails

Studio-grade Three.js / React Three Fiber (R3F) patterns for custom GLSL shaders, budgeted post-processing pipelines, instanced geometry at high entity counts, and spline camera choreography synced to a single Lenis + GSAP ticker.

---

## 1. Custom GLSL `ShaderMaterial` with Deterministic Uniforms

Pass a normalized `uTime` derived from `useFrame` delta clamping (`Math.min(delta, 0.05)`) or timeline progress so renders remain stable across frame-rate fluctuations and headless captures:

```tsx
import * as THREE from 'three';

const vertexShader = /* glsl */ `
  varying vec2 vUv;
  uniform float uTime;
  uniform float uReducedMotion;

  void main() {
    vUv = uv;
    vec3 pos = position;
    float wave = (1.0 - uReducedMotion) * sin(pos.x * 2.5 + uTime * 1.4) * 0.08;
    pos.z += wave;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(pos, 1.0);
  }
`;

const fragmentShader = /* glsl */ `
  varying vec2 vUv;
  uniform vec3 uColorSurface;
  uniform vec3 uColorAccent;
  uniform float uProgress;

  void main() {
    float band = smoothstep(0.15, 0.85, vUv.y + uProgress * 0.2);
    vec3 col = mix(uColorSurface, uColorAccent, band * 0.35);
    gl_FragColor = vec4(col, 1.0);
  }
`;

export function createSurfaceShader(accentHex: string, surfaceHex: string, reducedMotion: boolean) {
  return new THREE.ShaderMaterial({
    vertexShader,
    fragmentShader,
    uniforms: {
      uTime: { value: 0 },
      uProgress: { value: 0 },
      uReducedMotion: { value: reducedMotion ? 1.0 : 0.0 },
      uColorAccent: { value: new THREE.Color(accentHex) },
      uColorSurface: { value: new THREE.Color(surfaceHex) },
    },
  });
}
```

---

## 2. Budgeted `@react-three/postprocessing` Pipeline

Keep post-processing under **2 GPU fullscreen passes** and disable heavy multi-sample blur passes on low-power / coarse-pointer mobile GPUs:

- **Multisampling**: Set `<EffectComposer multisampling={0}>` when main renderer already handles antialiasing or DPR is capped (`dpr={[1, 1.5]}` mobile, `[1, 2]` desktop).
- **Selective Bloom over Global Bloom**: Threshold bloom luminance above `1.0` (`luminanceThreshold={1.05}`, `mipmapBlur`) with HDR emissive materials (`toneMapped={false}`, emissive intensity `1.5–2.2`) so typography and neutral surfaces never wash out in cheap neon haze (`CLR-001` / `CMP-019`).
- **Tactile Film Grain**: Use `<Noise opacity={0.025} />` only on dark atmospheric canvases to prevent 8-bit gradient banding.
- **Cleanup**: Dispose composer passes on unmount alongside geometry/material cleanup (`references/web3d-engine-playbook.md`).

---

## 3. High-Count `InstancedMesh` (1 Draw Call, Zero GC Allocation)

Never mount hundreds of individual `<mesh>` nodes. Batch particles, nodes, or data bars into one `THREE.InstancedMesh` with module-scope scratch objects (`THREE.Object3D`, `THREE.Color`) so `useFrame` never allocates heap memory:

```tsx
const dummy = new THREE.Object3D();

export function InstancedField({ count = 1200 }: { count?: number }) {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  const reduced = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  useEffect(() => {
    const inst = meshRef.current;
    return () => {
      inst?.geometry.dispose();
      (inst?.material as THREE.Material | undefined)?.dispose();
    };
  }, []);

  useFrame(({ clock }) => {
    const inst = meshRef.current;
    if (!inst) return;
    const t = reduced ? 0 : clock.elapsedTime;
    const cols = 40;
    for (let i = 0; i < count; i++) {
      const gx = (i % cols) - cols / 2;
      const gz = Math.floor(i / cols) - count / (2 * cols);
      dummy.position.set(gx * 0.45, Math.sin(t + i * 0.15) * 0.25, gz * 0.45);
      dummy.updateMatrix();
      inst.setMatrixAt(i, dummy.matrix);
    }
    inst.instanceMatrix.needsUpdate = true;
  });

  return (
    <instancedMesh ref={meshRef} args={[undefined, undefined, count]}>
      <boxGeometry args={[0.18, 0.18, 0.18]} />
      <meshStandardMaterial roughness={0.6} metalness={0.2} />
    </instancedMesh>
  );
}
```

---

## 4. Scroll-Driven `CatmullRomCurve3` Camera Rail (One-Loop Rule)

Connect scroll progress `p in [0, 1]` from `references/scroll-spines-and-transitions.md` (`ScrollTrigger.create({ scrub: 0.6, onUpdate })`) directly to a closed or open camera spline without running a second RAF loop:

```ts
const scratchTarget = new THREE.Vector3();
const scratchPos = new THREE.Vector3();

const cameraCurve = new THREE.CatmullRomCurve3([
  new THREE.Vector3(0, 1.4, 8.0),
  new THREE.Vector3(3.2, 1.8, 5.2),
  new THREE.Vector3(-2.4, 0.9, 2.8),
  new THREE.Vector3(0.0, 2.2, 6.0),
]);

const lookCurve = new THREE.CatmullRomCurve3([
  new THREE.Vector3(0, 0.6, 0),
  new THREE.Vector3(0.5, 0.8, 0),
  new THREE.Vector3(-0.3, 0.4, -0.5),
  new THREE.Vector3(0, 0.6, 0),
]);

export function stepCameraRail(camera: THREE.PerspectiveCamera, scrollProgress: number, reducedMotion: boolean) {
  const clamped = Math.min(1, Math.max(0, reducedMotion ? 0 : scrollProgress));
  cameraCurve.getPointAt(clamped, scratchPos);
  lookCurve.getPointAt(clamped, scratchTarget);
  camera.position.lerp(scratchPos, 0.18);
  camera.lookAt(scratchTarget);
}
```

Always expose keyboard/button camera chapter buttons (`1..4`) in the DOM layer (`20%` viewport HUD controls or chapter tabs) so keyboard-only and `prefers-reduced-motion` users can jump to every camera stop without scrolling.

