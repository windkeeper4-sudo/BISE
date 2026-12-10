/* The Moving Bluff · Chapter 3 · Var2 (Variant D)
   Motion after the tokenhaus demo (instalanding.ai): Lenis smooth scroll, sticky hero whose tiles
   turn and pills shrink as the next section covers it, line-masked statement, interval rows growing
   from circles, the EPISODIC echoes fanning out in four inks, the archive grid sliding in from four
   sides, a disc rolling down the timeline rail, study cards wiping in, stat cards turning up from
   their corner, stacked cards, bars filling. Phone keeps the horizontal swipe: each screen plays its
   moment when it arrives. */
document.addEventListener('DOMContentLoaded', () => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const init = (sel, fn) => $$(sel).forEach((el) => { try { fn(el); } catch (e) { console.error(e); } });
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const phoneMQ = matchMedia('(max-width: 760px)');
  const NS = 'http://www.w3.org/2000/svg';

  /* ---------- distance ruler (1.75 px per foot), four-ink version ---------- */
  function ruler(mobile) {
    const o = mobile ? 30 : 0, H = mobile ? 300 : 222, g = 118 + o, id = mobile ? 'm' : 'd';
    const hatch = []; for (let x = 82; x < 552; x += 7) hatch.push(`M${x} ${g + 40}L${x + 40} ${g}`);
    const lostText = mobile ? 'NEARLY 250 FT LOST' : 'NEARLY 250 FT LOST TO EROSION', lostW = mobile ? 230 : 290, lostX = 122 + (430 - lostW) / 2;
    const s0 = mobile ? 40 : 22, s1 = mobile ? 70 : 52;
    return `<svg viewBox="0 0 560 ${H}" xmlns="${NS}" aria-hidden="true" focusable="false">
  <defs><clipPath id="vl-${id}"><rect x="122" y="${g}" width="430" height="40"/></clipPath></defs>
  <rect x="0" y="${g}" width="122" height="40" fill="#ffa802"/>
  <g clip-path="url(#vl-${id})"><rect x="122" y="${g}" width="430" height="40" fill="#e7ecf0"/><path d="${hatch.join('')}" stroke="#212445" stroke-opacity=".35" stroke-width="1.4" fill="none"/></g>
  <rect x="122" y="${g}" width="430" height="40" fill="none" stroke="#212445" stroke-width="1.5"/>
  <path d="M0 ${g}H122" stroke="#212445" stroke-width="3"/>
  <path d="M552 ${g - 46}V${g + 40}" stroke="#212445" stroke-width="2"/>
  <path d="M162 ${g}V${g + 58}" stroke="#00a9ff" stroke-width="3"/>
  <path d="M122 ${g - 46}V${g + 40}" stroke="#ff73a5" stroke-width="4"/>
  <g fill="#212445"><path d="M17 ${g}L19.5 ${g - 45}H32.5L35 ${g}Z"/><rect x="18" y="${g - 56}" width="16" height="11" fill="#ffa802"/><path d="M14 ${g - 56}L26 ${g - 66}L38 ${g - 56}Z"/></g>
  <rect x="${lostX}" y="${g + 9}" width="${lostW}" height="${mobile ? 24 : 23}" rx="11.5" fill="#212445"/>
  <text class="r-lost" x="337" y="${g + (mobile ? 28 : 25)}" text-anchor="middle" style="fill:#fdfefd">${lostText}</text>
  <text class="r-num" x="546" y="${s0}" text-anchor="end" fill="#212445">300+ ft</text>
  <text class="r-sub" x="546" y="${s1}" text-anchor="end">1875, as built</text>
  <text class="r-num" x="130" y="${s0}" fill="#ff73a5">55 ft</text>
  <text class="r-sub" x="130" y="${s1}">The 1990s</text>
  <text class="r-num" x="170" y="${g + (mobile ? 88 : 66)}" fill="#00a9ff">75–80 ft</text>
  <text class="r-sub" x="170" y="${g + (mobile ? 114 : 94)}">1983</text>
  <g stroke="#212445" stroke-width="2"><path d="M377 ${H - 14}H552M377 ${H - 19}V${H - 9}M552 ${H - 19}V${H - 9}"/></g>
  <text class="r-sub" x="369" y="${H - 6}" text-anchor="end">100 ft</text>
  <text class="r-sub" x="0" y="${H - 6}">Drawn to scale</text></svg>`;
  }
  init('[data-ruler]', (el) => { el.innerHTML = ruler(el.dataset.ruler === 'mobile'); });

  /* ---------- tiles: the Figma Dd set (quarter, half, sun, lighthouse, sea stripes, cliff, waves) ---------- */
  const INK = { sky: 'var(--sky)', ink: 'var(--ink)', amber: 'var(--amber)', pink: 'var(--pink)', light: 'var(--light)', paper: 'var(--paper)' };
  const C = { sky: '#00a9ff', ink: '#212445', amber: '#ffa802', pink: '#ff73a5', light: '#fdfefd' };
  const wave = (y, col) => `<path class="wv" d="M0 ${y}${Array.from({ length: 6 }, (_, i) => ` C${i * 41 + 13.67} ${y - (i % 2 ? -10.93 : 10.93)} ${i * 41 + 27.33} ${y - (i % 2 ? -10.93 : 10.93)} ${i * 41 + 41} ${y}`).join('')}" stroke="${col}" stroke-width="8.2" fill="none"/>`;
  const SVG = {
    lh: (bg) => `<svg viewBox="0 0 164 164" aria-hidden="true"><rect width="164" height="164" fill="${C[bg]}"/><path d="M59.04 164H104.96L95.12 49.2H68.88Z" fill="#fdfefd"/><rect x="62.32" y="26.24" width="39.36" height="22.96" fill="#fdfefd"/><path d="M55.76 26.24H108.24L82 6.56Z" fill="#fdfefd"/><rect class="lamp" x="70.52" y="31.16" width="22.96" height="13.12" fill="#ffa802"/></svg>`,
    stripes: (bg, fg) => `<svg viewBox="0 0 164 164" aria-hidden="true"><rect width="164" height="164" fill="${C[bg]}"/>${[0, 32.8, 65.6, 98.4, 131.2].map((y) => `<rect y="${y}" width="164" height="16.4" fill="${C[fg]}"/>`).join('')}</svg>`,
    cliff: (bg, fg) => `<svg viewBox="0 0 164 164" aria-hidden="true"><rect width="164" height="164" fill="${C[bg]}"/><path d="M0 41H90.2L114.8 90.2L131.2 164H0Z" fill="${C[fg]}"/></svg>`,
    waves: (bg, fg) => `<svg viewBox="0 0 164 164" aria-hidden="true" overflow="hidden"><rect width="164" height="164" fill="${C[bg]}"/>${[32.8, 65.6, 98.4, 131.2].map((y) => wave(y, C[fg])).join('')}</svg>`,
  };
  const CSS_T = { q: 'q', h: 'h', circ: 'dot', ring: 'ring' };
  const makeTile = (el, spec) => {
    const [type, cols] = spec.split(':'); const [bg, fg, r] = (cols || '').split('/');
    el.classList.add('t');
    if (SVG[type]) { el.innerHTML = SVG[type](bg, fg); el.dataset.kind = type; return; }
    el.classList.add(CSS_T[type]); el.style.setProperty('--tb', INK[bg]); el.style.setProperty('--tf', INK[fg]); el.style.setProperty('--r', r || 0);
    el.innerHTML = '<b></b>'; if (type === 'q' || type === 'h') { if (!el.dataset.turn) el.dataset.turn = (r % 2 ? -1 : 1); }
  };
  init('[data-tiles]', (box) => box.dataset.tiles.split(/\s+/).filter((x) => x && x !== '|').forEach((spec) => { const i = document.createElement('i'); makeTile(i, spec); box.append(i); }));
  init('[data-tile]', (el) => makeTile(el, el.dataset.tile));

  /* ---------- echo copies ---------- */
  init('[data-echo]', (el) => {
    const n = Math.max(0, parseInt(el.dataset.echo, 10) || 0), text = el.textContent;
    el.style.setProperty('--n', n);
    for (let i = 1; i <= n; i++) {
      const c = document.createElement('span'); c.className = 'echo-copy'; c.setAttribute('aria-hidden', 'true'); c.textContent = text;
      c.style.zIndex = -i; c.style.transform = 'translateY(calc(' + i + ' * var(--eg, .34em)))';
      if (el.hasAttribute('data-echo-inks')) c.dataset.ink = i;
      if (el.hasAttribute('data-echo-fade')) c.style.opacity = (1 - i * .8 / n).toFixed(2); // the tail fades: word solid, last copy 20%
      el.append(c);
    }
  });
  // an echo that fills its box: as many copies as the space allows, spaced to reach the bottom
  init('[data-echo-fill]', (el) => {
    const box = el.parentElement, copies = [...el.querySelectorAll('.echo-copy')];
    // the word itself leaves the top spot and lands as the last, solid copy; the trail above it fades out toward the top
    const own = document.createElement('span'); own.className = 'echo-own'; own.style.opacity = 0;
    [...el.childNodes].filter((nd) => nd.nodeType === 3).forEach((nd) => own.append(nd)); el.prepend(own);
    const fit = () => {
      const cs = getComputedStyle(box), avail = box.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
      const line = parseFloat(getComputedStyle(el).fontSize) * .8, room = Math.max(0, avail - line);
      const n = Math.max(2, Math.min(copies.length, Math.round(room / (line * .3)))), gap = n ? room / n : 0;
      el.style.setProperty('--n', n); el.style.setProperty('--eg', gap.toFixed(1) + 'px');
      copies.forEach((c, i) => { c.style.display = i < n ? '' : 'none'; c.style.opacity = i < n ? ((i + 1) / n).toFixed(3) : 0; c.style.zIndex = i + 1; }); // solid at the bottom, clear at the top
    };
    if ('ResizeObserver' in window) new ResizeObserver(fit).observe(box); fit();
  });
  init('[data-turn]', (el) => el.style.setProperty('--turn', el.dataset.turn));

  /* ---------- header hides on scroll down ---------- */
  init('[data-head]', (head) => {
    let last = scrollY, up = 0;
    addEventListener('scroll', () => {
      const y = scrollY, d = y - last; last = y;
      if (y < 120) { head.classList.remove('is-hidden'); up = 0; return; }
      if (d > 0) { up = 0; head.classList.add('is-hidden'); } else if (d < 0) { up -= d; if (up > 8) head.classList.remove('is-hidden'); }
    }, { passive: true });
  });
  const stick = () => $$('.hero').forEach((h) => h.style.setProperty('--stick', Math.min(0, innerHeight - h.offsetHeight) + 'px'));
  stick(); addEventListener('resize', stick);

  /* ---------- accordion ---------- */
  init('.c-item', (item) => {
    const row = $('.c-row', item), body = $('.c-body', item);
    row.addEventListener('click', () => {
      const open = row.getAttribute('aria-expanded') !== 'true';
      row.setAttribute('aria-expanded', open); body.hidden = !open; item.classList.toggle('is-open', open);
      if (window.ScrollTrigger) ScrollTrigger.refresh();
    });
  });

  /* ---------- bars: widths from their values, to scale with the largest ---------- */
  init('[data-bars]', (list) => {
    const bars = $$('.bar', list).map((b) => ({ b, v: parseFloat(($('.bar-val', b) || {}).textContent) || 0 }));
    const max = Math.max(...bars.map((x) => x.v), 1);
    bars.forEach(({ b, v }) => $('.bar-fill', b).style.setProperty('--v', (v / max * 100).toFixed(1)));
  });

  /* ---------- site-plan stepper ---------- */
  const SHEET = 'https://www.loc.gov/item/ri0392/';
  const KEY = 'Thin lines below the bluff are earlier edges, labeled with their year.';
  const PLANS = [
    { label: '1875', img: '../images/plan-1875.jpg', desc: 'The light station as built. The wagon road runs between the lighthouse and the top of the bluff.', kh: 'Also on this plan', key: 'Lighthouse (built 1875), fog signal house, shed, picket fence, flag pole, privy.', note: KEY },
    { label: '1909', img: '../images/plan-1909.jpg', desc: 'Radio towers and a wireless telegraph station have joined the light. A thin line below the bluff marks where the edge was in 1873.', kh: 'Also on this plan', key: 'Oil house (c. 1890), siren house, wireless telegraph station (1903), radio tower, weather signal tower.', note: KEY },
    { label: '1950', img: '../images/plan-1950.jpg', desc: 'The Army planned a radio station here in 1945. Thin lines mark the 1873 and 1909 edges, out beyond the bluff of 1950.', kh: 'Also on this plan', key: 'Garage (1939), Army radio station (proposed 1945), radio tower, power house, transmitter.', note: KEY },
    { label: '1988', img: '../images/plan-1988.jpg', desc: 'A chain-link fence guards the edge, with the 1873, 1909 and 1950 edges marked beyond it. Five years later, the lighthouse was moved.', kh: 'Also on this plan', key: 'Radio tower and engine house (both abandoned), garage, lightkeeper’s residence, chain-link fence.', note: KEY },
    { label: 'All edges', img: '../images/plan-all.jpg', all: true, desc: 'The 1988 plan marks every earlier edge: 1873, 1909 and 1950. Between 1875 and 1988 the bluff lost about 262 feet, measured at the property’s southwest corner.', kh: 'Reading the lines', key: 'Lines labeled 1873, 1909 and 1950 run below the 1988 bluff, nearest first: 1950, then 1909, then 1873.', note: 'Source for 262 feet: National Park Service, 1988, in the BISE Long-term Resilience Plan, Table 3.' },
  ];
  PLANS.forEach((p) => { const i = new Image(); i.src = p.img; });
  let uid = 0;
  init('[data-stepper]', (rootEl) => {
    const n = ++uid;
    rootEl.innerHTML = `<div class="st-tabs" role="tablist" aria-label="Survey year">${PLANS.map((p, i) => `<button type="button" role="tab" class="st-tab" id="v2s${n}-t${i}" aria-controls="v2s${n}-p" aria-selected="${i === 0}" tabindex="${i === 0 ? 0 : -1}">${p.label}</button>`).join('')}</div>
      <div class="st-body" id="v2s${n}-p" role="tabpanel" aria-labelledby="v2s${n}-t0"><div class="st-plan"><img alt="" src="${PLANS[0].img}" style="opacity:1"><img alt="" style="opacity:0"></div>
      <div class="st-panel"><p class="st-label">Survey</p><p class="st-year"></p><p class="st-desc"></p><div class="st-key"><p class="st-label"></p><p></p></div><p class="st-note"></p><a class="st-link" href="${SHEET}" target="_blank" rel="noopener">View the original drawing sheet →</a></div></div>`;
    const tabs = $$('.st-tab', rootEl), panel = $('.st-body', rootEl), plan = $('.st-plan', rootEl), imgs = $$('img', plan);
    const f = { y: $('.st-year', rootEl), d: $('.st-desc', rootEl), kh: $('.st-key .st-label', rootEl), k: $('.st-key p:last-child', rootEl), n: $('.st-note', rootEl) };
    let front = 0, cur = -1;
    const fill = (p) => { f.y.textContent = p.label; f.y.classList.toggle('is-long', p.label.length > 4); f.d.textContent = p.desc; f.kh.textContent = p.kh; f.k.textContent = p.key; f.n.textContent = p.note; imgs[front].alt = `HAER site plan, ${p.all ? '1988 plan with every earlier edge marked' : 'light station in ' + p.label}.`; };
    const select = (i, focus) => {
      if (i === cur) return; const p = PLANS[i];
      tabs.forEach((t, j) => { t.setAttribute('aria-selected', j === i); t.tabIndex = j === i ? 0 : -1; });
      panel.setAttribute('aria-labelledby', tabs[i].id); if (focus) tabs[i].focus(); plan.dataset.all = !!p.all;
      if (cur === -1) { cur = i; fill(p); return; }
      const back = 1 - front; imgs[back].src = p.img; imgs[back].alt = ''; imgs[back].style.opacity = 1; imgs[front].style.opacity = 0; imgs[front].alt = ''; front = back;
      rootEl.classList.add('is-swapping'); setTimeout(() => { fill(p); rootEl.classList.remove('is-swapping'); }, 100); cur = i;
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(i));
      t.addEventListener('keydown', (e) => {
        const k = e.key; if (!['ArrowRight', 'ArrowLeft', 'Home', 'End'].includes(k)) return;
        e.preventDefault(); e.stopPropagation();
        select(k === 'Home' ? 0 : k === 'End' ? tabs.length - 1 : (i + (k === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length, true);
      });
    });
    select(0);
  });

  /* ---------- phone: horizontal swipe ---------- */
  const track = $('.ph-track');
  if (track) {
    const screens = $$('.screen', track), total = screens.length;
    const nameEl = $('.ph-name'), countEl = $('.ph-count'), bar = $('.ph-progress span'), [prev, next] = $$('.ph-arrow');
    let idx = -1;
    screens.forEach((s, i) => {
      s.setAttribute('aria-roledescription', 'section'); s.setAttribute('aria-label', `Section ${i + 1} of ${total}, ${s.dataset.name}`);
      const more = document.createElement('p'); more.className = 'more-below'; more.setAttribute('aria-hidden', 'true'); more.textContent = 'More below ↓'; s.appendChild(more);
      const check = () => { const over = s.scrollHeight - s.clientHeight > 8; more.style.display = over ? '' : 'none'; more.style.opacity = s.scrollTop + s.clientHeight >= s.scrollHeight - 24 ? 0 : 1; };
      s.addEventListener('scroll', check, { passive: true }); new ResizeObserver(check).observe(s);
    });
    // the sections list: one entry per section of the page, each opening at its first screen
    const where = $('.ph-where'), pmenu = $('#ph-menu'), plist = $('.ph-menu-list');
    // each page lists its sections on the track (data-groups: [number, title, first screen's data-name]); Chapter 3's list is the default
    const GROUPS = (track.dataset.groups ? JSON.parse(track.dataset.groups) : [['0', 'Cover', 'Cover'], ['I', 'The Numbers', 'Intro'], ['II', 'Measured Retreat', 'Measured retreat'], ['III', 'The Edge', 'Survey by survey'], ['IV', 'Later Studies', 'Later studies'], ['§', 'Sources', 'Sources']])
      .map(([n, t, from]) => ({ n, t, at: screens.findIndex((s) => s.dataset.name === from) })).filter((g) => g.at >= 0);
    const toggleList = (o) => { pmenu.hidden = !o; where.setAttribute('aria-expanded', String(o)); };
    const groupBtns = GROUPS.map((g) => {
      const b = document.createElement('button'); b.type = 'button'; if (g.n === '§') b.className = 'pm-src'; else b.setAttribute('aria-label', `Section ${g.n}, ${g.t}`);
      b.innerHTML = `<span class="pm-n" aria-hidden="true">${g.n}</span><span class="pm-t">${g.t}</span>`;
      b.addEventListener('click', () => { go(g.at); toggleList(false); }); plist.append(b); return b;
    });
    where.addEventListener('click', (e) => { e.stopPropagation(); toggleList(pmenu.hidden); });
    document.addEventListener('click', (e) => { if (!pmenu.hidden && !pmenu.contains(e.target)) toggleList(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !pmenu.hidden) toggleList(false); });
    // in the chapter menu on phone, Chapter 3 goes to the cover and Sources to the sources section
    const cm = $('#cmenu');
    if (cm) cm.addEventListener('click', (e) => {
      const a = phoneMQ.matches && e.target.closest('.cm-list a'); if (!a) return;
      const href = a.getAttribute('href'), to = href === '#hero' ? 0 : href === '#sources' ? GROUPS[GROUPS.length - 1].at : -1;
      if (to >= 0) { e.preventDefault(); go(to); }
    });
    const show = (i) => {
      if (i === idx) return; idx = i;
      nameEl.textContent = i === 0 ? `${track.dataset.chapter || 'Chapter 3'} · Cover` : screens[i].dataset.name;
      countEl.textContent = `Section ${i + 1} of ${total}`;
      let cur = -1; GROUPS.forEach((g, k) => { if (i >= g.at) cur = k; }); if (i === total - 1) cur = -1; // the next-chapter screen sits outside the sections
      groupBtns.forEach((b, k) => b.setAttribute('aria-current', String(k === cur)));
      bar.style.width = `${((i + 1) / total) * 100}%`;
      prev.disabled = i === 0; next.disabled = i === total - 1;
      screens.forEach((el, j) => { el.toggleAttribute('inert', j !== i); el.classList.toggle('is-active', j === i); });
    };
    const go = (i) => { i = Math.max(0, Math.min(total - 1, i)); track.scrollTo({ left: i * track.clientWidth, behavior: reduce ? 'auto' : 'smooth' }); show(i); };
    let raf = 0;
    track.addEventListener('scroll', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => show(Math.round(track.scrollLeft / track.clientWidth))); }, { passive: true });
    prev.addEventListener('click', () => go(idx - 1)); next.addEventListener('click', () => go(idx + 1));
    $$('[data-goto]').forEach((b) => b.addEventListener('click', () => go(+b.dataset.goto)));
    document.addEventListener('keydown', (e) => {
      if (!phoneMQ.matches || (e.target.closest && e.target.closest('[role="tablist"]'))) return;
      if (e.key === 'ArrowRight') { e.preventDefault(); go(idx + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(idx - 1); }
    });
    addEventListener('resize', () => track.scrollTo({ left: Math.max(0, idx) * track.clientWidth }));
    // fan the echo copies on the active screen (CSS resets them on inactive screens)
    requestAnimationFrame(() => show(0));
  }

  /* =================== desktop motion =================== */
  if (!root.classList.contains('motion') || !window.gsap || !window.ScrollTrigger || phoneMQ.matches) return;
  gsap.registerPlugin(ScrollTrigger); if (window.SplitText) gsap.registerPlugin(SplitText);
  let lenis = null;
  if (window.Lenis) { lenis = window.__lenis = new Lenis({ lerp: .11 }); lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add((t) => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href^="#"]'); if (!a || !lenis) return;
    const id = a.getAttribute('href'); if (id.length < 2) return; const t = document.querySelector(id); if (!t) return;
    e.preventDefault(); lenis.scrollTo(t, { duration: 1.4 });
  });

  const reveals = gsap.utils.toArray('[data-reveal]');
  if (reveals.length) { gsap.set(reveals, { y: 44 }); ScrollTrigger.batch(reveals, { start: 'top 90%', once: true, onEnter: (b) => gsap.to(b, { opacity: 1, y: 0, duration: .9, ease: 'power3.out', stagger: .09, clearProps: 'transform' }) }); }

  init('[data-reveal-corner]', (fig) => gsap.fromTo(fig, { clipPath: 'circle(0% at 0% 100%)' }, { clipPath: 'circle(142% at 0% 100%)', ease: 'none', scrollTrigger: { trigger: fig, start: 'top 92%', end: 'top 30%', scrub: .6 } }));

  if (window.SplitText) init('[data-split]', (el) => SplitText.create(el, { type: 'lines', mask: 'lines', autoSplit: true,
    onSplit: (self) => gsap.from(self.lines, { yPercent: 105, ease: 'none', stagger: .12, scrollTrigger: { trigger: el, start: 'top 85%', end: 'bottom 55%', scrub: .6 } }) }));

  init('.desk [data-turn]:not(.fig [data-turn])', (t) => { const b = $('b', t); if (!b) return;
    gsap.fromTo(b, { rotation: -90 * (+t.dataset.turn || 1) }, { rotation: 0, duration: 1.1, ease: 'back.out(1.6)', scrollTrigger: { trigger: t, start: 'top 88%', toggleActions: 'play none none reverse' } }); });

  // hero: tiles turn and pills shrink to dots as the next section covers it
  init('.hero', (sec) => {
    const nextSec = sec.nextElementSibling, tiles = $$('.fig [data-turn] > b', sec), pills = $$('.pills i', sec), copies = $$('.echo-copy', sec), loops = [];
    pills.forEach((p, i) => loops.push(gsap.fromTo(p, { xPercent: i % 2 ? 12 : 0 }, { xPercent: i % 2 ? 0 : 12, duration: 3.4 + i * .5, ease: 'sine.inOut', yoyo: true, repeat: -1, delay: i * .6 })));
    copies.forEach((c, i) => loops.push(gsap.to(c, { yPercent: 9 * (i + 1), duration: 2.6, ease: 'sine.inOut', yoyo: true, repeat: -1, delay: .4 * i })));
    if (!nextSec) return;
    gsap.set(pills, { clipPath: (i, el) => `inset(0 0px 0 0 round ${el.offsetHeight}px)` });
    const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: nextSec, start: 'top bottom', end: 'top 50%', scrub: .8, invalidateOnRefresh: true } });
    tiles.forEach((b, i) => tl.to(b, { rotation: (+b.parentElement.dataset.turn || 0) * 90, duration: .55, ease: 'power2.inOut' }, i * .05));
    tl.to(pills, { clipPath: (i, el) => `inset(0 ${el.offsetWidth - el.offsetHeight}px 0 0 round ${el.offsetHeight}px)`, stagger: .07, duration: .45 }, .15)
      .to(copies, { y: (i, el) => el.offsetHeight * .22 * (i + 1), duration: .6 }, .1);
    gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: nextSec, start: 'top bottom', end: 'top top', scrub: .5, onToggle: (s) => loops.forEach((l) => (s.isActive || s.progress < 1 ? l.play() : l.pause())) } })
      .to($('.h1-big', sec), { xPercent: -6, duration: 1 }, 0).to($('.shade', sec), { opacity: .6, duration: .6 }, .4);
  });

  // interval rows grow from circles
  init('[data-grow]', (list) => { const rows = $$('.c-row', list);
    gsap.fromTo(rows, { clipPath: (i, el) => `inset(0 ${el.offsetWidth - el.offsetHeight}px 0 0 round ${el.offsetHeight / 2}px)` },
      { clipPath: 'inset(0 0px 0 0 round 24px)', ease: 'power1.inOut', stagger: .15, scrollTrigger: { trigger: list, start: 'top 82%', end: 'bottom 70%', scrub: .6, invalidateOnRefresh: true } }); });

  // EPISODIC: the echoes fan out in four inks, then the statement arrives
  init('.manifesto', (sec) => { const copies = $$('.echo-copy', sec), text = $('.mf-text', sec); if (!copies.length) return;
    const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: sec, start: 'top top', end: 'bottom bottom', scrub: .8, invalidateOnRefresh: true } });
    gsap.set(copies, { y: 0 });
    tl.fromTo(copies, { yPercent: 0 }, { yPercent: (i) => (i + 1) * 58, xPercent: (i) => (i % 2 ? -1.2 : 1.2), duration: .45, ease: 'power2.out', stagger: .08 }, 0)
      .to(copies, { yPercent: (i) => (i + 1) * 20, xPercent: 0, duration: .35, ease: 'power2.inOut', stagger: { each: .05, from: 'end' } }, .72);
    if (text) tl.fromTo(text, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .25 }, .82); });

  // archive grid slides in from four sides
  init('.w-grid', (grid) => { const items = $$('.w-it', grid), dir = { l: [-1, 0], r: [1, 0], u: [0, -1], d: [0, 1] };
    const tl = gsap.timeline({ defaults: { ease: 'power2.out', duration: .6 }, scrollTrigger: { trigger: grid, start: 'top 88%', end: 'center 52%', scrub: .9 } });
    items.forEach((it, i) => { const [x, y] = dir[it.dataset.from] || dir.d, at = i * .06;
      tl.from(it, { xPercent: x * 100, yPercent: y * 100, autoAlpha: 0, ease: 'power3.out' }, at);
      const img = $('img', it), b = it.querySelector(':scope > b'); if (img) tl.from(img, { scale: 1.35 }, at); if (b) tl.from(b, { rotation: (x || y) * 180 }, at); }); });

  // timeline: a disc rolls down the rail, steps light as they pass
  init('[data-roll]', (list) => { const disc = $('.pr-disc', list), steps = $$('.pr-step', list);
    steps.forEach((s) => ScrollTrigger.create({ trigger: s, start: 'top 62%', onEnter: () => s.classList.add('is-on'), onLeaveBack: () => s.classList.remove('is-on') }));
    const run = () => Math.max(0, list.offsetHeight - disc.offsetHeight);
    gsap.to(disc, { y: run, rotation: () => run() / (disc.offsetWidth / 2) * 57.3, ease: 'none', scrollTrigger: { trigger: list, start: 'top 62%', end: () => '+=' + run(), scrub: .4, invalidateOnRefresh: true } }); });

  // study cards wipe in like prints
  init('[data-print]', (grid) => { const photos = $$('.tu-photo', grid);
    gsap.set(photos, { clipPath: 'inset(0% 100% 0% 0%)' }); gsap.set($$('.tu-shape', grid), { clipPath: 'inset(100% 0% 0% 0%)' });
    ScrollTrigger.batch(photos, { start: 'top 86%', once: true, onEnter: (batch) => batch.forEach((p, i) => {
      gsap.timeline({ delay: i * .14 }).to(p, { clipPath: 'inset(0% 0% 0% 0%)', duration: .7, ease: 'power3.inOut' })
        .to($$('.tu-shape', p), { clipPath: 'inset(0% 0% 0% 0%)', duration: .8, ease: 'back.out(1.4)' }, .4); }) }); });

  // stat cards turn up from their corner; bars fill
  init('[data-turn-in]', (row) => gsap.from(row.children, { rotation: -90, transformOrigin: '0% 100%', duration: 1.2, ease: 'power3.out', stagger: .14, scrollTrigger: { trigger: row, start: 'top 78%', toggleActions: 'play none none reverse' } }));
  init('[data-bars]', (list) => gsap.from($$('.bar-fill', list), { clipPath: 'inset(0% 100% 0% 0% round 999px)', duration: 1.2, ease: 'power3.inOut', stagger: .12, scrollTrigger: { trigger: list, start: 'top 80%', toggleActions: 'play none none reverse' } }));

  // stacked cards tip back as the next one covers them
  init('[data-stack]', (stack) => { const cards = $$('.vo-card', stack), top = () => parseFloat(getComputedStyle(root).getPropertyValue('--hh')) + 20;
    cards.forEach((c, i) => { const n = cards[i + 1]; if (!n) return;
      gsap.to(c, { scale: .92, rotation: i % 2 ? 1.6 : -1.6, ease: 'none', scrollTrigger: { trigger: n, start: 'top bottom', end: () => 'top ' + top(), scrub: .4, invalidateOnRefresh: true } }); }); });

  init('.contact .ct-fig [data-turn]', () => {});
  init('.foot .inks', (inks) => gsap.from(inks.children, { scaleY: 0, duration: .9, ease: 'power3.out', stagger: .08, scrollTrigger: { trigger: inks, start: 'top bottom', toggleActions: 'play none none reverse' } }));
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => ScrollTrigger.refresh());
});

