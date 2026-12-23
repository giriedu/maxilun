'use client';

import './starter-r3f-scene.css';
import React, { Component, Suspense, useEffect, useRef, useState } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { Clone, OrbitControls, PerformanceMonitor, useGLTF } from '@react-three/drei';

class ModelBoundary extends Component {
  state = { failed: false };
  static getDerivedStateFromError() { return { failed: true }; }
  render() { return this.state.failed ? this.props.fallback : this.props.children; }
}

function Model({ path, running, pivot, onReady }) {
  const { scene } = useGLTF(path);
  useEffect(() => { onReady(true); }, [scene, onReady]);
  useFrame((_, delta) => {
    if (running) pivot.current.rotation.y += Math.min(delta, 0.05) * 0.15;
  });
  return (
    <group ref={pivot}>
      <Clone object={scene} />
    </group>
  );
}

// Supply a reviewed, self-contained same-origin GLB with its pivot at the origin.
export function StarterR3FExperience({ modelPath = '/models/sample.glb', poster, label = 'Model 3D' }) {
  const fallback = (
    <figure>
      {poster && <img src={poster} alt={label} style={{ maxWidth: '100%' }} />}
      <figcaption role="status">Tampilan 3D tidak tersedia. {label}</figcaption>
    </figure>
  );
  if (!/^\/(?!\/)[^\\?#]+\.glb$/i.test(modelPath)) return fallback;
  return (
    <ModelBoundary key={modelPath} fallback={fallback}>
      <Viewer path={modelPath} label={label} fallback={fallback} />
    </ModelBoundary>
  );
}

function Viewer({ path, label, fallback }) {
  const controls = useRef(null);
  const [ready, setReady] = useState(false);
  const [paused, setPaused] = useState(false);
  const [reduced, setReduced] = useState(true);
  const [visible, setVisible] = useState(false);
  const [dpr, setDpr] = useState(1);
  const pivot = useRef(null);
  const [lost, setLost] = useState(false);
  const [canvas, setCanvas] = useState(null);
  useEffect(() => {
    const preference = window.matchMedia('(prefers-reduced-motion: reduce)');
    const sync = () => {
      setReduced(preference.matches);
      setVisible(!document.hidden);
    };
    sync();
    setDpr(Math.min(2, Math.max(1, window.devicePixelRatio)));
    preference.addEventListener('change', sync);
    document.addEventListener('visibilitychange', sync);
    return () => {
      preference.removeEventListener('change', sync);
      document.removeEventListener('visibilitychange', sync);
    };
  }, []);
  useEffect(() => {
    const fail = () => setLost(true);
    canvas?.addEventListener('webglcontextlost', fail);
    return () => canvas?.removeEventListener('webglcontextlost', fail);
  }, [canvas]);

  if (lost) return fallback;
  const running = ready && visible && !paused && !reduced;
  function rotate(step) {
    setPaused(true);
    const orbit = controls.current;
    if (orbit) orbit.setAzimuthalAngle(orbit.getAzimuthalAngle() + step);
  }
  return (
    <section className="model-viewer" aria-label={label}>
      <div className="model-viewer__stage">
        <Canvas camera={{ position: [0, 1.8, 3.5], fov: 45 }}
          onCreated={({ gl }) => setCanvas(gl.domElement)}
          fallback={fallback} frameloop={running ? 'always' : 'demand'} dpr={dpr}>
          {running && <PerformanceMonitor onDecline={() => setDpr(value => Math.max(1, value - 0.25))} />}
          <ambientLight intensity={0.6} />
          <directionalLight position={[6, 8, 6]} intensity={1.4} />
          <Suspense fallback={null}>
            <Model path={path} running={running} pivot={pivot} onReady={setReady} />
          </Suspense>
          <OrbitControls ref={controls} enableZoom={false} enablePan={false}
            enableDamping={false} onStart={() => setPaused(true)} />
        </Canvas>
      </div>
      {!ready && <p role="status">Memuat model 3DÃ¢â‚¬Â¦</p>}
      {ready && <div role="group" aria-label="Kontrol model">
        <button type="button" onClick={() => rotate(Math.PI / 8)}>Putar kiri</button>
        <button type="button" onClick={() => rotate(-Math.PI / 8)}>Putar kanan</button>
        <button type="button" onClick={() => {
          setPaused(true);
          controls.current?.reset();
          if (pivot.current) pivot.current.rotation.y = 0;
        }}>Atur ulang</button>
        {!reduced && <button type="button" onClick={() => setPaused(value => !value)}>
          {paused ? 'Lanjutkan' : 'Jeda'}
        </button>}
      </div>}
    </section>
  );
}
