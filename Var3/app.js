/* The Moving Bluff · Chapter 3 · Var3 (Variant Fd / Fdm)
   Motion follows the Footnote demo's own script (instalanding.ai), no libraries:
   1. marks split one per word, then draw on in reading order as they come into view (240–720 ms by length,
      hurried when a queue builds, the pen-rest blob last);
   2. the five sun discs drift down at 1 − 1/(1 + i/2) of the scroll;
   3. the bluff strata sink at 1 − 1/(1 + x) of the track (hold 20 %, rest 15 %) while the survey notes
      pencil in line by line beside the lighthouse; the lamp keeps its own time (see lampCycle), not the scroll's;
   4. the closing sea settles nearest-first as it arrives, the moon clears the far swell, swells roll forever.
   Bd's own rules kept: the rate strokes draw once, 3.2 last; the stepper crossfades in 200 ms.
   Phone: one screen per swipe; each screen plays its moment when it lands. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const phoneMQ = matchMedia('(max-width: 760px)');

  /* ---------- 1a. split marks into one mark per word (only the last keeps the pen blob) ---------- */
  for (const m of $$('mark[data-split]')) {
    const words = m.textContent.split(/\s+/).filter(Boolean);
    if (words.length < 2) continue;
    const frag = document.createDocumentFragment();
    words.forEach((w, i) => { const s = document.createElement('mark'); s.className = 'w' + (i === words.length - 1 ? ' last' : ''); s.textContent = w; frag.append(s, document.createTextNode(' ')); });
    frag.lastChild.remove(); m.replaceChildren(frag);
  }

  /* ---------- ridges (bluff strata), drawn the way the demo's ridgeline paths are ---------- */
  for (const el of $$('[data-ridge]')) {
    const [base, amp, s0] = el.dataset.ridge.split(',').map(Number);
    let seed = s0 * 7919 % 2147483647 || 1; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    let d = `M0 400 L0 ${base}`, px = 0, py = base;
    for (let x = 55.4; x <= 1441; x += 55.4) { const y = base + (rnd() - .5) * amp, mx = px + 27.7; d += ` C${mx.toFixed(1)} ${py.toFixed(1)} ${mx.toFixed(1)} ${y.toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)}`; px = x; py = y; }
    // painted in watercolour from this same path (tools: v3paint.py); the art keeps its outline
    el.innerHTML = `<svg viewBox="0 0 1440 400" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><image href="art/ridge-${base}-${amp}-${s0}.webp" x="0" y="0" width="1440" height="400" preserveAspectRatio="none"/></svg>`;
  }

  /* ---------- swells: each drawn twice its width so it rolls one period without a seam ---------- */
  for (const el of $$('[data-swell]')) {
    const [amp, len, ph] = el.dataset.swell.split(',').map(Number);
    const n = Math.max(1, Math.round(1440 / (2 * Math.PI * len))), k = Math.max(1, Math.round(n * .37) || 1), pts = [];
    for (let x = 0; x <= 2880; x += 12) { const y = 6 + amp * (.5 + .5 * Math.sin(2 * Math.PI * n * x / 1440 + ph)) * (.7 + .3 * Math.sin(2 * Math.PI * k * x / 1440 + ph * 2)); pts.push(`${x},${y.toFixed(1)}`); }
    const line = 'M' + pts.join(' L');
    el.innerHTML = `<svg viewBox="0 0 2880 200" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><path d="${line} L2880,200 L0,200 Z"/><path class="crest" d="${line}"/></svg>`;
  }
  for (const g of $$('svg.glint')) {
    let seed = 3; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647; let s = '';
    for (let i = 0; i < 22; i++) { const w = 10 + i * 2.6 + rnd() * 10, y = 4 + i * 9.05; s += `<rect class="g${i % 3}" style="--i:${i};--rt:${(7 + rnd() * 4).toFixed(2)}s" x="${(100 - w / 2 + (rnd() - .5) * 14).toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${(1.6 + i * .1).toFixed(1)}" rx="2"/>`; }
    g.innerHTML = s;
  }

  /* ---------- distance ruler (1.75 px per foot) ---------- */
  const ruler = (mobile) => {
    const o = mobile ? 30 : 0, H = mobile ? 300 : 214, g = 112 + o, id = mobile ? 'm' : 'd';
    const hatch = []; for (let x = 82; x < 552; x += 7) hatch.push(`M${x} ${g + 40}L${x + 40} ${g}`);
    const lostText = mobile ? 'NEARLY 250 FT LOST' : 'NEARLY 250 FT LOST TO EROSION', lostW = mobile ? 210 : 290, lostX = 122 + (430 - lostW) / 2 + 30, s0 = mobile ? 32 : 28, s1 = mobile ? 56 : 50;
    return `<svg viewBox="-8 0 576 ${H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
<defs><clipPath id="v4l-${id}"><rect x="122" y="${g}" width="430" height="40"/></clipPath></defs>
<rect x="0" y="${g}" width="122" height="40" fill="#e6e4d9"/>
<g clip-path="url(#v4l-${id})"><rect x="122" y="${g}" width="430" height="40" fill="#fffdf6"/><path d="${hatch.join('')}" stroke="#100f0f" stroke-opacity=".32" stroke-width="1.3" fill="none"/></g>
<rect x="122" y="${g}" width="430" height="40" fill="none" stroke="#100f0f" stroke-width="1.2"/>
<path d="M0 ${g}H122" stroke="#100f0f" stroke-width="3"/><path d="M552 ${g - 46}V${g + 40}" stroke="#100f0f" stroke-width="1.6"/>
<path d="M162 ${g}V${g + 58}" stroke="#5f7055" stroke-width="2.5"/><path d="M122 ${g - 46}V${g + 40}" stroke="#9a6a12" stroke-width="3.5"/>
<g fill="#fffdf6" stroke="#100f0f" stroke-width="1.4" stroke-linejoin="round"><path d="M15 ${g}L18 ${g - 44}H31L34 ${g}Z"/><rect x="16.5" y="${g - 55}" width="16" height="11"/><path d="M13 ${g - 55}L24.5 ${g - 65}L36 ${g - 55}Z"/></g>
<rect x="${lostX}" y="${g + 9}" width="${lostW}" height="22" fill="#fffdf6"/><text class="r-lost" x="${lostX + lostW / 2}" y="${g + 24}" text-anchor="middle">${lostText}</text>
<text class="r-num" x="546" y="${s0}" text-anchor="end" fill="#100f0f">300+ ft</text><text class="r-sub" x="546" y="${s1}" text-anchor="end">1875, as built</text>
<text class="r-num" x="130" y="${s0}" fill="#9a6a12">55 ft</text><text class="r-sub" x="130" y="${s1}">The 1990s</text>
<text class="r-num" x="170" y="${g + (mobile ? 84 : 74)}" fill="#5f7055">75–80 ft</text><text class="r-sub" x="170" y="${g + (mobile ? 106 : 94)}">1983</text>
<g stroke="#100f0f" stroke-width="1.4"><path d="M377 ${H - 12}H552M377 ${H - 17}V${H - 7}M552 ${H - 17}V${H - 7}"/></g>
<text class="r-sub" x="369" y="${H - 7}" text-anchor="end">100 ft</text><text class="r-sub" x="0" y="${H - 7}">Drawn to scale</text></svg>`;
  };
  $$('[data-ruler]').forEach((el) => { el.innerHTML = ruler(el.dataset.ruler === 'mobile'); });

  /* ---------- site-plan stepper (crossfade 200 ms; tabs don't move) ---------- */
  const SHEET = 'https://www.loc.gov/item/ri0392/', KEY = 'Thin lines below the bluff are earlier edges, labeled with their year.';
  const PLANS = [
    { label: '1875', img: '../images/plan-1875.jpg', desc: 'The light station as built. The wagon road runs between the lighthouse and the top of the bluff.', kh: 'Also on this plan', key: 'Lighthouse (built 1875), fog signal house, shed, picket fence, flag pole, privy.', note: KEY },
    { label: '1909', img: '../images/plan-1909.jpg', desc: 'Radio towers and a wireless telegraph station have joined the light. A thin line below the bluff marks where the edge was in 1873.', kh: 'Also on this plan', key: 'Oil house (c. 1890), siren house, wireless telegraph station (1903), radio tower, weather signal tower.', note: KEY },
    { label: '1950', img: '../images/plan-1950.jpg', desc: 'The Army planned a radio station here in 1945. Thin lines mark the 1873 and 1909 edges, out beyond the bluff of 1950.', kh: 'Also on this plan', key: 'Garage (1939), Army radio station (proposed 1945), radio tower, power house, transmitter.', note: KEY },
    { label: '1988', img: '../images/plan-1988.jpg', desc: 'A chain-link fence guards the edge, with the 1873, 1909 and 1950 edges marked beyond it. Five years later, the lighthouse was moved.', kh: 'Also on this plan', key: 'Radio tower and engine house (both abandoned), garage, lightkeeper’s residence, chain-link fence.', note: KEY },
    { label: 'All edges', img: '../images/plan-all.jpg', all: true, desc: 'The 1988 plan marks every earlier edge: 1873, 1909 and 1950. Between 1875 and 1988 the bluff lost about 262 feet, measured at the property’s southwest corner.', kh: 'Reading the lines', key: 'Lines labeled 1873, 1909 and 1950 run below the 1988 bluff, nearest first: 1950, then 1909, then 1873.', note: 'Source for 262 feet: National Park Service, 1988, in the BISE Long-term Resilience Plan, Table 3.' },
  ];
  PLANS.forEach((p) => { const i = new Image(); i.src = p.img; });
  let uid = 0;
  for (const root of $$('[data-stepper]')) {
    const n = ++uid;
    root.innerHTML = `<div class="st-tabs" role="tablist" aria-label="Survey year">${PLANS.map((p, i) => `<button type="button" role="tab" class="st-tab" id="v4s${n}-t${i}" aria-controls="v4s${n}-p" aria-selected="${i === 0}" tabindex="${i === 0 ? 0 : -1}">${p.label}</button>`).join('')}</div>
      <div class="st-body" id="v4s${n}-p" role="tabpanel" aria-labelledby="v4s${n}-t0"><div class="st-plan"><img alt="" src="${PLANS[0].img}" style="opacity:1"><img alt="" style="opacity:0"></div>
      <div class="st-panel"><p class="st-label">Survey</p><p class="st-year"></p><p class="st-desc"></p><div class="st-key"><p class="st-label"></p><p></p></div><p class="st-note"></p><a class="st-link" href="${SHEET}" target="_blank" rel="noopener">View the original drawing sheet →</a></div></div>`;
    const tabs = $$('.st-tab', root), panel = $('.st-body', root), imgs = $$('.st-plan img', root);
    const f = { y: $('.st-year', root), d: $('.st-desc', root), kh: $('.st-key .st-label', root), k: $('.st-key p:last-child', root), n: $('.st-note', root) };
    let front = 0, cur = -1;
    const fill = (p) => { f.y.textContent = p.label; f.y.classList.toggle('is-long', p.label.length > 4); f.d.textContent = p.desc; f.kh.textContent = p.kh; f.k.textContent = p.key; f.n.textContent = p.note; imgs[front].alt = `HAER site plan, ${p.all ? '1988 plan with every earlier edge marked' : 'light station in ' + p.label}.`; };
    const select = (i, focus) => {
      if (i === cur) return; const p = PLANS[i];
      tabs.forEach((t, j) => { t.setAttribute('aria-selected', j === i); t.tabIndex = j === i ? 0 : -1; });
      panel.setAttribute('aria-labelledby', tabs[i].id); if (focus) tabs[i].focus();
      if (cur === -1) { cur = i; fill(p); return; }
      const back = 1 - front; imgs[back].src = p.img; imgs[back].alt = ''; imgs[back].style.opacity = 1; imgs[front].style.opacity = 0; imgs[front].alt = ''; front = back;
      root.classList.add('is-swapping'); setTimeout(() => { fill(p); root.classList.remove('is-swapping'); }, 200); cur = i;
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(i));
      t.addEventListener('keydown', (e) => { const k = e.key; if (!['ArrowRight', 'ArrowLeft', 'Home', 'End'].includes(k)) return; e.preventDefault(); e.stopPropagation(); select(k === 'Home' ? 0 : k === 'End' ? tabs.length - 1 : (i + (k === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length, true); });
    });
    select(0);
  }

  /* ---------- 1b. the pen: one steady hand, drawing marks in reading order as they come into view ----------
     Speed is set by length on screen, not character count, so a short "55" and a long phrase move at the same pace.
     A split phrase is one continuous stroke across its words. Marks that scroll away before their turn finish at once,
     so the pen never lags behind the reader. Marks in the survey notes are drawn by the notes themselves. */
  const pen = (() => {
    if (reduce || !('IntersectionObserver' in window)) return { add() {} };
    document.documentElement.classList.add('hl-anim');
    const ph = phoneMQ.matches; // the phone pen moves quicker: one screen at a time, nothing to wait for
    const SPEED = ph ? .8 : .45, GAP = ph ? 90 : 160, MIN = ph ? 260 : 340, MAX = ph ? 560 : 900; // px per ms; pause between separate marks
    const queue = []; let busy = false;
    const strokes = (m) => (m.matches('mark[data-split]') ? $$('mark.w', m) : [m]);
    const inView = (el) => { const r = el.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth; };
    const next = () => {
      const m = queue.shift(); if (!m) { busy = false; return; }
      busy = true;
      const parts = strokes(m), widths = parts.map((p) => p.getBoundingClientRect().width || 40), total = widths.reduce((a, b) => a + b, 0);
      if (!inView(m)) { parts.forEach((p) => { p.style.setProperty('--dur', '0ms'); p.classList.add('is-drawn'); }); return next(); }
      const busyFactor = queue.length > 3 ? 1.35 : 1;
      const dur = Math.max(MIN, Math.min(MAX, total / SPEED)) / busyFactor;
      let t = 0;
      parts.forEach((p, i) => {
        const d = dur * widths[i] / total, ease = parts.length === 1 ? 'cubic-bezier(.55,.06,.3,1)' : i === 0 ? 'cubic-bezier(.5,0,1,1)' : i === parts.length - 1 ? 'cubic-bezier(0,0,.3,1)' : 'linear';
        setTimeout(() => { p.style.setProperty('--dur', Math.round(d) + 'ms'); p.style.setProperty('--pen', ease); p.classList.add('is-drawn'); }, t);
        t += d;
      });
      setTimeout(next, dur + GAP / busyFactor);
    };
    const add = (m) => {
      if (m._q || strokes(m).every((p) => p.classList.contains('is-drawn'))) return; m._q = true;
      queue.push(m); queue.sort((a, b) => (a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1));
      if (!busy) { busy = true; setTimeout(next, 60); }
    };
    const top = $$('mark').filter((m) => !m.parentElement.closest('mark') && !m.closest('.ln'));
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { add(e.target); io.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px', threshold: .9 });
    const go = () => top.forEach((m) => io.observe(m));
    if (document.fonts && document.fonts.ready) Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 600))]).then(go); else go();
    return { add };
  })();
  // a survey-note line draws its mark once the line has pencilled itself in
  const lineOn = (l) => { if (l.classList.contains('on')) return; l.classList.add('on'); clearTimeout(l._t); l._t = setTimeout(() => $$('mark', l).filter((m) => !m.parentElement.closest('mark')).forEach(pen.add), 300); };
  /* survey-note lines: the ruled line is always there; only the ink wipes in */
  $$('.note-sheet .ln').forEach((l) => { const ink = document.createElement('span'); ink.className = 'ln__ink'; ink.append(...l.childNodes); l.append(ink); });

  /* ---------- the lamp: lights by itself a few seconds after the hero appears, sweeps, goes dark,
     then flashes again at loose intervals for as long as the hero stays on screen ---------- */
  const lampCycle = (host) => {
    let t = 0, active = false, first = true, wanted = false;
    const rand = (a, b) => a + Math.random() * (b - a);
    const set = (on) => host.classList.toggle('is-lit', on);
    const on = () => { set(true); t = setTimeout(off, first ? 10000 : rand(6000, 10000)); first = false; }; // first time: one full pass of the sweep
    const off = () => { set(false); t = setTimeout(on, rand(8000, 18000)); };
    const run = (delay) => { if (active) return; active = true; clearTimeout(t); t = setTimeout(on, delay); };
    const halt = () => { active = false; clearTimeout(t); set(false); };
    const sync = () => (wanted && !document.hidden ? run(first ? 3000 : rand(2500, 5500)) : halt()); // dark while the tab is hidden
    document.addEventListener('visibilitychange', sync);
    return { show(v) { wanted = v; sync(); } };
  };

  /* ---------- 2. the hero sun: discs drift at 1 − 1/(1 + i/2) of the scroll ---------- */
  (() => {
    const sun = $('.hero .hero-sun'); if (!sun || reduce) return;
    const discs = [...sun.children].map((el, i) => ({ el, rate: 1 - 1 / (1 + i / 2) }));
    const DROOP = .6; let queued = false, limit = 0, held = 0;
    const measure = () => { const hero = sun.closest('.hero'), pinEl = sun.closest('.hero-pin'); limit = hero ? hero.offsetTop + hero.offsetHeight : Infinity; held = hero && pinEl ? hero.offsetHeight - pinEl.offsetHeight : 0; };
    const paint = () => { queued = false; const y = Math.min(pageYOffset, limit), q = Math.max(0, Math.min(1, (y / Math.max(1, held) - .52) / .38)), s = q * q * (3 - 2 * q) * held * .35 + Math.max(0, y - held); /* still while the note writes; sets with the bands; drifts as it leaves */ discs.forEach((d) => { d.el.style.transform = `translate3d(0,${(d.rate * s * DROOP).toFixed(2)}px,0)`; }); };
    const request = () => { if (queued || pageYOffset > limit + 50) return; queued = true; requestAnimationFrame(paint); };
    addEventListener('scroll', request, { passive: true }); addEventListener('resize', () => { measure(); request(); }); measure(); paint();
  })();

  /* ---------- 3. the strata sink; the notes pencil in (the lamp runs on its own clock) ---------- */
  (() => {
    const box = $('#ridge'); if (!box || reduce) return;
    const layers = $$('.parallax__layer', box).map((el, i) => ({ el, rate: 1 - 1 / (1 + (6 - i) / 2) }));
    // order: the note writes itself in while the scene holds still, then the bands sink, then the whole scene scrolls away
    const WRITE_END = .36, PENCIL = .41, SINK0 = .52, SINK1 = .9, DEPTH = .3, EXIT = .25, track = $('#ridgeTrack'), term = $('#term'), lines = term ? $$('.ln', term) : [];
    let onScreen = true, queued = false, shownWas = -1;
    const lamp = lampCycle(box);
    if ('IntersectionObserver' in window) new IntersectionObserver((es) => { onScreen = es[0].isIntersecting; lamp.show(es[0].isIntersecting && es[0].intersectionRatio > .25); if (onScreen) request(); }, { rootMargin: '120px', threshold: [0, .25, .5] }).observe(box);
    else lamp.show(true);
    box.classList.add('is-live');
    const log = (p) => {
      if (!term) return; const n = lines.length; let shown = 0;
      for (let j = 0; j < n - 1; j++) if (p >= .08 + j * (WRITE_END - .08) / (n - 2)) shown = j + 1;
      if (p >= PENCIL) shown = n;
      if (shown === shownWas) return; shownWas = shown;
      lines.forEach((l, i) => { if (i < shown) lineOn(l); else { l.classList.remove('on'); clearTimeout(l._t); } });
    };
    const paint = () => {
      queued = false;
      const pinEl = box.parentElement, pin = parseFloat(getComputedStyle(pinEl).top) || 0, run = Math.max(1, track.offsetHeight - pinEl.offsetHeight), top = track.getBoundingClientRect().top;
      const s = pin - top, p = Math.max(0, Math.min(1, s / run)), out = Math.max(0, s - run), h = layers[0].el.offsetHeight;
      // nothing moves while the note is written; then the bands sink behind the ground, still held, then the scene leaves
      const q = Math.max(0, Math.min(1, (p - SINK0) / (SINK1 - SINK0))), e = q * q * (3 - 2 * q);
      layers.forEach((l) => { l.el.style.transform = `translate3d(0,${(l.rate * (e * h * DEPTH + out * EXIT)).toFixed(2)}px,0)`; });
      box.style.setProperty('--sink', e.toFixed(3));
      if (term) term.classList.toggle('is-open', p > .015); /* the card is taped on as soon as you start scrolling */
      log(p);
    };
    const request = () => { if (queued || !onScreen) return; queued = true; requestAnimationFrame(paint); };
    addEventListener('scroll', request, { passive: true }); addEventListener('resize', request); paint();
  })();

  if (reduce) document.documentElement.classList.remove('hl-anim');

  /* ---------- rate strokes: draw once when first in view ---------- */
  $$('[data-bars] li').forEach((li) => { const st = $('.stroke', li); if (st && st.style.getPropertyValue('--d')) li.style.setProperty('--d', st.style.getPropertyValue('--d')); });
  for (const list of $$('.desk [data-bars]')) {
    if (!('IntersectionObserver' in window)) { list.classList.add('is-in'); continue; }
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { list.classList.add('is-in'); io.disconnect(); } }, { threshold: .4 }); io.observe(list);
  }

  /* ---------- 4. the close: the sea settles nearest-first, the moon clears the far swell ---------- */
  const settle = (sec, p) => {
    const e = 1 - (1 - p) * (1 - p);
    $$('[data-depth]', sec).forEach((l) => { l.style.transform = `translate3d(0,${((1 - e) * parseFloat(l.dataset.depth)).toFixed(1)}px,0)`; });
    const moon = $('.moon', sec); if (moon) moon.style.transform = `translate3d(0,${((1 - e) * 170).toFixed(1)}px,0)`;
  };
  (() => {
    const sec = $('#next'); if (!sec || reduce) return;
    let queued = false;
    const paint = () => { queued = false; const r = sec.getBoundingClientRect(), vh = innerHeight; if (r.bottom < 0 || r.top > vh) return; settle(sec, Math.max(0, Math.min(1, (vh - r.top) / (vh * .85)))); };
    const request = () => { if (queued) return; queued = true; requestAnimationFrame(paint); };
    addEventListener('scroll', request, { passive: true }); addEventListener('resize', request); paint();
  })();

  /* =================== PHONE: horizontal swipe =================== */
  const track = $('.ph-track');
  if (track) {
    const screens = $$('.screen', track), total = screens.length;
    const nameEl = $('.ph-name'), countEl = $('.ph-count'), bar = $('.ph-progress span'), [prev, next] = $$('.ph-arrow');
    const menuBtn = $('.ph-where'), menu = $('#ph-menu'), list = $('.ph-menu-list');
    if (!reduce) track.classList.add('is-live');
    let idx = -1;
    const tween = (sec, ms) => { const t0 = performance.now(); const f = (t) => { const p = Math.min(1, (t - t0) / ms); settle(sec, p); if (p < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
    screens.forEach((s, i) => {
      s.setAttribute('aria-roledescription', 'section'); s.setAttribute('aria-label', `Section ${i + 1} of ${total}, ${s.dataset.name}`);
      const more = document.createElement('p'); more.className = 'more-below'; more.setAttribute('aria-hidden', 'true'); more.textContent = 'More below ↓'; s.appendChild(more);
      const check = () => { const over = s.scrollHeight - s.clientHeight > 8; more.style.display = over ? '' : 'none'; more.style.opacity = s.scrollTop + s.clientHeight >= s.scrollHeight - 24 ? 0 : 1; };
      s.addEventListener('scroll', check, { passive: true }); if ('ResizeObserver' in window) new ResizeObserver(check).observe(s);
      if (!reduce) { $$('.sea', s).forEach((sea) => settle(sea, 0)); }
    });
    // the sections list: one entry per section of the page, each opening at its first screen
    const GROUPS = (track.dataset.groups ? JSON.parse(track.dataset.groups) : [['0', 'Cover', 'cover'], ['I', 'The Numbers', 'headline numbers'], ['II', 'Measured Retreat', 'measured retreat'], ['III', 'The Edge', 'survey by survey'], ['IV', 'Later Studies', 'later studies'], ['§', 'Sources', 'bibliography']])
      .map(([n, t, from]) => ({ n, t, at: screens.findIndex((s) => s.dataset.name === from) })).filter((g) => g.at >= 0);
    const groupBtns = GROUPS.map((g) => {
      const b = document.createElement('button'); b.type = 'button'; if (g.n === '§') b.className = 'pm-src'; else b.setAttribute('aria-label', `Section ${g.n}, ${g.t}`);
      b.innerHTML = `<span class="pm-n" aria-hidden="true">${g.n}</span><span class="pm-t">${g.t}</span>`;
      b.addEventListener('click', () => { go(g.at); toggleMenu(false); }); list.append(b); return b;
    });
    const toggleMenu = (open) => { menu.hidden = !open; menuBtn.setAttribute('aria-expanded', String(open)); };
    menuBtn.addEventListener('click', (e) => { e.stopPropagation(); toggleMenu(menu.hidden); });
    // tapping anywhere else closes the sections list; opening the chapter menu closes it too
    document.addEventListener('click', (e) => { if (!menu.hidden && !menu.contains(e.target)) toggleMenu(false); });
    // in the chapter menu on phone, Chapter 3 goes to the cover and Sources to the bibliography section
    const cm = $('#cmenu');
    if (cm) cm.addEventListener('click', (e) => {
      const a = phoneMQ.matches && e.target.closest('.cm-list a'); if (!a) return;
      const h = a.getAttribute('href'), to = h === '#top' ? 0 : h === '#sources' ? screens.findIndex((s) => s.dataset.name === 'bibliography') : -1;
      if (to >= 0) { e.preventDefault(); go(to); }
    });
    const arrive = (s) => {
      // the cover: strata rise into place; the lamp keeps its own time while the cover is showing
      if (s.classList.contains('s-cover') && !reduce) { const b = $('.ph-bluff', s); b.classList.add('is-live'); (b._lamp ||= lampCycle(b)).show(phoneMQ.matches); }
      // notes pencil in line by line
      const lines = $$('.note-sheet--ph .ln', s);
      if (lines.length) { const host = $('.note-sheet--ph', s); if (!reduce) { host.closest('.screen').classList.add('is-live'); lines.forEach((l) => { l.classList.remove('on'); clearTimeout(l._t); }); lines.forEach((l, i) => setTimeout(() => lineOn(l), 150 + i * 360)); } }
      $$('[data-bars]', s).forEach((b) => b.classList.add('is-in'));
      if (s.classList.contains('s-sea') && !reduce) tween($('.sea', s), 1400);
    };
    // a screen plays its moment once the swipe has landed, not while it is still sliding in
    let arriveT = 0, arrived = -1;
    const settleArrive = () => { clearTimeout(arriveT); arriveT = setTimeout(() => { if (idx !== arrived) { arrived = idx; arrive(screens[idx]); } }, 180); };
    const show = (i) => {
      if (i === idx) return; idx = i; arrived = -1;
      nameEl.textContent = `${track.dataset.chapter || 'Chapter 3'} · ${screens[i].dataset.name}`; countEl.textContent = `section ${i + 1} of ${total}`;
      bar.style.width = `${((i + 1) / total) * 100}%`; prev.disabled = i === 0; next.disabled = i === total - 1;
      const pb = $('.ph-bluff'); if (pb && pb._lamp && !screens[i].classList.contains('s-cover')) pb._lamp.show(false);
      screens.forEach((el, j) => { el.toggleAttribute('inert', j !== i); el.classList.toggle('is-active', j === i); });
      let cur = -1; GROUPS.forEach((g, k) => { if (i >= g.at) cur = k; });
      if (i === screens.length - 1) cur = -1; // the next-chapter screen sits outside the sections
      groupBtns.forEach((b, k) => b.setAttribute('aria-current', k === cur));
      settleArrive();
    };
    const go = (i) => { i = Math.max(0, Math.min(total - 1, i)); track.scrollTo({ left: i * track.clientWidth, behavior: reduce ? 'auto' : 'smooth' }); show(i); };
    let raf = 0;
    track.addEventListener('scroll', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => show(Math.round(track.scrollLeft / track.clientWidth))); if (arrived !== idx) settleArrive(); }, { passive: true });
    prev.addEventListener('click', () => go(idx - 1)); next.addEventListener('click', () => go(idx + 1));
    $$('[data-goto]').forEach((b) => b.addEventListener('click', () => go(+b.dataset.goto)));
    document.addEventListener('keydown', (e) => {
      if (!phoneMQ.matches || (e.target.closest && e.target.closest('[role="tablist"]'))) return;
      if (e.key === 'Escape') toggleMenu(false);
      if (e.key === 'ArrowRight') { e.preventDefault(); go(idx + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(idx - 1); }
    });
    addEventListener('resize', () => track.scrollTo({ left: Math.max(0, idx) * track.clientWidth }));
    requestAnimationFrame(() => requestAnimationFrame(() => show(0)));
  }
})();

