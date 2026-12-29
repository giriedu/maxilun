/* touch-kit.js - the physics and feedback behind a screen people operate with their hands.
 * Part of maxilun-motion. No dependencies. It draws nothing of its own: the product supplies the objects.
 *
 *   const kit = createTouchKit();
 *   const s = kit.spring({ x: 0, lift: 0 }, (v) => place(v));   // s.to({x: 40}), s.jump({x: 0}), s.kick({x: 300})
 *   kit.drag(element, { start(p){}, move(p){}, end(p){}, cancel(){}, when(){} });   // p: {x, y, dx, dy, vx, vy}
 *       Do not move the held element in the DOM (append, insertBefore): that ends the touch. Move its siblings.
 *   kit.hint(ghost, { from: () => point, to: () => point, wait: 2500 });  // shows the gesture until the first touch
 *   kit.scatter(x, y, { count, paint(ctx, i){} });              // small pieces of the material, not confetti
 *   kit.swap(element, text);                                    // replace words, old out, new in
 *   await kit.beat(400);                                        // pause in a sequence; rejects after stop()
 *   kit.sound('chop');                                          // silent until kit.audio(true)
 *   kit.stop();
 *
 * Every movement can be interrupted: a new target takes over from the current place and speed.
 * Reduced motion: springs land at once, scatter and hint do nothing, beats shorten. Outcomes are the same.
 * Dragging needs a second way: give the same object a click or key action that ends in the same state.
 */