/* ---------- chapter menu (desktop): Chapter 1–6 and Sources ---------- */
(() => {
  const btns = [...document.querySelectorAll('.cm-btn')], menu = document.getElementById('cmenu');
  if (!btns.length || !menu) return;
  const shown = () => btns.find((b) => b.offsetParent) || btns[0];
  const scrim = document.querySelector('.cm-scrim'), wash = !scrim, root = document.documentElement;
  menu.querySelectorAll('.cm-list li').forEach((li, i) => li.style.setProperty('--i', i));
  let open = false, timer = 0;
  const focusables = () => [...menu.querySelectorAll('a[href], button')];
  const set = (o) => {
    if (o === open) return; open = o; clearTimeout(timer);
    btns.forEach((b) => { b.setAttribute('aria-expanded', String(o)); b.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); });
    root.classList.toggle('cm-lock', o);
    const L = window.__lenis; if (L) o ? L.stop() : L.start();
    if (o) {
      menu.classList.remove('is-closing', 'is-reset'); menu.removeAttribute('inert');
      if (scrim) { scrim.hidden = false; requestAnimationFrame(() => scrim.classList.add('is-open')); }
      requestAnimationFrame(() => requestAnimationFrame(() => menu.classList.add('is-open')));
      setTimeout(() => { const c = menu.querySelector('.cm-close'); if (c) c.focus({ preventScroll: true }); }, 80);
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

// hero art: point, line, plane (Dec 5) — assembles on arrival, idles, comes apart as the next section covers the hero
  (() => {
    const still = window.__still || matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (still) { document.documentElement.classList.add('still'); return; }
    const EASE = { pop: 'cubic-bezier(.22,1,.36,1)', out: 'cubic-bezier(.22,1,.36,1)' };  // one smooth easing, no overshoot (Dec 7)
    const IN = {
      draw: (el) => [{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }],
      pop: () => [{ transform: 'scale(0)' }, { transform: 'scale(1)' }],
      rise: () => [{ transform: 'translateY(140px)' }, { transform: 'none' }],
      wipe: () => [{ transform: 'scaleX(0)' }, { transform: 'none' }],
      slide: () => [{ transform: 'translateX(-60%)' }, { transform: 'none' }],
      fall: () => [{ transform: 'translate(-40px,-220px) rotate(-50deg)' }, { transform: 'none' }],
      move: (el) => [{ transform: `translateX(${el.dataset.dx}px)` }, { transform: 'none' }],
      fade: () => [{}, {}],
    };
    const LOOP = {
      rain: (el) => [...el.children].forEach((p) => p.animate([{ strokeDashoffset: 0 }, { strokeDashoffset: -68 }], { duration: 520, iterations: Infinity })),
      pulse: (el) => el.animate([{ scale: 1 }, { scale: 1.07 }], { duration: 1800, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out' }),
      twinkle: (el) => el.animate([{ opacity: 1 }, { opacity: .35 }], { duration: 900 + Math.random() * 1400, iterations: Infinity, direction: 'alternate', delay: Math.random() * 800 }),
      bob: (el) => el.animate([{ translate: '0 0' }, { translate: '0 -7px' }], { duration: 1300, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out', delay: Math.random() * 600 }),
      flash: (el) => el.animate([{ opacity: 1 }, { opacity: 1, offset: .82 }, { opacity: .15, offset: .86 }, { opacity: 1, offset: .9 }, { opacity: .2, offset: .94 }, { opacity: 1 }], { duration: 3600, iterations: Infinity }),
      sweep: (el) => { el.style.transformBox = 'view-box'; el.style.transformOrigin = el.dataset.o.split(' ').map((v) => v + 'px').join(' ');
        el.animate([{ rotate: '-5deg' }, { rotate: '6deg' }], { duration: 3200, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out' }); },
    };
    const play = (fig) => {
      if (fig.classList.contains('in')) return; fig.classList.add('in');
      fig.querySelectorAll('[data-m]').forEach((el) => {
        const m = el.dataset.m, d = (+el.dataset.d || 0) * 1000, op = el.getAttribute('opacity') || 1;
        const k = IN[m](el); k[0].opacity = 0; k[1].opacity = op;
        el.animate(k, { duration: m === 'draw' ? 900 : m === 'move' ? 1400 : 800, delay: d, easing: m === 'pop' ? EASE.pop : EASE.out, fill: 'backwards' })
          .finished.then(() => { if (el.dataset.loop) LOOP[el.dataset.loop](el); });
      });
    };
    const figs = [...document.querySelectorAll('.fig-b')];
    const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && play(e.target)), { threshold: .35 });
    figs.forEach((f) => io.observe(f));
    // leaving: as the hero scrolls away the composition comes apart (lines retract, shapes shrink and turn, planes sink)
    const OUT = {
      draw: (el, p) => { el.style.strokeDashoffset = p; },
      pop: (el, p, i) => { el.style.scale = 1 - p * .85; el.style.rotate = (i % 2 ? 1 : -1) * p * 40 + 'deg'; },
      rise: (el, p) => { el.style.translate = `0 ${p * 90}px`; }, fall: (el, p) => { el.style.translate = `${p * 40}px ${p * 120}px`; },
      wipe: (el, p) => { el.style.scale = `${1 - p * .7} 1`; }, slide: (el, p) => { el.style.translate = `${-p * 120}px 0`; },
      move: (el, p) => { el.style.translate = `${-p * 60}px 0`; }, fade: (el, p) => { el.style.opacity = 1 - p; },
    };
    const parts = figs.filter((f) => f.closest('.hero')).map((f) => [f, [...f.querySelectorAll('[data-m]')]]);
    let ticking = false;
    const onScroll = () => { ticking = false;
      parts.forEach(([f, els]) => { const hero = f.closest('.hero'), next = hero.nextElementSibling;
        // progress of the next section covering the hero (works when the hero is pinned and when it scrolls away)
        const p = next ? Math.min(1, Math.max(0, (innerHeight - next.getBoundingClientRect().top) / (innerHeight * .5)))
                       : Math.min(1, Math.max(0, -hero.getBoundingClientRect().top / (hero.offsetHeight * .6)));
        if (p === +f.dataset.p) return; f.dataset.p = p;
        els.forEach((el, i) => { if (!el.dataset.loop || el.dataset.m === 'draw') OUT[el.dataset.m](el, p, i); }); }); };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  })();
