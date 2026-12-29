/* living-character.js - behaviour for a character drawn in code. Part of maxilun-mascot-ui.
 *
 * This file knows how a character moves, looks, blinks, reacts, and travels between screens.
 * It does not know what the character looks like: the product draws its own in `draw`.
 *
 *   const actor = createCharacter({
 *     canvas,                                  // covers the window, pointer-events: none, aria-hidden
 *     size: 260,                               // height in the units used by draw
 *     channels: { lid: 0, eyes: 1, fill: 0 },  // your own dials and their resting values
 *     moods: { asleep: { eyes: 0 }, happy: { lid: 0.3 } },   // named sets of dial positions
 *     idle(set, t, mood) {},                   // optional: small breathing changes each frame
 *     draw(ctx, pose, t) {},                   // origin is the point where the character stands
 *   });
 *   actor.stand(element);          // live inside this element's box; call again to walk to another
 *   actor.mood('asleep');          // ease every dial to a named set
 *   actor.set({ fill: 0.4 });      // ease single dials, kept across moods
 *   actor.hop(1); actor.nudge('lean', 3);      // one-off impulses
 *   actor.lookAt(elementOrPoint);  // null: follow the pointer
 *   actor.where();                 // {x, y, scale} in window pixels, for things that fly to it
 *   actor.destroy();
 *
 * Reduced motion: every change lands at once and nothing loops. The loop also stops while the tab is
 * hidden. The character never carries meaning alone: say the same thing in text.
 */