/* ---------- chapter menu (desktop): Chapter 1–6 and Sources ---------- */
(() => {
  const btns = [...document.querySelectorAll('.cm-btn')], menu = document.getElementById('cmenu');
  if (!btns.length || !menu) return;
  const shown = () => btns.find((b) => b.offsetParent) || btns[0];
  const scrim = document.querySelector('.cm-scrim'), wash = !scrim, root = document.documentElement;
  menu.querySelectorAll('.cm-list li').forEach((li, i) => li.style.setProperty('--i', i));
  let open = false, timer = 0;
  const focusables = () => [...(menu.querySelector('.cm-close') ? [] : [shown()]), ...menu.querySelectorAll('a[href], button')];
  const set = (o) => {
    if (o === open) return; open = o; clearTimeout(timer);
    btns.forEach((b) => { b.setAttribute('aria-expanded', String(o)); b.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); });
    root.classList.toggle('cm-lock', o);
    const L = window.__lenis; if (L) o ? L.stop() : L.start();
    if (o) {
      menu.classList.remove('is-closing', 'is-reset'); menu.removeAttribute('inert');
      if (scrim) { scrim.hidden = false; requestAnimationFrame(() => scrim.classList.add('is-open')); }
      requestAnimationFrame(() => requestAnimationFrame(() => menu.classList.add('is-open')));
      setTimeout(() => { const c = menu.querySelector('.cm-close') || menu.querySelector('a[href]'); if (c) c.focus({ preventScroll: true }); }, 80);
    } else {
      menu.setAttribute('inert', '');
      if (wash) {
        // the wash carries on across and off the page, then resets out of sight
        menu.classList.add('is-closing');
        timer = setTimeout(() => { menu.classList.add('is-reset'); menu.classList.remove('is-open', 'is-closing'); void menu.offsetWidth; menu.classList.remove('is-reset'); }, 1150);
      } else menu.classList.remove('is-open');
      if (scrim) { scrim.classList.remove('is-open'); timer = setTimeout(() => { scrim.hidden = true; }, 450); }
      shown().focus({ preventScroll: true });
    }
  };
  btns.forEach((b) => b.addEventListener('click', () => set(!open)));
  document.querySelectorAll('[data-cm-close]').forEach((el) => el.addEventListener('click', () => set(false)));
  menu.addEventListener('click', (e) => { if (e.target.closest('.cm-list a')) set(false); });
  addEventListener('keydown', (e) => {
    if (!open) return;
    if (e.key === 'Escape') { e.preventDefault(); set(false); return; }
    if (e.key === 'Tab') {
      const f = focusables(); if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
})();
