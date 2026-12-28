/* The gold mark. Scroll brings its two halves together; once they lock, a slider carries a light
   across the metal. Every position is a rendered picture, so it looks the same on any device. */
(() => {
  const root = document.querySelector("[data-lock]");
  const canvas = root?.querySelector("canvas"), slider = root?.querySelector("input");
  const ctx = canvas?.getContext("2d", { alpha: false });
  if (!ctx || !window.createImageBitmap) return;
  const LOCK = 30, LIGHT = 30, COUNT = LOCK + LIGHT, WIDTH = 1440, HEIGHT = 810;
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const small = innerWidth < 760 || navigator.connection?.saveData;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = (a, b, v) => { const x = clamp((v - a) / (b - a)); return x * x * (3 - 2 * x); };
  const files = [], bitmaps = new Map(), pending = new Set();
  let asked = false, seen = false, frame = 0, scroll = null, light = 0, goal = 0, glide = 0, flash = 0, met = null, drawn = "", held = false;

  // Coarse steps first, then every picture between them. Phones stop at every second one.
  async function load() {
    if (asked) return;
    asked = true;
    const order = [];
    for (const step of small ? [8, 4, 2] : [8, 4, 2, 1]) for (let i = 0; i < COUNT; i += step) if (!order.includes(i)) order.push(i);
    if (!order.includes(LOCK)) order.unshift(LOCK);
    const next = async () => {
      while (order.length) {
        const i = order.shift();
        try { const reply = await fetch(`assets/film/gold/${String(i).padStart(3, "0")}.webp`); if (reply.ok) { files[i] = await reply.blob(); wake(); } } catch { /* its neighbours stand in */ }
      }
    };
    for (let k = 0; k < 4; k++) next();
  }
  const seek = (has, i, dir) => { for (let k = i; k >= 0 && k < COUNT; k += dir) if (has(k)) return k; return -1; };
  function want(i) {
    if (i < 0 || !files[i] || bitmaps.has(i) || pending.has(i) || pending.size > 4) return;
    pending.add(i);
    createImageBitmap(files[i]).then((picture) => bitmaps.set(i, picture), () => { files[i] = undefined; }).finally(() => { pending.delete(i); wake(); });
  }
  function pair(at) {
    const i = Math.floor(at), has = (n) => files[n], ready = (n) => bitmaps.has(n);
    for (const k of [seek(has, i, -1), seek(has, i + 1, 1), seek(has, i + 2, 1), seek(has, i - 1, -1), i + 3, i + 4]) want(k);
    if (bitmaps.size > 14) for (const [k, picture] of bitmaps) if (Math.abs(k - i) > 8 && bitmaps.size > 10) { picture.close(); bitmaps.delete(k); }
    let a = seek(ready, i, -1), b = seek(ready, i + 1, 1);
    if (a < 0) a = b;
    if (b < 0) b = a;
    return a < 0 ? null : [a, b, a === b ? 0 : clamp((at - a) / (b - a))];
  }

  function paint(at) {
    const found = pair(at);
    if (!found) return;
    const ratio = Math.min(devicePixelRatio || 1, 1.5), w = Math.round(canvas.clientWidth * ratio), h = Math.round(canvas.clientHeight * ratio);
    const [a, b, x] = found, key = `${a} ${b} ${x.toFixed(3)} ${w} ${h} ${flash.toFixed(3)}`;
    if (key === drawn || !w) return;
    drawn = key;
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    const scale = Math.max(w / WIDTH, h / HEIGHT), dw = WIDTH * scale, dh = HEIGHT * scale, left = (w - dw) / 2, top = (h - dh) * 0.4;
    ctx.drawImage(bitmaps.get(a), left, top, dw, dh);
    if (x > 0.01) { ctx.globalAlpha = x; ctx.drawImage(bitmaps.get(b), left, top, dw, dh); ctx.globalAlpha = 1; }
    if (flash > 0) {
      const cx = left + dw * 0.5, cy = top + dh * 0.42, glow = ctx.createRadialGradient(cx, cy, 0, cx, cy, dw * 0.5);
      glow.addColorStop(0, `rgb(255 236 180 / ${flash * 0.85})`); glow.addColorStop(0.25, `rgb(240 180 80 / ${flash * 0.4})`); glow.addColorStop(1, "rgb(240 180 80 / 0)");
      ctx.globalCompositeOperation = "screen"; ctx.fillStyle = glow; ctx.fillRect(0, 0, w, h); ctx.globalCompositeOperation = "source-over";
    }
    root.classList.add("is-ready");
  }

  const place = () => {
    if (calm.matches) return 1;
    const box = root.getBoundingClientRect();
    return clamp((innerHeight * 0.55 - box.top) / (box.height - innerHeight * 0.45));
  };
  const show = (v) => { slider.value = Math.round(v * 100); root.style.setProperty("--light", v.toFixed(4)); };
  function tick(now) {
    frame = 0;
    const target = place();
    scroll = scroll === null || calm.matches ? target : scroll + (target - scroll) * 0.14;
    if (Math.abs(target - scroll) < 0.0005) scroll = target;
    const locked = scroll > 0.62;
    if (locked && !met) { flash = met === null ? 0 : 1; if (!held && !calm.matches) glide = now; }
    if (!locked) glide = 0;
    met = locked;
    root.classList.toggle("is-locked", locked);
    // One pass of light by itself, then it waits for a hand.
    if (glide) {
      const t = (now - glide) / 4200;
      goal = t < 0.62 ? ease(0, 0.62, t) : 1 - 0.56 * ease(0.62, 1, t);
      if (t >= 1) glide = 0;
      show(goal);
    }
    light += (goal - light) * (calm.matches ? 1 : 0.16);
    if (Math.abs(goal - light) < 0.0008) light = goal;
    flash = flash < 0.01 ? 0 : flash * 0.94;
    const shut = clamp(scroll / 0.6), lit = light * ease(0.6, 0.7, scroll);
    paint(locked ? LOCK + lit * (LIGHT - 1) : shut * (LOCK - 1));
    if (seen && !document.hidden && (glide || flash || pending.size || scroll !== target || light !== goal)) wake();
  }
  function wake() { if (!frame && seen) frame = requestAnimationFrame(tick); }
  const steer = (v) => { held = true; glide = 0; goal = clamp(v); show(goal); wake(); };

  slider.addEventListener("input", () => steer(slider.value / 100));
  root.addEventListener("pointermove", (event) => {
    if (event.pointerType === "touch" || !met || event.target === slider || event.buttons) return;
    steer((event.clientX / innerWidth - 0.24) / 0.52);
  }, { passive: true });
  addEventListener("scroll", wake, { passive: true });
  addEventListener("resize", wake, { passive: true });
  document.addEventListener("visibilitychange", wake);
  calm.addEventListener("change", wake);
  new IntersectionObserver(([entry], watch) => { if (entry.isIntersecting) { load(); watch.disconnect(); } }, { rootMargin: "120% 0px" }).observe(root);
  new IntersectionObserver(([entry]) => { seen = entry.isIntersecting; wake(); }).observe(root);
  goal = light = calm.matches ? 0.44 : 0;
  show(goal);
  root.classList.add("is-live");
})();
