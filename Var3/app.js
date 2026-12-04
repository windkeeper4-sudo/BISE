/* The Moving Bluff · Chapter 3 · Var3 (Variant Bd / Bm)
   Motion after the Wayfind demo (instalanding.ai): Lenis smooth scroll, a spinning star mark, the diamond
   star menu, the hero photo opening from under the word to full bleed while pinned, headlines rising
   through line masks, the headline paragraph firming up line by line, rules
   drawing across, plans opening from four sides, timeline photos opening from a slit, the closing
   photo in parallax. The Bd note's own rules win where they speak: bars grow once (600 ms, staggered,
   3.2 last), the stepper crossfades in 200 ms, buttons press to 0.97. Phone keeps the Bm swipe. */
document.addEventListener('DOMContentLoaded', () => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const init = (sel, fn) => $$(sel).forEach((el) => { try { fn(el); } catch (e) { console.error(e); } });
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const phoneMQ = matchMedia('(max-width: 760px)');

  /* ---------- distance ruler, Bd colors (1.75 px per foot) ---------- */
  function ruler(mobile) {
    const o = mobile ? 30 : 0, H = mobile ? 300 : 214, g = 112 + o, id = mobile ? 'm' : 'd';
    const hatch = []; for (let x = 82; x < 552; x += 7) hatch.push(`M${x} ${g + 40}L${x + 40} ${g}`);
    const lostText = mobile ? 'NEARLY 250 FT LOST' : 'NEARLY 250 FT LOST TO EROSION', lostW = mobile ? 230 : 298, lostX = 122 + (430 - lostW) / 2 + 30;
    const s0 = mobile ? 40 : 36, s1 = mobile ? 66 : 60;
    return `<svg viewBox="-8 0 576 ${H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
  <defs><clipPath id="v3l-${id}"><rect x="122" y="${g}" width="430" height="40"/></clipPath></defs>
  <rect x="0" y="${g}" width="122" height="40" fill="#e1c49c"/>
  <g clip-path="url(#v3l-${id})"><rect x="122" y="${g}" width="430" height="40" fill="#f4eadb"/><path d="${hatch.join('')}" stroke="#181412" stroke-opacity=".38" stroke-width="1.4" fill="none"/></g>
  <rect x="122" y="${g}" width="430" height="40" fill="none" stroke="#181412" stroke-width="1.5"/>
  <rect class="r-cover" x="123" y="${g - 1}" width="430" height="42" fill="#f4eadb"/>
  <path d="M0 ${g}H122" stroke="#181412" stroke-width="3"/>
  <path d="M552 ${g - 46}V${g + 40}" stroke="#181412" stroke-width="2"/>
  <path class="r-late" d="M162 ${g}V${g + 58}" stroke="#3b6a5f" stroke-width="3"/>
  <path d="M122 ${g - 46}V${g + 40}" stroke="#ee8903" stroke-width="4"/>
  <g fill="#f4eadb" stroke="#181412" stroke-width="1.6" stroke-linejoin="round"><path d="M15 ${g}L18 ${g - 44}H31L34 ${g}Z"/><rect x="16.5" y="${g - 55}" width="16" height="11"/><path d="M13 ${g - 55}L24.5 ${g - 65}L36 ${g - 55}Z"/></g>
  <g class="r-late"><rect x="${lostX}" y="${g + 9}" width="${lostW}" height="23" fill="#f4eadb"/>
  <text class="r-lost" x="${lostX + lostW / 2}" y="${g + 25}" text-anchor="middle">${lostText}</text></g>
  <text class="r-num" x="546" y="${s0 - 8}" text-anchor="end" fill="#3b6a5f">300+ ft</text>
  <text class="r-sub" x="546" y="${s1 - 8}" text-anchor="end">1875, as built</text>
  <text class="r-num" x="130" y="${s0 - 8}" fill="#ee8903">55 ft</text>
  <text class="r-sub" x="130" y="${s1 - 8}">The 1990s</text>
  <g class="r-late"><text class="r-num" x="170" y="${g + (mobile ? 84 : 72)}" fill="#3b6a5f">75–80 ft</text>
  <text class="r-sub" x="170" y="${g + (mobile ? 108 : 92)}">1983</text></g>
  <g stroke="#181412" stroke-width="1.5"><path d="M377 ${H - 12}H552M377 ${H - 17}V${H - 7}M552 ${H - 17}V${H - 7}"/></g>
  <text class="r-sub" x="369" y="${H - 7}" text-anchor="end">100 ft</text>
  <text class="r-sub" x="0" y="${H - 7}">Drawn to scale</text></svg>`;
  }
  init('[data-ruler]', (el) => { el.innerHTML = ruler(el.dataset.ruler === 'mobile'); });

  /* ---------- bars: widths to scale with the largest; grow once when first seen ---------- */
  init('[data-bars]', (list) => {
    const bars = $$('.bar', list).map((b) => ({ b, v: parseFloat(($('.bar-val', b) || {}).textContent) || 0 }));
    const max = Math.max(...bars.map((x) => x.v), 1);
    bars.forEach(({ b, v }) => b.style.setProperty('--w', (v / max * 100).toFixed(1)));
    if (list.closest('.phone')) return;
    if (!('IntersectionObserver' in window)) return list.classList.add('is-in');
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { list.classList.add('is-in'); io.disconnect(); } }), { threshold: .35 });
    io.observe(list);
  });

  /* ---------- site-plan stepper (crossfade 200 ms; tabs don't move) ---------- */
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
    rootEl.innerHTML = `<div class="st-tabs" role="tablist" aria-label="Survey year">${PLANS.map((p, i) => `<button type="button" role="tab" class="st-tab" id="v3s${n}-t${i}" aria-controls="v3s${n}-p" aria-selected="${i === 0}" tabindex="${i === 0 ? 0 : -1}">${p.label}</button>`).join('')}</div>
      <div class="st-body" id="v3s${n}-p" role="tabpanel" aria-labelledby="v3s${n}-t0"><div class="st-plan"><img alt="" src="${PLANS[0].img}" style="opacity:1"><img alt="" style="opacity:0"></div>
      <div class="st-panel"><p class="st-label">Survey</p><p class="st-year"></p><p class="st-desc"></p><div class="st-key"><p class="st-label"></p><p></p></div><p class="st-note"></p><a class="st-link" href="${SHEET}" target="_blank" rel="noopener">View the original drawing sheet →</a></div></div>`;
    const tabs = $$('.st-tab', rootEl), panel = $('.st-body', rootEl), plan = $('.st-plan', rootEl), imgs = $$('img', plan);
    const f = { y: $('.st-year', rootEl), d: $('.st-desc', rootEl), kh: $('.st-key .st-label', rootEl), k: $('.st-key p:last-child', rootEl), n: $('.st-note', rootEl) };
    let front = 0, cur = -1;
    const fill = (p) => { f.y.textContent = p.label; f.y.classList.toggle('is-long', p.label.length > 4); f.d.textContent = p.desc; f.kh.textContent = p.kh; f.k.textContent = p.key; f.n.textContent = p.note; imgs[front].alt = `HAER site plan, ${p.all ? '1988 plan with every earlier edge marked' : 'light station in ' + p.label}.`; };
    const select = (i, focus) => {
      if (i === cur) return; const p = PLANS[i];
      tabs.forEach((t, j) => { t.setAttribute('aria-selected', j === i); t.tabIndex = j === i ? 0 : -1; });
      panel.setAttribute('aria-labelledby', tabs[i].id); if (focus) tabs[i].focus();
      if (cur === -1) { cur = i; fill(p); return; }
      const back = 1 - front; imgs[back].src = p.img; imgs[back].alt = ''; imgs[back].style.opacity = 1; imgs[front].style.opacity = 0; imgs[front].alt = ''; front = back;
      rootEl.classList.add('is-swapping'); setTimeout(() => { fill(p); rootEl.classList.remove('is-swapping'); }, 200); cur = i;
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

  /* ---------- the bluff menu (works without motion) ---------- */
  let lenis = null;
  const menuToggle = (btn, menu) => {
    const set = (open) => {
      btn.setAttribute('aria-expanded', String(open));
      if (btn.classList.contains('menu-btn')) btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      menu.classList.toggle('is-open', open); open ? menu.removeAttribute('inert') : menu.setAttribute('inert', '');
      root.classList.toggle('menu-open', open); if (lenis) open ? lenis.stop() : lenis.start();
    };
    btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
    menu.addEventListener('click', (e) => { if (e.target.closest('a, button')) set(false); });
    addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.classList.contains('is-open')) { set(false); btn.focus(); } });
    return set;
  };
  const mBtn = $('.menu-btn'), mMenu = $('#menu');
  if (mBtn && mMenu) menuToggle(mBtn, mMenu);
  // the icon turns ink over light sections, sand over dark ones
  if (mBtn && 'IntersectionObserver' in window) {
    const dark = [$('.site-head'), $('.rates'), $('.closing')].filter(Boolean), on = new Set();
    const io = new IntersectionObserver((es) => { es.forEach((e) => e.isIntersecting ? on.add(e.target) : on.delete(e.target)); mBtn.classList.toggle('on-light', on.size === 0); }, { rootMargin: '-30px 0px -94% 0px' });
    dark.forEach((s) => io.observe(s));
  }

  /* ---------- phone: horizontal swipe ---------- */
  const track = $('.ph-track');
  if (track) {
    const screens = $$('.screen', track), total = screens.length;
    const nameEl = $('.ph-name'), countEl = $('.ph-count'), bar = $('.ph-progress span'), [prev, next] = $$('.ph-arrow');
    const list = $('.ph-menu-list'), pBtn = $('.ph-menu-btn'), pMenu = $('#ph-menu');
    let idx = -1;
    screens.forEach((s, i) => {
      s.setAttribute('aria-roledescription', 'screen'); s.setAttribute('aria-label', `Screen ${i + 1} of ${total}, ${s.dataset.name}`);
      const more = document.createElement('p'); more.className = 'more-below'; more.setAttribute('aria-hidden', 'true'); more.textContent = 'More below ↓'; s.appendChild(more);
      const check = () => { const over = s.scrollHeight - s.clientHeight > 8; more.style.display = over ? '' : 'none'; more.style.opacity = s.scrollTop + s.clientHeight >= s.scrollHeight - 24 ? 0 : 1; };
      s.addEventListener('scroll', check, { passive: true }); if ('ResizeObserver' in window) new ResizeObserver(check).observe(s);
      if (list) { const b = document.createElement('button'); b.type = 'button'; b.textContent = s.dataset.name; b.addEventListener('click', () => go(i)); list.append(b); }
    });
    if (pBtn && pMenu) menuToggle(pBtn, pMenu);
    const show = (i) => {
      if (i === idx) return; idx = i;
      nameEl.textContent = `chapter 3 · ${screens[i].dataset.name}`;
      countEl.textContent = `screen ${i + 1} of ${total}`;
      bar.style.width = `${((i + 1) / total) * 100}%`;
      prev.disabled = i === 0; next.disabled = i === total - 1;
      screens.forEach((el, j) => { el.toggleAttribute('inert', j !== i); el.classList.toggle('is-active', j === i); });
      const bars = $('[data-bars]', screens[i]); if (bars) bars.classList.add('is-in');
      if (list) $$('button', list).forEach((b, j) => b.setAttribute('aria-current', j === i));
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
    requestAnimationFrame(() => requestAnimationFrame(() => show(0)));
  }

  /* ---------- big words fill their width (Reddit Sans is wider than the old condensed face) ---------- */
  const fitAll = () => init('[data-fit]', (el) => {
    if (!el.getClientRects().length) return;
    const cs = getComputedStyle(el), box = el.parentElement, bs = getComputedStyle(box);
    const avail = box.clientWidth - parseFloat(bs.paddingLeft) - parseFloat(bs.paddingRight) - parseFloat(cs.marginLeft) - parseFloat(cs.marginRight);
    el.style.setProperty('--fit', 400); el.style.width = 'max-content'; const w = el.getBoundingClientRect().width; el.style.width = '';
    if (w > 0) el.style.setProperty('--fit', (400 * avail / w * .99).toFixed(2));
  });
  fitAll(); addEventListener('resize', fitAll); if (document.fonts) document.fonts.ready.then(fitAll);

  /* ---------- hero frame starts under the word (also without motion) ---------- */
  const hero = $('.hero'), frame = hero && $('.hero-frame', hero), word = hero && $('.hero-word', hero);
  const placeFrame = () => { if (!frame || phoneMQ.matches) return; frame.style.setProperty('--ft', Math.round(word.offsetTop + word.offsetHeight * .7) + 'px'); };
  placeFrame(); addEventListener('resize', placeFrame); if (document.fonts) document.fonts.ready.then(placeFrame);

  /* =================== desktop motion =================== */
  if (!root.classList.contains('motion') || !window.gsap || !window.ScrollTrigger || phoneMQ.matches) return;
  gsap.registerPlugin(ScrollTrigger); if (window.SplitText) gsap.registerPlugin(SplitText);
  if (window.Lenis) { lenis = new Lenis({ lerp: .1 }); lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add((t) => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href^="#"]'); if (!a) return;
    const id = a.getAttribute('href'); if (id.length < 2) return; let t = null; try { t = $(id); } catch (_) { return; } if (!t) return;
    e.preventDefault(); lenis ? lenis.scrollTo(t, { offset: 0, duration: 1.4 }) : t.scrollIntoView({ behavior: 'smooth' });
  });
  const below = (el) => el.getBoundingClientRect().top > innerHeight * .92;
  const run = () => {

    // the star mark turns while the hero is on screen
    const spin = gsap.to('.site-head .star', { rotation: 360, duration: 28, ease: 'none', repeat: -1, transformOrigin: '50% 50%' });
    if (hero) {
      hero.classList.add('is-live');
      ScrollTrigger.create({ trigger: hero, start: 'top bottom', end: 'bottom top', onToggle: (s) => { hero.classList.toggle('is-live', s.isActive); s.isActive ? spin.play() : spin.pause(); } });
      // pinned: the photo opens from under "retreat" to full bleed
      const img = $('img', frame), copy = $('.hero-copy', hero), cap = $('.hero-cap', hero);
      const ft = () => parseFloat(getComputedStyle(frame).getPropertyValue('--ft')) || hero.offsetHeight * .35;
      const fb = () => parseFloat(getComputedStyle(hero).getPropertyValue('--fb')) || 30;
      const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: hero, start: 'top top', end: () => '+=' + Math.round(innerHeight * 1.1), pin: true, scrub: true, invalidateOnRefresh: true,
        onUpdate: (s) => { hero.classList.toggle('is-full', s.progress > .5); } } });
      tl.fromTo(frame, { clipPath: () => `inset(${ft()}px ${word.offsetLeft}px ${fb()}px ${word.offsetLeft}px)` }, { clipPath: 'inset(0px 0px 0px 0px)', duration: 1 }, 0);
      if (img) tl.fromTo(img, { scale: 1 }, { scale: 1.12, duration: 1 }, 0);
      if (copy) tl.to(copy, { y: () => -innerHeight * .06, duration: 1 }, 0);
      if (cap) tl.to(cap, { autoAlpha: 0, duration: .3 }, 0);
    }

    // headlines rise through line masks
    if (window.SplitText) init('[data-lines]', (el) => { if (!below(el)) return;
      SplitText.create(el, { type: 'lines', mask: 'lines', autoSplit: true, onSplit: (self) => gsap.from(self.lines, { yPercent: 105, duration: 1.2, ease: 'expo.out', stagger: .09, scrollTrigger: { trigger: el, start: 'top 88%', once: true } }) }); });

    // the headline paragraph firms up line by line, light to regular (Reddit Sans weight axis)
    if (window.SplitText) init('[data-stretch]', (el) => SplitText.create(el, { type: 'lines', autoSplit: true,
      onSplit: (self) => gsap.timeline({ defaults: { ease: 'none', duration: 1 }, scrollTrigger: { trigger: el, start: 'top 90%', end: 'bottom 60%', scrub: true } })
        .fromTo(self.lines, { fontWeight: 200, opacity: .15 }, { fontWeight: 400, opacity: 1, stagger: .45 }) }));

    init('[data-reveal]', (el) => { if (!below(el)) return; gsap.set(el, { y: 36, autoAlpha: 0 });
      ScrollTrigger.create({ trigger: el, start: 'top 90%', once: true, onEnter: () => gsap.to(el, { y: 0, autoAlpha: 1, duration: 1.1, ease: 'expo.out', clearProps: 'transform' }) }); });

    // rules draw across
    init('[data-rule]', (el) => { if (!below(el)) return; gsap.fromTo(el, { '--rule': 0 }, { '--rule': 1, ease: 'none', scrollTrigger: { trigger: el, start: 'top 95%', end: 'top 60%', scrub: true } }); });

    // the ruler: the lost ground sweeps from the 1875 edge back to the 1990s edge
    init('.desk .ruler', (r) => {
      const cover = $('.r-cover', r), late = $$('.r-late', r);
      const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: r, start: 'top 85%', end: 'top 40%', scrub: true } });
      tl.fromTo(cover, { scaleX: 1 }, { scaleX: 0, duration: 1, transformOrigin: '0% 50%' }, 0).fromTo(late, { opacity: 0 }, { opacity: 1, duration: .25 }, .8);
    });

    // survey plans open from four sides (Wayfind gallery)
    const from = { left: 'inset(0% 100% 0% 0%)', right: 'inset(0% 0% 0% 100%)', top: 'inset(0% 0% 100% 0%)', bottom: 'inset(100% 0% 0% 0%)' };
    const shift = { left: [14, 0], right: [-14, 0], top: [0, 14], bottom: [0, -14] };
    init('[data-open]', (ph) => { const dir = from[ph.dataset.open] ? ph.dataset.open : 'bottom', img = $('img', ph);
      const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: ph, start: 'top 92%', end: 'top 45%', scrub: true } });
      tl.fromTo(ph, { clipPath: from[dir] }, { clipPath: 'inset(0% 0% 0% 0%)' }, 0);
      if (img) tl.fromTo(img, { xPercent: shift[dir][0], yPercent: shift[dir][1], scale: 1.2 }, { xPercent: 0, yPercent: 0, scale: 1 }, 0); });

    // timeline rows: photos open from a slit, years slide in (Wayfind agent rows)
    init('.step', (row) => { const ph = $('.step-ph', row), img = ph && $('img', ph), yr = $('.step-yr', row);
      const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: row, start: 'top 94%', end: 'top 45%', scrub: true } });
      if (ph) tl.fromTo(ph, { clipPath: 'inset(49.5% 0% 49.5% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)' }, 0);
      if (img) tl.fromTo(img, { scale: 1.35 }, { scale: 1 }, 0);
      if (yr) tl.fromTo(yr, { xPercent: -10, autoAlpha: .15 }, { xPercent: 0, autoAlpha: 1, duration: .7 }, 0); });

    // survey cards rise in a stagger
    init('.cards', (list) => { const cards = $$('.card-body', list); if (!below(list)) return; gsap.set(cards, { y: 28, autoAlpha: 0 });
      ScrollTrigger.create({ trigger: list, start: 'top 80%', once: true, onEnter: () => gsap.to(cards, { y: 0, autoAlpha: 1, duration: 1.1, ease: 'expo.out', stagger: .1, clearProps: 'transform' }) }); });

    // closing: the frame widens to full bleed, the photo drifts
    init('.closing', (sec) => { const fr = $('.closing-frame', sec);
      gsap.fromTo(fr, { '--cm': () => getComputedStyle(root).getPropertyValue('--m') }, { '--cm': '0px', ease: 'none', scrollTrigger: { trigger: sec, start: 'top bottom', end: 'top 30%', scrub: true } });
      gsap.fromTo(fr, { '--shift': '-60px' }, { '--shift': '60px', ease: 'none', scrollTrigger: { trigger: sec, start: 'top bottom', end: 'bottom top', scrub: true } }); });

    ScrollTrigger.refresh();
  };
  if (document.fonts && document.fonts.status !== 'loaded') document.fonts.ready.then(run); else run();
});
