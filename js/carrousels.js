/* The three exhibit mechanics. Each keeps working with buttons and the keyboard, and announces its cartel. */
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

function showCartel(box, i) {
  box.querySelectorAll('.cartel').forEach((c) => {
    const on = +c.dataset.i === i;
    if (on && c.hidden) { c.classList.remove('is-new'); void c.offsetWidth; c.classList.add('is-new'); }
    c.hidden = !on;
  });
}

/* ---------- 2006 · wheel in orbit: angle → sin/cos → one matrix() per object, per frame, with inertia ---------- */
export function initWheel(stage, prevBtn, nextBtn, cartels) {
  const items = [...stage.querySelectorAll('.w-item')];
  const N = items.length, STEP = (Math.PI * 2) / N;
  let angle = 0, vel = 0, dragging = false, lastX = 0, lastT = 0, target = null, front = -1, raf = 0, moved = 0, downItem = null;

  function layout() {
    const W = stage.clientWidth, H = stage.clientHeight;
    const R = W * 0.36, RY = H * 0.17;
    items.forEach((b, i) => {
      const a = angle + i * STEP;
      const x = Math.sin(a) * R, z = Math.cos(a);            // z: 1 = front, -1 = back
      const s = 0.62 + 0.38 * (z + 1) / 2, y = z * RY;          // the front object sits low, like the near side of an orbit
      b.style.transform = `matrix(${s.toFixed(3)},0,0,${s.toFixed(3)},${x.toFixed(2)},${y.toFixed(2)})`;
      b.style.opacity = (0.4 + 0.6 * (z + 1) / 2).toFixed(3);
      b.style.zIndex = Math.round((z + 1) * 50);
      b.style.filter = z > 0.92 ? 'none' : `saturate(${(0.4 + 0.6 * (z + 1) / 2).toFixed(2)}) brightness(${(0.6 + 0.4 * (z + 1) / 2).toFixed(2)})`;
    });
    const f = ((Math.round(-angle / STEP) % N) + N) % N;
    if (f !== front) { front = f; items.forEach((b, k) => b.setAttribute('aria-current', k === f ? 'true' : 'false')); showCartel(cartels, f); }
  }
  let lastFrame = 0;
  function tick(now) {
    raf = 0;
    const n = lastFrame ? Math.min(6, (now - lastFrame) / 16.67) : 1; lastFrame = now;   // frames elapsed at 60 Hz
    if (!dragging) {
      if (target !== null) { const d = target - angle; angle += d * (reduce ? 1 : 1 - Math.pow(0.86, n)); if (Math.abs(d) < 0.0005) { angle = target; target = null; } }
      else if (Math.abs(vel) > 0.0004) { angle += vel * n; vel *= Math.pow(0.94, n); if (Math.abs(vel) <= 0.0004) snap(); }
    }
    layout();
    if (dragging || target !== null || Math.abs(vel) > 0.0004) raf = requestAnimationFrame(tick); else lastFrame = 0;
  }
  const kick = () => { if (!raf) raf = requestAnimationFrame(tick); };
  const snap = () => { target = Math.round(angle / STEP) * STEP; kick(); };
  const go = (d) => { vel = 0; target = (target ?? Math.round(angle / STEP) * STEP) - d * STEP; kick(); };

  stage.addEventListener('pointerdown', (e) => {
    if (e.button !== 0) return;
    dragging = true; moved = 0; downItem = e.target.closest('.w-item'); stage.classList.add('dragging'); stage.setPointerCapture(e.pointerId);
    lastX = e.clientX; lastT = performance.now(); vel = 0; target = null; kick();
  });
  stage.addEventListener('pointermove', (e) => {
    if (!dragging) return;
    const dx = e.clientX - lastX, now = performance.now();
    const da = dx / (stage.clientWidth * 0.36) * 0.9;
    angle += da; moved += Math.abs(dx); vel = da / Math.max(1, now - lastT) * 16; lastX = e.clientX; lastT = now; kick();
  });
  const end = (e) => {
    if (!dragging) return; dragging = false; stage.classList.remove('dragging');
    if (e.type === 'pointerup' && downItem && moved <= 6) {   // a tap on an object brings it to the front
      const i = +downItem.dataset.i; let d = ((i - front) % N + N) % N; if (d > N / 2) d -= N; go(d); return;
    }
    if (reduce || Math.abs(vel) < 0.002) snap(); else kick();
  };
  stage.addEventListener('pointerup', end); stage.addEventListener('pointercancel', end);
  nextBtn.addEventListener('click', () => go(1));
  prevBtn.addEventListener('click', () => go(-1));
  stage.tabIndex = 0;
  stage.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') { e.preventDefault(); e.stopPropagation(); go(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); e.stopPropagation(); go(-1); }
  });
  addEventListener('resize', layout);
  layout();
  return { layout, next: () => go(1) };
}