function createTouchKit({ sounds = {} } = {}) {
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const live = new Set(), held = new WeakSet(), cleanups = [], pieces = [];
  let frame = 0, last = 0, layer = null, context = null, stopped = false, heard = false;

  function loop(now) {
    frame = 0;
    const dt = Math.min(0.032, (now - last) / 1000 || 0.016);
    last = now;
    for (const s of live) s.step(dt);
    if (pieces.length) paintPieces(dt);
    if (live.size || pieces.length) wake();
  }
  function wake() { if (!frame && !stopped) { frame = requestAnimationFrame(loop); } }

  function spring(values, apply, { stiffness = 260, damping = 22 } = {}) {
    const names = Object.keys(values), now = { ...values }, goal = { ...values }, speed = {};
    for (const n of names) speed[n] = 0;
    const self = {
      now, goal,
      to(next) { Object.assign(goal, next); if (calm.matches) return self.jump(next); live.add(self); wake(); return self; },
      jump(next) { for (const n of Object.keys(next)) { now[n] = goal[n] = next[n]; speed[n] = 0; } apply(now); return self; },
      follow(next) { for (const n of Object.keys(next)) { now[n] = goal[n] = next[n]; } apply(now); live.add(self); wake(); return self; },
      kick(push) { if (calm.matches) return self; for (const n of Object.keys(push)) speed[n] += push[n]; live.add(self); wake(); return self; },
      step(dt) {
        let resting = true;
        for (const n of names) {
          for (let i = 0; i < 2; i++) { speed[n] += ((goal[n] - now[n]) * stiffness - speed[n] * damping) * dt / 2; now[n] += speed[n] * dt / 2; }
          if (Math.abs(speed[n]) > 0.02 || Math.abs(goal[n] - now[n]) > 0.004) resting = false; else { now[n] = goal[n]; speed[n] = 0; }
        }
        apply(now);
        if (resting) live.delete(self);
      },
      end() { live.delete(self); },
    };
    apply(now);
    return self;
  }

  function listen(target, type, fn, options) { target.addEventListener(type, fn, options); const off = () => target.removeEventListener(type, fn, options); cleanups.push(off); return off; }

  function drag(element, { start, move, end, cancel, when = () => true, threshold = 4 }) {
    let id = null, from = null, before = null, moving = false, dragged = false;
    const read = (e) => {
      const dt = Math.max(1, e.timeStamp - before.t), p = { x: e.clientX, y: e.clientY, dx: e.clientX - from.x, dy: e.clientY - from.y };
      p.vx = before.vx * 0.6 + (e.clientX - before.x) / dt * 0.4; p.vy = before.vy * 0.6 + (e.clientY - before.y) / dt * 0.4;
      before = { x: e.clientX, y: e.clientY, t: e.timeStamp, vx: p.vx, vy: p.vy };
      return p;
    };
    const drop = (e, done) => { if (e.pointerId !== id) return; id = null; element.classList.remove('is-held'); if (moving) { dragged = true; setTimeout(() => { dragged = false; }); } if (done && moving) end?.(read(e)); else cancel?.(moving); moving = false; };
    const offs = [
      listen(element, 'pointerdown', (e) => {
        // One finger holds one thing: an object inside a draggable surface wins over the surface.
        if (id !== null || held.has(e) || !when() || (e.pointerType === 'mouse' && e.button !== 0)) return;
        held.add(e);
        id = e.pointerId; moving = false; from = { x: e.clientX, y: e.clientY }; before = { ...from, t: e.timeStamp, vx: 0, vy: 0 };
        element.setPointerCapture(id); element.classList.add('is-held');
      }),
      listen(element, 'pointermove', (e) => {
        if (e.pointerId !== id) return;
        const p = read(e);
        if (!moving) { if (Math.hypot(p.dx, p.dy) < threshold) return; moving = true; start?.(p); }
        move?.(p);
      }),
      listen(element, 'pointerup', (e) => drop(e, true)),
      listen(element, 'pointercancel', (e) => drop(e, false)),
      // A drag ends in a click on the same element; the drag has already done the work.
      listen(element, 'click', (e) => { if (dragged) { e.stopImmediatePropagation(); e.preventDefault(); } }, true),
    ];
    return () => offs.forEach((off) => off());
  }

  function hint(ghost, { from, to, wait = 2500, travel = 1300 }) {
    let timer = 0, run = null, over = false;
    const show = () => {
      if (over || calm.matches) return;
      const a = from(), b = to();
      if (!a || !b) return;
      const at = (p, s) => `translate(${p.x}px, ${p.y}px) scale(${s})`;
      run = ghost.animate([
        { transform: at(a, 1.25), opacity: 0 }, { transform: at(a, 1), opacity: 1, offset: 0.18 },
        { transform: at(b, 1), opacity: 1, offset: 0.8, easing: 'ease-out' }, { transform: at(b, 1.25), opacity: 0 },
      ], { duration: travel, easing: 'cubic-bezier(.45,0,.2,1)' });
      run.onfinish = () => { timer = setTimeout(show, wait); };
    };
    timer = setTimeout(show, wait);
    const end = () => { over = true; clearTimeout(timer); run?.cancel(); off(); };
    const off = listen(window, 'pointerdown', end, { capture: true, once: true });
    cleanups.push(end);
    return end;
  }

  function paintPieces(dt) {
    const g = layer.getContext('2d'), ratio = Math.min(devicePixelRatio || 1, 2);
    if (layer.width !== Math.round(innerWidth * ratio) || layer.height !== Math.round(innerHeight * ratio)) { layer.width = Math.round(innerWidth * ratio); layer.height = Math.round(innerHeight * ratio); }
    g.setTransform(ratio, 0, 0, ratio, 0, 0); g.clearRect(0, 0, innerWidth, innerHeight);
    for (let i = pieces.length - 1; i >= 0; i--) {
      const p = pieces[i];
      p.age += dt; p.vy += p.weight * dt; p.vx *= 1 - 1.6 * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.turn += p.spin * dt;
      if (p.age > p.life) { pieces.splice(i, 1); continue; }
      g.save(); g.globalAlpha = Math.min(1, (p.life - p.age) * 4); g.translate(p.x, p.y); g.rotate(p.turn); p.paint(g, p.i); g.restore();
    }
  }
  function scatter(x, y, { count = 12, paint, speed = 220, weight = 900, life = 0.8, angle = -Math.PI / 2, spread = Math.PI * 1.4 }) {
    if (calm.matches || stopped) return;
    if (!layer) {
      layer = document.createElement('canvas'); layer.setAttribute('aria-hidden', 'true');
      layer.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:50';
      document.body.append(layer);
    }
    for (let i = 0; i < count; i++) {
      const a = angle + (Math.random() - 0.5) * spread, v = speed * (0.4 + Math.random() * 0.8);
      pieces.push({ i, x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, turn: Math.random() * 6, spin: (Math.random() - 0.5) * 14, age: 0, life: life * (0.7 + Math.random() * 0.6), weight, paint });
    }
    wake();
  }

  function swap(element, text) {
    if (element.textContent === text) return;
    element.getAnimations().forEach((a) => a.cancel());
    element.textContent = text;
    if (!calm.matches) element.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 220, easing: 'cubic-bezier(.2,.8,.2,1)' });
  }

  const beats = new Set();
  function beat(ms) {
    return new Promise((resolve, reject) => {
      const b = { reject, timer: setTimeout(() => { beats.delete(b); resolve(); }, calm.matches ? Math.min(ms, 60) : ms) };
      beats.add(b);
    });
  }
  function clearBeats() { for (const b of beats) { clearTimeout(b.timer); b.reject(new DOMException('interrupted', 'AbortError')); } beats.clear(); }

  function sound(name) {
    if (!heard || !sounds[name]) return;
    context ||= new AudioContext();
    context.resume();
    sounds[name](context, context.currentTime);
  }

  return {
    calm, spring, drag, hint, scatter, swap, beat, clearBeats, sound,
    audio(on) { heard = on; },
    stop() { stopped = true; cancelAnimationFrame(frame); live.clear(); pieces.length = 0; clearBeats(); cleanups.forEach((off) => off()); layer?.remove(); context?.close(); },
  };
}