function createCharacter({ canvas, size, channels = {}, moods = {}, idle, draw, springs = {} }) {
  const ctx = canvas.getContext('2d');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const spring = (value, stiffness = 170, damping = 20) => ({ value, target: value, speed: 0, stiffness, damping });

  // Built-in dials: place, size, stretch (volume is kept), lean, blink, and where the eyes point.
  const dials = {
    x: spring(0, 90, 15), y: spring(0, 90, 15), scale: spring(1, 90, 17), jump: spring(0, 210, 13),
    stretch: spring(0, 320, 13), lean: spring(0, 160, 11), blink: spring(0, 900, 60), gazeX: spring(0, 120, 18), gazeY: spring(0, 120, 18),
  };
  for (const [name, value] of Object.entries(channels)) dials[name] = spring(value, ...(springs[name] || []));

  let home = null, watched = null, pointer = null, current = '', placed = false;
  let frame = 0, last = 0, clock = 0, nextBlink = 2, width = 0, height = 0;
  const held = {};

  function resize() {
    const ratio = Math.min(devicePixelRatio || 1, 2);
    width = innerWidth; height = innerHeight;
    canvas.width = width * ratio; canvas.height = height * ratio;
    canvas.style.width = width + 'px'; canvas.style.height = height + 'px';
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    wake();
  }

  function settle(d) { d.value = d.target; d.speed = 0; }

  function step(d, dt) {
    // Two short steps keep stiff springs stable when a frame is late.
    for (let i = 0; i < 2; i++) {
      d.speed += ((d.target - d.value) * d.stiffness - d.speed * d.damping) * (dt / 2);
      d.value += d.speed * (dt / 2);
    }
  }

  function centre(target) {
    if (!target) return null;
    if (typeof target.x === 'number' && !target.getBoundingClientRect) return target;
    const r = target.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  }

  function follow() {
    if (home) {
      const r = home.getBoundingClientRect();
      dials.x.target = r.left + r.width / 2;
      dials.y.target = r.bottom;
      dials.scale.target = r.height / size;
      // Scrolling must not feel like walking: only a change of home is animated.
      if (!placed) { settle(dials.x); settle(dials.y); settle(dials.scale); placed = true; }
      else if (home.lastTop !== undefined && home.lastTop !== r.top) dials.y.value += r.top - home.lastTop;
      home.lastTop = r.top;
    }
    const point = centre(watched) || pointer;
    const eyeY = dials.y.value - size * dials.scale.value * 0.6;
    const dx = point ? point.x - dials.x.value : 0, dy = point ? point.y - eyeY : 0;
    const far = Math.hypot(dx, dy) || 1, reach = Math.min(1, far / 220);
    dials.gazeX.target = (dx / far) * reach;
    dials.gazeY.target = (dy / far) * reach;
  }

  function paint() {
    const pose = {};
    for (const [name, d] of Object.entries(dials)) pose[name] = d.value;
    ctx.clearRect(0, 0, width, height);
    if (!home) return;
    ctx.save();
    ctx.translate(pose.x, pose.y);
    ctx.scale(pose.scale, pose.scale);
    ctx.save();
    ctx.translate(0, -Math.max(0, pose.jump) * size * 0.35);
    ctx.rotate(pose.lean * 0.12);
    ctx.scale(1 - pose.stretch * 0.5, 1 + pose.stretch);
    pose.lift = Math.max(0, pose.jump);
    draw(ctx, pose, clock);
    ctx.restore();
    ctx.restore();
  }

  function tick(now) {
    frame = 0;
    const dt = Math.min(0.04, (now - last) / 1000 || 0.016);
    last = now; clock += dt;
    follow();
    if (idle) idle((name, value) => { dials[name].target = (name in held ? held[name] : value); }, clock, current);
    if (clock > nextBlink) { dials.blink.target = 1; if (clock > nextBlink + 0.09) { dials.blink.target = 0; nextBlink = clock + 2 + ((clock * 7.3) % 3.5); } }
    const falling = dials.jump.value > 0.02 && dials.jump.speed < 0;
    for (const d of Object.values(dials)) step(d, dt);
    if (falling && dials.jump.value <= 0.02) dials.stretch.speed -= 3.2;   // landing squash
    paint();
    if (!document.hidden) wake();
  }

  function wake() {
    if (calm.matches) {
      follow();
      for (const d of Object.values(dials)) settle(d);
      dials.jump.value = dials.stretch.value = dials.blink.value = 0;
      paint();
      return;
    }
    if (!frame) frame = requestAnimationFrame(tick);
  }

  const onPointer = (e) => { pointer = { x: e.clientX, y: e.clientY }; };
  const onVisible = () => { last = performance.now(); if (!document.hidden) wake(); };
  const onScroll = () => { if (calm.matches) wake(); };
  addEventListener('resize', resize);
  addEventListener('pointermove', onPointer, { passive: true });
  addEventListener('scroll', onScroll, { passive: true, capture: true });
  document.addEventListener('visibilitychange', onVisible);
  calm.addEventListener('change', wake);
  resize();

  return {
    stand(element) { home = element; home.lastTop = undefined; if (current && placed) { dials.stretch.speed += 1.2; } wake(); },
    mood(name) {
      if (!(name in moods)) throw new Error(`unknown mood: ${name}`);
      current = name;
      for (const key of Object.keys(channels)) dials[key].target = key in held ? held[key] : (moods[name][key] ?? channels[key]);
      wake();
    },
    set(values) { for (const [key, value] of Object.entries(values)) { held[key] = value; dials[key].target = value; } wake(); },
    release(...keys) { for (const key of keys) delete held[key]; this.mood(current); },
    hop(power = 1) { dials.stretch.speed -= 1.5 * power; dials.jump.speed += 9 * power; wake(); },
    nudge(name, speed) { dials[name].speed += speed; wake(); },
    lookAt(target) { watched = target; wake(); },
    where: () => ({ x: dials.x.value, y: dials.y.value, scale: dials.scale.value }),
    get current() { return current; },
    destroy() {
      cancelAnimationFrame(frame);
      removeEventListener('resize', resize);
      removeEventListener('pointermove', onPointer);
      removeEventListener('scroll', onScroll, { capture: true });
      document.removeEventListener('visibilitychange', onVisible);
      calm.removeEventListener('change', wake);
    },
  };
}
