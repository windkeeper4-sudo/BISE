/* Var3 ground: the bluff in section with the light station, painted in watercolour (tools hero/v3ground.py + cut3.py).
   The lamp follows the page's own lamp cycle (.is-lit). The surf shimmers in CSS.
   Chapter 1: the layers paint in once the hero is on screen: sand and gravel, its bedding, the springs, the runoff.
   Chapter 3: as you scroll, the old survey lines draw in, three slices of the edge fall away, the red edge mark follows,
   then the station rolls back from the edge in three legs (1993). On phones the same story plays once on the cover. */
(() => {
  const svgs = [...document.querySelectorAll('svg.v3-ground')]; if (!svgs.length) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (t) => Math.max(0, Math.min(1, t)), ease = (t) => { t = clamp(t); return t * t * (3 - 2 * t); };
  const page = svgs[0].dataset.page;
  const onceInView = (el, fn) => {
    if (!('IntersectionObserver' in window)) return fn();
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); fn(); } }, { threshold: .2 }); io.observe(el);
  };
  const play = (dur, step) => { const t0 = performance.now(); const tick = (now) => { const q = (now - t0) / dur; step(clamp(q)); if (q < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick); };

  if (page === 'ch1') svgs.forEach((s) => {
    const rects = [...s.querySelectorAll('.v3-clip')], plan = { sand: [.05, .4], bed: [.3, .3], spr: [.55, .3], run: [.75, .25] };
    const set = (q) => rects.forEach((r) => { const [d, len] = plan[r.dataset.k]; r.setAttribute(r.dataset.dir === 'h' ? 'height' : 'width', (ease((q - d) / len) * r.dataset.full).toFixed(1)); });
    if (reduce) return set(1);
    onceInView(s, () => play(3400, set));
  });

  if (page === 'ch3') {
    const state = (s, p) => {
      const sc = s.querySelector('.v3-sclip'); sc.setAttribute('width', (ease((p - .06) / .24) * sc.dataset.full).toFixed(1));
      let back = 0;
      s.querySelectorAll('.v3-chunk').forEach((c) => {
        const k = +c.dataset.k, q = ease((p - (.48 + (k - 1) * .07)) / .07), w = k === 1 ? 26 : 22;
        const box = c.querySelector('image'), cx = +box.getAttribute('x') + +box.getAttribute('width') / 2, cy = +box.getAttribute('y');
        c.setAttribute('transform', `translate(${(q * 34).toFixed(1)} ${(q * q * 140).toFixed(1)}) rotate(${(q * 24).toFixed(1)} ${cx} ${cy})`);
        c.style.opacity = (1 - q * q).toFixed(3); back += w * q;
      });
      s.querySelector('.v3-mark').setAttribute('transform', `translate(${(-back).toFixed(1)} 0)`);
      const legs = [.84, .89, .94].reduce((a, t) => a + ease((p - t) / .035), 0);
      s.querySelector('.v3-station').setAttribute('transform', `translate(${(-40 * legs).toFixed(1)} 0)`);
    };
    svgs.forEach((s) => {
      if (reduce) return state(s, .35);
      if (s.classList.contains('ph-ground')) { state(s, 0); onceInView(s, () => setTimeout(() => play(7000, (q) => state(s, q)), 600)); return; }
      const track = document.getElementById('ridgeTrack'), pinEl = s.closest('.parallax') && s.closest('.parallax').parentElement;
      if (!track || !pinEl) return state(s, .35);
      let queued = false;
      const paint = () => { queued = false; const pin = parseFloat(getComputedStyle(pinEl).top) || 0, run = Math.max(1, track.offsetHeight - pinEl.offsetHeight); state(s, clamp((pin - track.getBoundingClientRect().top) / run)); };
      const request = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
      addEventListener('scroll', request, { passive: true }); addEventListener('resize', request); paint();
    });
  }
})();