/* ---------- 2007 · curved SVG rail: points from getPointAtLength, one spotlight at a time ---------- */
export function initRail(box, path, beam, cartels) {
  const items = [...box.querySelectorAll('.r-item')];
  const N = items.length;
  let cur = 0;
  function place() {
    const L = path.getTotalLength(), start = L * 0.12, span = L * 0.76;
    items.forEach((el, i) => {
      const pt = path.getPointAtLength(start + span * (i / (N - 1)));
      el.style.left = (pt.x / 600 * 100) + '%'; el.style.top = (pt.y / 300 * 100) + '%';
      el.dataset.x = pt.x / 600 * 100;
    });
    beam.style.left = items[cur].dataset.x + '%';
  }
  function spot(i) {
    cur = i;
    box.classList.add('has-spot');
    items.forEach((el, k) => { el.classList.toggle('spot', k === i); el.setAttribute('aria-pressed', k === i ? 'true' : 'false'); });
    beam.style.left = items[i].dataset.x + '%';
    showCartel(cartels, i);
  }
  items.forEach((el, i) => {
    el.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') spot(i); });
    el.addEventListener('focus', () => spot(i));
    el.addEventListener('click', () => spot(i));
    el.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault(); e.stopPropagation();
      const n = (i + (e.key === 'ArrowRight' ? 1 : -1) + N) % N; items[n].focus();
    });
  });
  addEventListener('resize', place);
  place(); spot(0);
  return { spot };
}

/* ---------- 2008 · shuffling grid: reshuffle the order, let the View Transition move the tiles ---------- */
export function initGrid(list, button, live, cartels, onCollide) {
  const lis = [...list.children];
  const byI = new Map(lis.map((li) => [+li.dataset.i, li]));
  const names = lis.map((li) => li.querySelector('.tile-name').textContent);
  let order = lis.map((li) => +li.dataset.i), sel = order[0];
  lis.forEach((li) => { li.style.viewTransitionName = 'tile-' + li.dataset.i; });

  function render() {
    order.forEach((i) => list.appendChild(byI.get(i)));
    list.querySelectorAll('.tile').forEach((t) => t.setAttribute('aria-pressed', +t.dataset.i === sel ? 'true' : 'false'));
    showCartel(cartels, sel);
  }
  function shuffle() {
    const a = order.slice();
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    if (a[0] === order[0]) [a[0], a[1]] = [a[1], a[0]];
    order = a; sel = order[0];
  }
  list.addEventListener('click', (e) => {
    const t = e.target.closest('.tile'); if (!t) return;
    sel = +t.dataset.i; render();
  });
  button.addEventListener('click', () => {
    onCollide?.();
    const update = () => { shuffle(); render(); };
    if (document.startViewTransition && !reduce) document.startViewTransition(update); else update();
    live.textContent = `Collision ! Au centre : ${names[sel]}.`;
  });
  render();
  return { collide: () => button.click() };
}
