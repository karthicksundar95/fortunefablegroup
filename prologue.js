/* The prologue: two halves of the logo meet, lock, and the visitor passes through the seam.
   Scroll moves a photographed film frame by frame. One small shader blends neighbouring
   frames and keeps the light, water and mist alive while the visitor stands still. */
(() => {
  const root = document.querySelector("[data-prologue]");
  const canvas = root?.querySelector("canvas");
  if (!root || !canvas) return;
  const params = new URLSearchParams(location.search);
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  if (calm.matches || navigator.connection?.saveData) return;
  const gl = canvas.getContext("webgl", { antialias: false, alpha: false, powerPreference: "high-performance" });
  if (!gl) return;

  // Two cuts of the same film. `lock` is the frame where the halves meet; `sun` and `water` follow the light and the shoreline.
  const FILMS = {
    wide: { path: "assets/film/wide/", count: 214, lock: 95, width: 1600, height: 900, light: [[0, 0.5, 0.56, 0.655], [45, 0.48, 0.57, 0.68], [95, 0.5, 0.578, 0.69], [155, 0.5, 0.58, 0.76], [213, 0.5, 0.52, 0.95]] },
    tall: { path: "assets/film/tall/", count: 2, lock: 1, cut: true, width: 1080, height: 1920, light: [[0, 0.503, 0.542, 0.585], [1, 0.5, 0.552, 0.63]] }
  };
  let film = FILMS[innerWidth / innerHeight < 0.8 ? "tall" : "wide"];

  const VERT = "attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}";
  const RAYS = innerWidth < 760 ? 12 : 22;             // samples per light shaft
  const FRAG = `
precision highp float;
varying vec2 v;
uniform sampler2D uA, uB;
uniform vec2 uRes, uCover, uShift, uSun;
uniform float uMix, uTime, uWater, uLive, uBeam, uFlash, uFlood, uZoom, uPush;
float hash(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float noise(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y); }
vec3 film(vec2 p){ p=clamp(p,.001,.999); return mix(texture2D(uA,p).rgb,texture2D(uB,p).rgb,uMix); }
void main(){
  vec2 p=(v-.5)*uCover*uZoom+.5+uShift; p.y=1.-p.y;
  p=uSun+(p-uSun)*uPush;                                       // film space, top left origin
  float depth=clamp((p.y-uWater)/(1.-uWater),0.,1.);
  float wet=smoothstep(0.,.05,depth)*uLive;
  // Water: ripples lengthen towards the visitor. Sky: the clouds creep.
  float ry=1./(depth*2.2+.12);
  float r=noise(vec2(p.x*22.*ry*.35,ry*26.-uTime*.55))-.5, r2=noise(vec2(p.x*60.,ry*60.+uTime*.9))-.5;
  vec2 q=p+wet*vec2(r*.012+r2*.004,r*.008)*(.35+depth);
  float sky=(1.-smoothstep(uWater-.35,uWater-.1,p.y))*uLive;
  q+=sky*.004*vec2(noise(p*3.+uTime*.06)-.5,noise(p*3.+9.-uTime*.05)-.5);
  vec3 c=film(q);
  // Light shafts gathered from the picture itself, so the stones really do cut them.
  vec2 d=(uSun-p)/${RAYS}.; float shaft=0., w=1., j=hash(gl_FragCoord.xy+fract(uTime)*61.);
  vec2 s=p+d*j;
  for(int i=0;i<${RAYS};i++){ float l=film(s).g; shaft+=smoothstep(.62,1.,l)*w; w*=${(0.95 ** (22 / RAYS)).toFixed(4)}; s+=d; }
  shaft/=${(RAYS * 0.59).toFixed(2)}; vec2 a=p-uSun; float ang=atan(a.y,a.x);
  float sweep=.55+.9*noise(vec2(ang*5.,uTime*.16))*noise(vec2(ang*13.+4.,uTime*.1+3.))*2.;
  float air=.6+.8*noise(p*vec2(3.,7.)+vec2(uTime*.07,uTime*.02));
  c=1.-(1.-min(c,1.))*(1.-clamp(shaft*uBeam*sweep*air*.3,0.,.8)*vec3(1.,.985,.94));
  // Mist lying along the waterline.
  float band=exp(-pow((p.y-uWater+.015)*13.,2.));
  float m=noise(vec2(p.x*4.-uTime*.05,p.y*13.))*noise(vec2(p.x*9.+uTime*.035,p.y*22.+5.));
  c+=band*m*.22*uLive*vec3(1.,.985,.95);
  float glow=exp(-length((p-uSun)*vec2(uRes.x/uRes.y,1.))*3.2);
  c+=uFlash*(glow*.9+.06);
  c*=1.-.32*smoothstep(.45,1.05,length((v-.5)*vec2(1.25,1.1)));
  c+=(hash(gl_FragCoord.xy+fract(uTime)*91.)-.5)*.028;
  float y=dot(c,vec3(.3,.59,.11)); c=mix(c,y*vec3(1.012,1.,.965),.75);
  c=mix(c,vec3(.9098,.8941,.8549),uFlood);
  gl_FragColor=vec4(c,1.);
}`;

  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = (a, b, v) => { const x = clamp((v - a) / (b - a)); return x * x * (3 - 2 * x); };
  const mix = (a, b, x) => a + (b - a) * x;
  const lines = [...root.querySelectorAll("[data-from]")];
  let quality = 1, now = null, px = 0, py = 0, tx = 0, ty = 0, frame = 0, seen = true, last = 0, slow = 0, count = 0, born = 0, flash = 0, met = null, still = 1, moving = false;
  let U, textures;

  /* Frames. Coarse steps load first, so scrolling works at once and sharpens as the rest arrive.
     Only the files stay in memory; pictures are decoded in a small window around the visitor. */
  const files = [], bitmaps = new Map(), pending = new Set();
  const name = (i) => `${film.path}${String(i).padStart(3, "0")}.webp`;
  let run = 0;
  function load() {
    const mine = ++run, order = [], known = new Set();
    for (const step of [16, 8, 4, 2, 1]) for (let i = 0; i < film.count; i += step) if (!known.has(i)) { known.add(i); order.push(i); }
    const next = async () => {
      while (order.length && mine === run) {
        const i = order.shift();
        try { const reply = await fetch(name(i)); if (reply.ok && mine === run) { files[i] = await reply.blob(); wake(); } } catch { /* a missing frame is bridged by its neighbours */ }
      }
    };
    for (let k = 0; k < 6; k++) next();
  }
  const nearest = (list, i, dir) => { for (let k = i; k >= 0 && k < film.count; k += dir) if (list(k)) return k; return -1; };
  function want(i) {
    if (!files[i] || bitmaps.has(i) || pending.has(i) || pending.size > 5) return;
    pending.add(i); const mine = run;
    createImageBitmap(files[i]).then((picture) => { if (mine === run) bitmaps.set(i, picture); else picture.close(); }, () => { files[i] = undefined; }).finally(() => { pending.delete(i); wake(); });
  }
  function around(at) {
    const i = Math.floor(at);
    for (const k of [nearest((n) => files[n], i, -1), nearest((n) => files[n], i + 1, 1), i + 2, i - 1, i + 3, i - 2, i + 4, i + 5]) if (k >= 0) want(k);
    if (bitmaps.size > 14) for (const [k, picture] of bitmaps) if (Math.abs(k - i) > 9 && bitmaps.size > 10) { picture.close(); bitmaps.delete(k); }
    let a = nearest((n) => bitmaps.has(n), i, -1), b = nearest((n) => bitmaps.has(n), i + 1, 1);
    if (a < 0) a = b; if (b < 0) b = a;
    return a < 0 ? null : { a, b, mix: a === b ? 0 : clamp((at - a) / (b - a)) };
  }

  function setup() {
    const program = gl.createProgram();
    for (const [type, source] of [[gl.VERTEX_SHADER, VERT], [gl.FRAGMENT_SHADER, FRAG]]) {
      const shader = gl.createShader(type);
      gl.shaderSource(shader, source); gl.compileShader(shader);
      if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(shader));
      gl.attachShader(program, shader);
    }
    gl.bindAttribLocation(program, 0, "a"); gl.linkProgram(program); gl.useProgram(program);
    U = new Proxy({}, { get: (c, k) => (c[k] ??= gl.getUniformLocation(program, k)) });
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    textures = [0, 1].map(() => {
      const texture = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, texture);
      for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
      return { texture, holds: -1 };
    });
  }
  function show(unit, i, keep) {
    let slot = textures.find((t) => t.holds === i);
    if (!slot) {
      slot = textures.find((t) => t.holds !== keep) ?? textures[unit];
      gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, slot.texture);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, bitmaps.get(i));
      slot.holds = i;
    }
    gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, slot.texture);
  }

  function size() {
    const ratio = Math.min(devicePixelRatio || 1, innerWidth < 760 ? 1.5 : 1.25) * quality;
    const w = Math.round(canvas.clientWidth * ratio), h = Math.round(canvas.clientHeight * ratio);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  }
  function progress() {
    if (params.has("p")) return Number(params.get("p"));
    const box = root.getBoundingClientRect();
    return clamp(-box.top / (box.height - innerHeight));
  }
  const LOCK = 0.55, GO = 0.66;
  // On phones the film is two pictures: the flash hides the cut, and the camera does the rest.
  const place = (p) => film.cut ? ease(LOCK - 0.03, LOCK + 0.01, p) : p < LOCK ? mix(0, film.lock, p / LOCK) : p < GO ? film.lock : mix(film.lock, film.count - 1, clamp((p - GO) / (0.965 - GO)));
  const along = (track, at) => {                       // [[frame, x, y], ...]
    let k = 0; while (k < track.length - 2 && at > track[k + 1][0]) k++;
    const [a, b] = [track[k], track[k + 1] ?? track[k]], x = clamp((at - a[0]) / ((b[0] - a[0]) || 1));
    return a.slice(1).map((v, n) => mix(v, b[n + 1], x));
  };

  function draw(p, time) {
    const near = place(p), rest = Math.round(near);
    // At rest the picture settles on one whole frame, so it is always sharp.
    still += ((moving ? 0 : 1) - still) * 0.08;
    const at = mix(near, rest, film.cut ? 0 : still), pair = around(at);
    if (!pair) return false;
    size();
    gl.viewport(0, 0, canvas.width, canvas.height);
    const screen = canvas.width / canvas.height, shape = film.width / film.height;
    show(0, pair.a, pair.b); show(1, pair.b, pair.a);
    gl.uniform1i(U.uA, 0); gl.uniform1i(U.uB, 1); gl.uniform1f(U.uMix, pair.mix);
    const fly = ease(GO + 0.05, 0.86, p), [sx, sy, water] = along(film.light, at);
    const jolt = flash * flash * 0.006;
    gl.uniform2f(U.uRes, canvas.width, canvas.height);
    gl.uniform2f(U.uCover, Math.min(1, screen / shape), Math.min(1, shape / screen));
    const push = film.cut ? Math.pow(ease(GO, 1, p), 2) : 0, lean = film.cut ? 0.06 * ease(0, LOCK, p) : 0;
    gl.uniform1f(U.uZoom, 0.965 - 0.01 * Math.sin(time * 0.16) * (1 - fly));
    gl.uniform1f(U.uPush, (1 - lean) * mix(1, 0.05, push));
    gl.uniform2f(U.uShift, px * 0.009 + Math.sin(time * 71) * jolt, -py * 0.007 + Math.sin(time * 57) * jolt);
    gl.uniform2f(U.uSun, sx, sy);
    gl.uniform1f(U.uWater, water);
    gl.uniform1f(U.uTime, time % 1000);
    gl.uniform1f(U.uLive, 1 - fly);
    gl.uniform1f(U.uBeam, (0.75 + 0.25 * Math.sin(time * 0.5)) * mix(1, 0.35, fly) * ease(0, 2.6, time - born));
    gl.uniform1f(U.uFlash, flash);
    gl.uniform1f(U.uFlood, ease(0.88, 0.985, p));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    return true;
  }

  function copy(p) {
    for (const line of lines) {
      const a = Number(line.dataset.from), b = Number(line.dataset.to);
      const on = (a <= 0 ? 1 : ease(a, a + 0.05, p)) * (1 - ease(b - 0.05, b, p));
      line.style.opacity = on.toFixed(3);
      line.style.transform = `translate3d(0,${((1 - on) * (p < (a + b) / 2 ? 26 : -26)).toFixed(1)}px,0)`;
      line.style.visibility = on < 0.01 ? "hidden" : "visible";
    }
  }

  let shown = false;
  function tick(ms) {
    frame = 0;
    const target = progress();
    if (now === null || params.has("p")) now = target;
    now += (target - now) * 0.09;
    if (Math.abs(target - now) < 0.0004) now = target;
    moving = Math.abs(target - now) > 0.002;
    px += (tx - px) * 0.04; py += (ty - py) * 0.04;
    // The moment the halves meet: one flash of light, one jolt, one low note.
    const locked = now >= LOCK - 0.004;
    if (met === false && locked) { flash = 1; thud(); }
    met = locked; flash *= 0.95; if (flash < 0.004) flash = 0;
    born ||= ms / 1000;
    if (draw(now, ms / 1000) && !shown) { shown = true; canvas.style.transition = "opacity 900ms ease"; canvas.style.opacity = "1"; }
    copy(now);
    hear(now);
    // Step the resolution down on slow graphics rather than dropping frames.
    const dt = ms - last; last = ms;
    if (dt < 200 && ++count > 20) { slow = slow * 0.9 + dt * 0.1; if (slow > 27 && quality > 0.5) { quality *= 0.82; slow = 16; count = 0; } }
    if (seen && !document.hidden) frame = requestAnimationFrame(tick);
  }
  const wake = () => { if (textures && !frame && seen) { last = performance.now(); frame = requestAnimationFrame(tick); } };

  // Optional sound, made in the browser: wind and a low chord that opens with the seam.
  const soundButton = root.querySelector("[data-sound]");
  let audio = null;
  function listen() {
    const ctx = new AudioContext(), out = ctx.createGain(), wind = ctx.createBufferSource(), air = ctx.createBiquadFilter(), windGain = ctx.createGain(), chord = ctx.createGain();
    const noise = ctx.createBuffer(1, ctx.sampleRate * 6, ctx.sampleRate), data = noise.getChannelData(0);
    let brown = 0;
    for (let i = 0; i < data.length; i++) { brown = (brown + (Math.random() * 2 - 1) * 0.02) / 1.02; data[i] = brown * 3.2; }
    const fade = ctx.sampleRate;                         // hide the loop point
    for (let i = 0; i < fade; i++) data[i] = data[i] * (i / fade) + data[data.length - fade + i] * (1 - i / fade);
    wind.buffer = noise; wind.loop = true; wind.loopEnd = 5;
    air.type = "bandpass"; air.frequency.value = 320; air.Q.value = 0.6; windGain.gain.value = 0.5;
    const gust = ctx.createOscillator(), gustDepth = ctx.createGain();
    gust.frequency.value = 0.07; gustDepth.gain.value = 150; gust.connect(gustDepth).connect(air.frequency); gust.start();
    wind.connect(air).connect(windGain).connect(out); wind.start();
    chord.gain.value = 0;
    [[73.42, 0.5], [110, 0.3], [146.83, 0.18], [220.4, 0.07], [293.2, 0.04]].forEach(([hz, level]) => {
      const tone = ctx.createOscillator(), gain = ctx.createGain();
      tone.frequency.value = hz; gain.gain.value = level; tone.connect(gain).connect(chord); tone.start();
    });
    chord.connect(out); out.gain.value = 0; out.connect(ctx.destination);
    return { ctx, out, chord, air };
  }
  let sound = false;
  function hear(p) {
    if (!audio) return;
    const t = audio.ctx.currentTime;
    audio.out.gain.setTargetAtTime(sound && seen && !document.hidden ? 0.5 * (1 - ease(0.94, 1, p)) : 0, t, 0.5);
    audio.chord.gain.setTargetAtTime(0.08 + 0.42 * ease(0.25, 0.75, p), t, 0.4);
  }
  function thud() {
    if (!audio || !sound) return;
    const { ctx, out } = audio, t = ctx.currentTime, tone = ctx.createOscillator(), gain = ctx.createGain();
    tone.frequency.setValueAtTime(82, t); tone.frequency.exponentialRampToValueAtTime(31, t + 0.9);
    gain.gain.setValueAtTime(0.0001, t); gain.gain.exponentialRampToValueAtTime(1.1, t + 0.02); gain.gain.exponentialRampToValueAtTime(0.0001, t + 2.4);
    tone.connect(gain).connect(out); tone.start(t); tone.stop(t + 2.5);
  }
  soundButton?.addEventListener("click", () => {
    sound = !sound;
    audio ??= listen();
    audio.ctx.resume();
    hear(now ?? 0);
    soundButton.setAttribute("aria-pressed", String(sound));
    soundButton.textContent = sound ? "Sound on" : "Sound off";
  });
  document.addEventListener("visibilitychange", () => hear(now ?? 0));

  // The still is already on screen, so the film waits until the page is ready.
  function start() {
    try { setup(); } catch (error) { console.warn("Prologue falls back to the still image:", error.message); root.classList.remove("is-live"); return; }
    canvas.style.opacity = "0";
    new IntersectionObserver(([entry]) => { seen = entry.isIntersecting; hear(now ?? 0); if (seen) wake(); }).observe(root);
    document.addEventListener("visibilitychange", wake);
    addEventListener("pointermove", (event) => { if (event.pointerType === "touch") return; tx = event.clientX / innerWidth * 2 - 1; ty = event.clientY / innerHeight * 2 - 1; }, { passive: true });
    addEventListener("resize", () => {
      const fit = FILMS[innerWidth / innerHeight < 0.8 ? "tall" : "wide"];
      if (fit !== film) { film = fit; files.length = 0; for (const picture of bitmaps.values()) picture.close(); bitmaps.clear(); for (const t of textures) t.holds = -1; load(); }
      wake();
    }, { passive: true });
    canvas.addEventListener("webglcontextlost", (event) => { event.preventDefault(); root.classList.remove("is-live"); seen = false; });
    calm.addEventListener("change", () => location.reload());
    load();
    wake();
  }

  root.classList.add("is-live");                       // reserve the scroll length at once: nothing shifts later
  copy(progress());
  const later = window.requestIdleCallback ?? ((run) => setTimeout(run, 200));
  const begin = () => later(start, { timeout: 1500 });
  if (document.readyState === "complete") begin(); else addEventListener("load", begin, { once: true });
})();
