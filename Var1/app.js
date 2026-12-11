/* The Moving Bluff · Chapter 3 · Variant A2 "Solstice"
   1. Scroll scene: sunset → dusk → night over the bluff (one GSAP timeline, 0 → 1).
      Desktop scrubs it with ScrollTrigger; phone drives it from the first five swipes.
   2. Landing layer (desktop): hero fade, story captions, glass nav, section reveals.
   3. "Run the century": canvas illustration of the edge retreating in slumps, 1875–1993.
   4. Milestones: sticky year odometer, rail fill, cards light at the reading line.
   5. Distance ruler, site-plan stepper, phone swipe UI.
   Choreography after the Solstice / Dusk Valley parallax (instalanding.ai, after isladjan);
   scene artwork is original (tools/build_scene.py). */

(() => {
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const phoneMQ = window.matchMedia("(max-width: 760px)");
  const hasGsap = typeof window.gsap !== "undefined";
  const NS = "http://www.w3.org/2000/svg";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  /* =========================================================
     1. SCROLL SCENE
     ========================================================= */
  let master = null;
  const sceneSvg = $("svg.parallax");
  const frameScene = () => { if (sceneSvg) { sceneSvg.setAttribute("viewBox", (phoneMQ.matches && sceneSvg.dataset.vbp) || sceneSvg.dataset.vb || "0 0 750 500"); sceneSvg.setAttribute("preserveAspectRatio", phoneMQ.matches ? "xMinYMax slice" : "xMidYMax slice"); } };
  frameScene(); phoneMQ.addEventListener("change", frameScene);
  if (hasGsap && $("svg.parallax")) {
    gsap.registerPlugin(ScrollTrigger);
    master = gsap.timeline({ paused: true, defaults: { ease: "none" } });
    const T = master;
    if (sceneSvg.classList.contains("db")) {
      /* Var1 test, dry-brush scene: the sun sets, the survey lines draw in, the edge breaks off in three pieces,
         the lamp comes on at dusk, then the light station is rolled back in three legs (1993). */
      const edge = [-76, -134, -192];
      T.to("#db-sun", { y: 160, duration: .62 }, 0);
      T.to("#db-clouds", { x: -140, duration: 1 }, 0);
      T.to("#db-sea", { y: 10, duration: 1 }, 0);
      T.to("#db-land", { y: 22, duration: 1 }, 0);
      T.to("#db-lampwrap", { y: 22, duration: 1 }, 0);
      T.to("#db-scrub", { y: 90, duration: 1 }, 0);
      T.to("#db-survey-clip", { attr: { width: 422 }, duration: .24 }, .14);
      [.42, .49, .56].forEach((t, i) => {
        T.to(`#db-chunk${i + 1}`, { y: 460, x: 40, rotation: 14 + i * 5, transformOrigin: "50% 0%", opacity: 0, duration: .09, ease: "power2.in" }, t);
        T.to("#db-mark", { x: edge[i], duration: .03, ease: "power1.inOut" }, t + .06);
      });
      T.to("#db-dusk", { opacity: .5, duration: .3 }, .58);
      T.fromTo("#db-lamp", { opacity: 0 }, { opacity: 1, duration: .06 }, .64);
      [[.84, -40], [.885, -80], [.93, -120]].forEach(([t, x]) => T.to(["#db-station", "#db-lamp"], { x, duration: .035, ease: "power1.inOut" }, t));
      T.to({}, { duration: .03 }, .97);
      if (!reduce) {
        gsap.to("#db-glow", { scale: 1.25, transformOrigin: "50% 50%", duration: 1.2, yoyo: true, repeat: -1, ease: "sine.inOut" });
        gsap.to("#db-mark image", { opacity: .45, duration: .7, yoyo: true, repeat: -1, ease: "sine.inOut" });
      }
    } else {

    // starting states
    gsap.set("#bg_grad", { attr: { cy: -50 } });
    gsap.set("#scene3", { visibility: "visible" });
    gsap.set("#bg2", { y: 620 });
    gsap.set(["#n-sea", "#n-moon"], { y: 420 });
    gsap.set("#n-3", { y: 500 }); gsap.set("#n-2", { y: 520 }); gsap.set("#n-1", { y: 640 });
    gsap.set("#fstar", { x: 820, y: 30, opacity: 0 });
    gsap.set("#beamL", { opacity: 0 });
    gsap.set("#lampGlow", { opacity: 0 });
    gsap.set("#gulls1", { opacity: 1 });

    /* Scene 1 · sunset: the coast sinks away in depth (0 → .45) */
    T.to("#s1-b1", { y: 330, x: -70, duration: .45, ease: "power1.in" }, 0);
    T.to("#s1-w3", { y: 280, duration: .45, ease: "power1.in" }, 0);
    T.to("#s1-w2", { y: 220, x: 40, duration: .45 }, .02);
    T.to("#s1-b2", { y: 190, x: -30, duration: .45 }, .03);
    T.to("#s1-b3", { y: 150, x: 24, duration: .45 }, .03);
    T.to("#s1-w1", { y: 120, duration: .45 }, .03);
    T.to(["#s1-sea", "#glint", "#s1-shore"], { y: 95, duration: .45 }, .03);
    // a chunk of the edge in front of the lighthouse lets go
    // clouds part (0 → .7)
    T.to("#cloud1", { x: -520, duration: .7 }, 0);
    T.to("#cloud2", { x: 900, duration: .7 }, 0);
    T.to("#cloud3", { x: -900, duration: .7 }, 0);
    T.to("#cloud4", { x: 700, y: 25, duration: .7 }, 0);
    // gulls cross (.15 → .6)
    T.to("#gulls1", { x: 640, y: -230, duration: .45, ease: "power2.out" }, .15);
    // the sun sets into the sea (.01 → .42)
    T.to("#bg_grad", { attr: { cy: 330 }, duration: .41 }, .01);
    T.to("#bg_grad stop:nth-child(2)", { attr: { offset: .15 }, duration: .41 }, .01);
    T.to("#bg_grad stop:nth-child(3)", { attr: { offset: .18 }, duration: .41 }, .01);
    T.to("#bg_grad stop:nth-child(4)", { attr: { offset: .25 }, duration: .41 }, .01);
    T.to("#bg_grad stop:nth-child(5)", { attr: { offset: .46 }, duration: .41 }, .01);
    T.to("#bg_grad stop:nth-child(6)", { attr: { "stop-color": "#FF9171" }, duration: .41 }, .01);

    /* Scene 2 · dusk: dark swells and a near headland rise from below (.15 → .40) */
    T.fromTo("#s2-1", { y: 520 }, { y: 0, duration: .22 }, .15);
    T.fromTo("#s2-2", { y: 560 }, { y: 0, duration: .22 }, .17);
    T.fromTo("#s2-3", { y: 700 }, { y: 0, duration: .22 }, .19);
    T.fromTo("#s2-4", { y: 760 }, { y: 0, duration: .22 }, .21);
    T.fromTo("#s2-5", { y: 900 }, { y: 0, duration: .22 }, .23);
    // a flock bursts out of the low sun (.40 → .68)
    gsap.set("#gulls2", { transformOrigin: "50% 50%" });
    T.fromTo("#gulls2", { opacity: 1, y: 160, scale: 0 }, { y: -40, scale: 1, duration: .28, ease: "power3.out" }, .40);
    if (!reduce) T.call(() => {
      $$("#gulls2 path").forEach((p, i) => gsap.to(p, { scaleY: .3, transformOrigin: "50% 50%", yoyo: true, repeat: 9, duration: .15, delay: .2 + i / 20 }));
    }, null, .41);
    // the sun swells and the sky deepens (.40 → 1)
    T.to("#sun", { attr: { offset: 1.4, "stop-color": "#ffe27a" }, duration: .6 }, .40);
    T.to("#bg_grad stop:nth-child(2)", { attr: { offset: .7 }, duration: .6 }, .40);
    T.to("#bg_grad stop:nth-child(6)", { attr: { "stop-color": "#45224A" }, duration: .6 }, .40);
    T.to("#dusk1", { attr: { "stop-color": "#623951" }, duration: .6 }, .40);
    T.to("#dusk2", { attr: { "stop-color": "#261F36" }, duration: .6 }, .40);
    T.to("#sea1", { attr: { "stop-color": "#6b3f6a" }, duration: .3 }, .40);
    T.to("#sea2", { attr: { "stop-color": "#2b2350" }, duration: .3 }, .40);

    /* Transition · the night sky rises over the dusk (.58 → .85) */
    T.to("#s2-5", { y: -620, scale: 1.4, opacity: 0, svgOrigin: "64 404.5", duration: .35 }, .60);
    T.to("#bg_grad", { attr: { cy: -80 }, duration: .3 }, .60);
    T.fromTo("#bg2", { opacity: 0 }, { y: 0, opacity: 1, duration: .27 }, .58);

    /* Scene 3 · night: the bluff and the light rise, stars, a falling star (.68 → 1) */
    T.to(["#n-sea", "#n-moon"], { y: 0, duration: .2 }, .66);
    T.to("#n-3", { y: 0, duration: .2 }, .68);
    T.to("#n-2", { y: 0, duration: .2, ease: "power2.out" }, .70);
    T.to("#n-1", { y: 0, duration: .2 }, .73);
    T.fromTo("#stars", { opacity: 0, y: 120 }, { opacity: .8, y: 0, duration: .2 }, .70);
    T.to("#lampGlow", { opacity: 1, duration: .06 }, .78);
    T.to("#beamL", { opacity: .55, duration: .06 }, .80);
    T.set("#fstar", { opacity: 1 }, .70);
    T.to("#fstar", { x: 60, y: 210, duration: .18, ease: "power2.out" }, .70);
    T.set("#fstar", { opacity: 0 }, .885);
    // 1993: the light is rolled back from the edge, in three legs
    T.to("#lighthouse-night", { x: -28, duration: .035, ease: "power1.inOut" }, .84);
    T.to("#lighthouse-night", { x: -56, duration: .035, ease: "power1.inOut" }, .885);
    T.to("#lighthouse-night", { x: -84, duration: .035, ease: "power1.inOut" }, .93);
    T.to({}, { duration: .03 }, .97); // pad the timeline to exactly 1

    // ambient loops (off under reduced motion; the reader still drives the scene)
    if (!reduce) {
      gsap.to("#beamL", { scaleX: -1, transformOrigin: "0% 50%", duration: 3.6, ease: "sine.inOut", yoyo: true, repeat: -1 });
      $$("#stars circle").forEach((c, i) => { if (i % 6 === 0) gsap.fromTo(c, { opacity: .3 }, { opacity: 1, duration: .3, repeat: -1, repeatDelay: .6 + (i % 5) * .4 }); });
      $$("#glint rect").forEach((r, i) => gsap.to(r, { opacity: .1, duration: .8 + i * .13, yoyo: true, repeat: -1, ease: "sine.inOut" }));
      gsap.to("#lampGlow", { scale: 1.25, transformOrigin: "50% 50%", duration: 1.2, yoyo: true, repeat: -1, ease: "sine.inOut" });
    }

    }

    /* ---------- desktop: scroll drives the scene ---------- */
    const mm = gsap.matchMedia();
    mm.add("(min-width: 761px)", () => {
      ScrollTrigger.create({ animation: master, trigger: ".scrollElement", start: "top top", end: "bottom bottom", scrub: 2 });

      gsap.to(".hero", { autoAlpha: 0, y: -80, ease: "none", scrollTrigger: { trigger: ".scrollElement", start: "top top", end: "9% top", scrub: 1 } });

      const caption = (sel, start, end) => {
        const tl = gsap.timeline({ scrollTrigger: { trigger: ".scrollElement", start, end, scrub: 1 } });
        tl.fromTo(sel, { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: .3 })
          .to(sel, { autoAlpha: 1, duration: .4 })
          .to(sel, { autoAlpha: 0, y: -40, duration: .3 });
      };
      caption("#cap1", "16% top", "38% top");
      caption("#cap2", "44% top", "64% top");
      caption("#cap3", "76% top", "96% top");

      const nav = $("#nav");
      ScrollTrigger.create({ start: 140, end: "max", onToggle: (self) => nav.classList.toggle("solid", self.isActive) });
      // Over the paper chapter the bar turns paper too, instead of a near-black strip
      const content = $("main.content");
      const onPaper = () => nav.classList.toggle("on-paper", content.getBoundingClientRect().top <= nav.offsetHeight);
      addEventListener("scroll", onPaper, { passive: true }); onPaper();

      if (!reduce) $$(".reveal").forEach((el) => {
        gsap.from(el, { y: 36, opacity: 0, duration: .9, ease: "power2.out", scrollTrigger: { trigger: el, start: "top 88%", once: true } });
      });
      window.onbeforeunload = () => window.scrollTo(0, 0);
    });

    if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => ScrollTrigger.refresh());
  }

  /* =========================================================
     2. DISTANCE RULER (1.75 px per foot in the 560-wide drawing)
     ========================================================= */
  function ruler(mobile) {
    const o = mobile ? 30 : 0, H = mobile ? 300 : 222, g = 118 + o, id = mobile ? "m" : "d";
    const hatch = [];
    for (let x = 82; x < 552; x += 7) hatch.push(`M${x} ${g + 40}L${x + 40} ${g}`);
    const lostText = mobile ? "Nearly 250 ft lost" : "Nearly 250 ft lost to erosion";
    const lostW = mobile ? 230 : 298, lostX = 122 + (430 - lostW) / 2;
    const s0 = mobile ? 40 : 22, s1 = mobile ? 70 : 52;
    return `<svg viewBox="0 0 560 ${H}" xmlns="${NS}" aria-hidden="true" focusable="false">
  <defs><clipPath id="lost-${id}"><rect x="122" y="${g}" width="430" height="40"/></clipPath></defs>
  <rect x="0" y="${g}" width="122" height="40" fill="#3a2a4a"/>
  <g clip-path="url(#lost-${id})"><path d="${hatch.join("")}" stroke="#a39cbc" stroke-opacity=".45" stroke-width="1.2" fill="none"/></g>
  <rect x="122" y="${g}" width="430" height="40" fill="none" stroke="#a39cbc" stroke-opacity=".5"/>
  <path d="M0 ${g}H122" stroke="#ece8f5" stroke-width="2"/>
  <path d="M552 ${g - 46}V${g + 40}" stroke="#a39cbc" stroke-width="1.5"/>
  <path d="M162 ${g}V${g + 58}" stroke="#a39cbc" stroke-width="1.5"/>
  <path d="M122 ${g - 46}V${g + 40}" stroke="#fd75a8" stroke-width="3"/>
  <g fill="#191628" stroke="#ece8f5" stroke-width="1.96" stroke-linejoin="round">
    <path d="M17 ${g}L19.5 ${g - 45}H32.5L35 ${g}Z"/><rect x="18" y="${g - 56}" width="16" height="11"/><path d="M14 ${g - 56}L26 ${g - 66}L38 ${g - 56}Z"/>
  </g>
  <rect x="${lostX}" y="${g + 9}" width="${lostW}" height="${mobile ? 24 : 23}" fill="#191628"/>
  <text class="r-lost" x="337" y="${g + (mobile ? 28 : 26)}" text-anchor="middle">${lostText.toUpperCase()}</text>
  <text class="r-num" x="546" y="${s0}" text-anchor="end" fill="#c9b8f0">300+ ft</text>
  <text class="r-sub" x="546" y="${s1}" text-anchor="end">1875, as built</text>
  <text class="r-num" x="130" y="${s0}" fill="#fd75a8">55 ft</text>
  <text class="r-sub" x="130" y="${s1}">The 1990s</text>
  <text class="r-num" x="170" y="${g + (mobile ? 88 : 66)}" fill="#c9b8f0">75–80 ft</text>
  <text class="r-sub" x="170" y="${g + (mobile ? 114 : 94)}">1983</text>
  <g stroke="#ece8f5" stroke-width="1.5"><path d="M377 ${H - 14}H552M377 ${H - 19}V${H - 9}M552 ${H - 19}V${H - 9}"/></g>
  <text class="r-sub" x="369" y="${H - 6}" text-anchor="end">100 ft</text>
  <text class="r-sub" x="0" y="${H - 6}">Drawn to scale</text>
</svg>`;
  }
  // Desktop: drawn straight on the paper (Var1 paper mockup, Dec 2026). 2.6 px per foot; the pink line marks only the 1990s edge.
  function rulerPaper() {
    const hatch = [];
    for (let x = 315; x <= 945; x += 9) hatch.push(`M${x + 14} 122L${x} 150`);
    const D = 'font-family="Space Grotesk, Inter, sans-serif" font-weight="500"', I = 'font-family="Inter, system-ui, sans-serif"', M = 'font-family="JetBrains Mono, ui-monospace, monospace"';
    return `<svg viewBox="90 -14 880 224" xmlns="${NS}" aria-hidden="true" focusable="false">
  <defs><clipPath id="lost-p"><rect x="323" y="120" width="637" height="32"/></clipPath></defs>
  <rect x="100" y="120" width="223" height="32" fill="#8e5a7c"/>
  <rect x="323" y="120" width="637" height="32" fill="#f3d3c4"/>
  <g clip-path="url(#lost-p)"><path d="${hatch.join("")}" stroke="#c97b8c" stroke-width="1" fill="none"/></g>
  <rect x="173" y="74" width="14" height="46" fill="#2a1a2c"/><path d="M171 74H189L180 62Z" fill="#2a1a2c"/><rect x="175" y="80" width="10" height="8" fill="#f2c14e"/>
  <path d="M323 50V164" stroke="#d9507a" stroke-width="3"/>
  <path d="M382.8 80V164" stroke="#4a2a4e" stroke-dasharray="3 3"/>
  <path d="M960 50V164" stroke="#2a1a2c" stroke-dasharray="3 3"/>
  <path d="M180 182H440M180 176V188M440 176V188" stroke="#8a7480"/>
  <text x="333" y="20" ${D} font-size="28" fill="#d9507a">55 ft</text>
  <text x="333" y="42" ${I} font-size="14" fill="#5a4654">the 1990s</text>
  <text x="391" y="82" ${I} font-size="14" font-weight="500" fill="#4a2a4e">75–80 ft · 1983</text>
  <text x="842" y="20" ${D} font-size="28" fill="#2a1a2c">300+ ft</text>
  <text x="842" y="42" ${I} font-size="14" fill="#5a4654">1875, as built</text>
  <text x="503" y="178" ${M} font-size="12" fill="#4a2a4e">nearly 250 ft lost to erosion</text>
  <text x="180" y="202" ${M} font-size="11" fill="#8a7480">100 ft</text>
</svg>`;
  }
  $$("[data-ruler]").forEach((el) => { el.innerHTML = el.dataset.ruler === "mobile" ? ruler(true) : rulerPaper(); });

  /* =========================================================
     3. RUN THE CENTURY (canvas)
     ========================================================= */
  // Measured loss at the property's southwest corner (NPS 1988): 66 ft by 1909, 197 by 1950, 262 by 1988.
  const INTERVALS = [
    { from: 1875, to: 1909, lost: 66, rate: 1.9, n: 4 },
    { from: 1909, to: 1950, lost: 131, rate: 3.2, n: 8 },
    { from: 1950, to: 1988, lost: 66, rate: 1.7, n: 4 },
  ];
  function seeded(seed) { return () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }
  const rnd = seeded(1875);
  const SLUMPS = [];
  INTERVALS.forEach((iv) => {
    const w = Array.from({ length: iv.n }, () => .4 + rnd()); const sum = w.reduce((a, b) => a + b, 0);
    const years = Array.from({ length: iv.n }, () => iv.from + 1 + rnd() * (iv.to - iv.from - 2)).sort((a, b) => a - b);
    let acc = 0;
    w.forEach((x, i) => { const ft = i === iv.n - 1 ? iv.lost - acc : Math.round(iv.lost * x / sum); acc += ft; SLUMPS.push({ year: years[i], ft }); });
  });
  const lostAt = (y) => SLUMPS.reduce((a, s) => a + (s.year <= y ? s.ft : 0), 0);
  const slumpsAt = (y) => SLUMPS.filter((s) => s.year <= y).length;
  const rateAt = (y) => (INTERVALS.find((iv) => y < iv.to) || INTERVALS[2]).rate;

  function century(root) {
    root.innerHTML = `
      <canvas class="cv-canvas" aria-hidden="true"></canvas>
      <div class="cv-hud">
        <span class="c tl"></span><span class="c tr"></span><span class="c bl"></span><span class="c br"></span>
        <div class="cv-status"><span class="cv-live"><i></i>Run the century</span><span class="cv-phase" data-k="phase">Standby</span></div>
        <dl class="cv-tele">
          <div><dt>Year</dt><dd data-k="year">1875</dd></div>
          <div><dt>Rate</dt><dd data-k="rate">—</dd></div>
          <div><dt>Lost, SW corner</dt><dd data-k="lost">0 ft</dd></div>
          <div><dt>Slumps</dt><dd data-k="slumps">0</dd></div>
          <div class="q"><dt>Lighthouse</dt><dd data-k="lh">In place</dd></div>
        </dl>
        <div class="cv-foot">
          <div class="cv-trace-wrap"><div class="cv-trace-head"><span>Ground lost</span><span data-k="t">1875</span></div><canvas class="cv-trace" aria-hidden="true"></canvas></div>
          <button class="cv-restart" type="button" aria-label="Run the century again">
            <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/></svg>Run again</button>
        </div>
      </div>`;
    // Desktop sits on the paper chapter (Dec 2026): dusk sky in the hero tints. Phone keeps the night palette.
    const paper = !!root.closest(".content, .ph-paper");
    const P = paper ? {
      sky: ["#f6dccb", "#eeb39a"], sun: "#f2c14e", stars: false,
      sea: ["#5a3558", "#2e1f38"], wave: (j) => `rgba(248,238,228,${.32 - j * .06})`,
      ghost: "rgba(42,26,44,.32)", ghostTxt: "#4a2a4e", e1875: "rgba(42,26,44,.6)", e1875Txt: "#2a1a2c", e1875Label: "1875 edge",
      bluff: ["#c97b8c", "#a86680", "#8e5a7c"], strata: "rgba(42,26,44,.09)", turf: "#4a2a4e", chip: "#a8607a",
      bar: "rgba(42,26,44,.7)", barTxt: "#2a1a2c", barFont: '500 13px "Space Grotesk", sans-serif',
      lhFill: "#2a1a2c", lhStroke: null, glowOp: "source-over", track: "rgba(74,42,78,.7)",
      grid: "rgba(42,26,44,.08)", trLine: ["#8e5a7c", "#4a2a4e"], trFill: ["rgba(142,90,124,.28)", "rgba(142,90,124,0)"]
    } : {
      sky: null, sun: null, stars: true,
      sea: ["#3a2f63", "#120e22"], wave: (j) => `rgba(201,184,240,${.22 - j * .04})`,
      ghost: "rgba(201,184,240,.35)", ghostTxt: "rgba(201,184,240,.7)", e1875: "rgba(245,197,78,.45)", e1875Txt: "rgba(245,197,78,.8)", e1875Label: "1875 EDGE",
      bluff: ["#b86f80", "#70375a", "#2b2850"], strata: "rgba(255,255,255,.06)", turf: "#2e1f3d", chip: "#d98981",
      bar: "rgba(236,232,245,.55)", barTxt: "#ece8f5", barFont: '600 12px "Space Grotesk", sans-serif',
      lhFill: "#0e0a1a", lhStroke: "rgba(236,232,245,.75)", glowOp: "lighter", track: "rgba(245,197,78,.6)",
      grid: "rgba(255,255,255,.06)", trLine: ["rgba(143,116,224,.6)", "#fd75a8"], trFill: ["rgba(253,117,168,.28)", "rgba(253,117,168,0)"]
    };
    const cv = $(".cv-canvas", root), ctx = cv.getContext("2d");
    const tr = $(".cv-trace", root), tctx = tr.getContext("2d");
    const out = {}; $$("[data-k]", root).forEach((el) => (out[el.dataset.k] = el));
    let W = 0, H = 0, dpr = 1, t0 = null, raf = null, visible = false, last = 0, clock = 0;
    const parts = []; let fired = 0;
    const T_START = .6, T_YEARS = 7, T_HOLD = .9, T_MOVE = 3.2;
    const yearAt = (el) => el < T_START ? 1875 : Math.min(1988, 1875 + (el - T_START) / T_YEARS * 113);

    function resize() {
      const r = root.getBoundingClientRect(); W = r.width; H = r.height; dpr = Math.min(2, window.devicePixelRatio || 1);
      cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const tb = tr.getBoundingClientRect(); tr.width = tb.width * dpr; tr.height = tb.height * dpr; tctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      if (!raf) draw(0);
    }
    function state() {
      const el = reduce ? 99 : t0 == null ? 0 : (performance.now() - t0) / 1000;
      const year = yearAt(el);
      const moveT = Math.max(0, Math.min(1, (el - T_START - T_YEARS - T_HOLD) / T_MOVE));
      // three legs: move during thirds with pauses
      const leg = (u) => { const k = Math.min(2, Math.floor(u * 3)), f = (u * 3 - k); const e = Math.min(1, f / .75); return (k + (1 - Math.cos(Math.PI * e)) / 2) / 3; };
      const move = moveT >= 1 ? 1 : leg(moveT);
      const phase = t0 == null && !reduce ? "Standby" : el < T_START ? "1875 · As built" : year < 1988 ? `${INTERVALS.find((iv) => year < iv.to).from}–${INTERVALS.find((iv) => year < iv.to).to} · ${rateAt(year)} ft/yr${year >= 1909 && year < 1950 ? " · fastest" : ""}`
        : moveT <= 0 ? "1988 · Survey" : moveT < 1 ? "1993 · Rolling back" : "1993 · Moved";
      return { el, year, move, moveT, phase };
    }
    function draw(dt) {
      const st = state(); ctx.clearRect(0, 0, W, H);
      const k = (W * .72) / 330;                      // px per foot
      const gY = H * .5, seaY = H * .78;
      const lh0 = W * .1, lhX = lh0 - st.move * 245 * k * .35; // rolled back (compressed so it stays in frame)
      const lost = Math.min(262, lostAt(st.year));
      const edgeX = lh0 + (300 - lost * (245 / 262)) * k;
      if (P.sky) { // dusk sky, sun low on the horizon behind the sea
        const kg = ctx.createLinearGradient(0, 0, 0, seaY); kg.addColorStop(0, P.sky[0]); kg.addColorStop(1, P.sky[1]);
        ctx.fillStyle = kg; ctx.fillRect(0, 0, W, seaY);
        ctx.fillStyle = P.sun; ctx.beginPath(); ctx.arc(W * .84, seaY + H * .02, H * .1, 0, Math.PI * 2); ctx.fill();
      }
      if (P.stars) { // stars
        ctx.fillStyle = "rgba(255,255,255,.5)";
        for (let i = 0; i < 26; i++) { const x = (i * 97 % 100) / 100 * W, y = (i * 53 % 100) / 100 * gY * .8; ctx.globalAlpha = .25 + .25 * Math.sin(clock * 2 + i); ctx.fillRect(x, y, 1.4, 1.4); }
        ctx.globalAlpha = 1;
      }
      // sea
      const sg = ctx.createLinearGradient(0, seaY, 0, H); sg.addColorStop(0, P.sea[0]); sg.addColorStop(1, P.sea[1]);
      ctx.fillStyle = sg; ctx.fillRect(0, seaY, W, H - seaY);
      for (let j = 0; j < 4; j++) {
        ctx.beginPath(); const yy = seaY + 6 + j * 10;
        for (let x = 0; x <= W; x += 8) { const y = yy + Math.sin(x / 26 + clock * (1.2 + j * .3) + j) * 2.2; x ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
        ctx.strokeStyle = P.wave(j); ctx.lineWidth = 1; ctx.stroke();
      }
      // survey ghost edges
      [[1909, 66], [1950, 197], [1988, 262]].forEach(([y, l]) => {
        if (st.year < y) return; const x = lh0 + (300 - l * (245 / 262)) * k;
        ctx.setLineDash([3, 4]); ctx.strokeStyle = P.ghost; ctx.beginPath(); ctx.moveTo(x, gY - 18); ctx.lineTo(x, seaY); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = P.ghostTxt; ctx.font = '500 10px "JetBrains Mono", monospace'; ctx.fillText(String(y), x + 4, seaY - 6);
      });
      const x1875 = lh0 + 300 * k;
      ctx.setLineDash([3, 4]); ctx.strokeStyle = P.e1875; ctx.beginPath(); ctx.moveTo(x1875, gY - 18); ctx.lineTo(x1875, seaY); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = P.e1875Txt; ctx.font = '500 10px "JetBrains Mono", monospace'; ctx.fillText(P.e1875Label, x1875 - 62, gY - 36);
      // bluff (clay strata)
      const faceW = (seaY - gY) * .38;
      ctx.beginPath(); ctx.moveTo(-10, gY); ctx.lineTo(edgeX, gY);
      const jag = [0, .12, .08, .22, .18, .35, .3, .5, .46, .7, .64, .86, .82, 1];
      jag.forEach((u, i) => ctx.lineTo(edgeX + u * faceW + (i % 2 ? 3 : -2), gY + (i / (jag.length - 1)) * (seaY - gY)));
      ctx.lineTo(edgeX + faceW + 30, seaY + 4); ctx.lineTo(edgeX + faceW + 30, H); ctx.lineTo(-10, H); ctx.closePath();
      const cg = ctx.createLinearGradient(0, gY, 0, seaY); cg.addColorStop(0, P.bluff[0]); cg.addColorStop(.5, P.bluff[1]); cg.addColorStop(1, P.bluff[2]);
      ctx.fillStyle = cg; ctx.fill();
      ctx.save(); ctx.clip();
      for (let i = 1; i < 7; i++) { ctx.beginPath(); const y = gY + i * (seaY - gY) / 7; ctx.moveTo(0, y); ctx.lineTo(W, y + Math.sin(i) * 3); ctx.strokeStyle = P.strata; ctx.stroke(); }
      ctx.restore();
      ctx.fillStyle = P.turf; ctx.fillRect(-10, gY - 2, edgeX + 10, 3); // turf line
      // slump particles
      while (fired < SLUMPS.length && SLUMPS[fired].year <= st.year && !reduce) {
        const n = 14 + SLUMPS[fired].ft;
        for (let i = 0; i < n; i++) parts.push({ x: edgeX + Math.random() * 18, y: gY + Math.random() * 20, vx: 10 + Math.random() * 40, vy: -10 + Math.random() * 20, s: 1 + Math.random() * 2.6, life: 1 });
        fired++;
      }
      if (reduce) fired = SLUMPS.length;
      for (let i = parts.length - 1; i >= 0; i--) {
        const p = parts[i]; p.vy += 220 * dt; p.x += p.vx * dt; p.y += p.vy * dt; if (p.y > seaY) { p.life -= dt * 2.5; p.vy *= .2; p.vx *= .9; }
        if (p.life <= 0) { parts.splice(i, 1); continue; }
        ctx.globalAlpha = Math.max(0, p.life); ctx.fillStyle = P.chip; ctx.fillRect(p.x, p.y, p.s, p.s);
      }
      ctx.globalAlpha = 1;
      // distance bar between lighthouse and edge
      const barY = gY - 44; ctx.strokeStyle = P.bar; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(lhX + 8, barY); ctx.lineTo(edgeX, barY); ctx.moveTo(edgeX, barY - 5); ctx.lineTo(edgeX, barY + 5); ctx.stroke();
      const label = st.year <= 1875.01 && st.moveT <= 0 ? "300+ ft" : st.year >= 1988 && st.moveT <= 0 ? "55 ft by the 1990s" : st.moveT >= 1 ? "Moved about 250 ft inland" : "";
      if (label) { ctx.fillStyle = P.barTxt; ctx.font = P.barFont; ctx.fillText(label, Math.min(edgeX - 4, Math.max(lhX + 14, (lhX + edgeX) / 2 - 30)), barY - 8); }
      // lighthouse (house + tower), lantern glow
      const s = Math.max(.7, Math.min(1.2, W / 600));
      ctx.save(); ctx.translate(lhX, gY - 1); ctx.scale(s, s);
      ctx.fillStyle = P.lhFill; ctx.strokeStyle = P.lhStroke || P.lhFill; ctx.lineWidth = 1.2 / s;
      ctx.beginPath(); ctx.moveTo(-34, 0); ctx.lineTo(-34, -16); ctx.lineTo(-23, -28); ctx.lineTo(-12, -16); ctx.lineTo(-4, -16); ctx.lineTo(-4, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-5, 0); ctx.lineTo(-3.6, -36); ctx.lineTo(3.6, -36); ctx.lineTo(5, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.fillRect(-3, -42, 6, 6);
      const glow = ctx.createRadialGradient(0, -39, 0, 0, -39, 22); glow.addColorStop(0, "rgba(255,246,207,.95)"); glow.addColorStop(.35, "rgba(245,197,78,.5)"); glow.addColorStop(1, "rgba(245,197,78,0)");
      ctx.globalCompositeOperation = P.glowOp; ctx.globalAlpha = .7 + .3 * Math.sin(clock * 3); ctx.fillStyle = glow; ctx.beginPath(); ctx.arc(0, -39, 22, 0, Math.PI * 2); ctx.fill();
      ctx.restore(); ctx.globalAlpha = 1; ctx.globalCompositeOperation = "source-over";
      // rolling track marks
      if (st.moveT > 0) { ctx.strokeStyle = P.track; ctx.setLineDash([2, 3]); ctx.beginPath(); ctx.moveTo(lhX, gY + 3); ctx.lineTo(lh0, gY + 3); ctx.stroke(); ctx.setLineDash([]); }
      return st;
    }
    const trace = new Array(120).fill(0);
    function telemetry(st) {
      const lost = lostAt(st.year);
      out.year.textContent = st.moveT > 0 ? "1993" : Math.floor(st.year);
      out.rate.textContent = (t0 == null && !reduce) || st.el < T_START ? "—" : st.year >= 1988 ? "2.3 avg" : `${rateAt(st.year)} ft/yr`;
      out.lost.textContent = `${lost} ft`;
      out.slumps.textContent = slumpsAt(st.year);
      out.lh.textContent = st.moveT <= 0 ? "In place" : st.moveT < 1 ? "Rolling back" : "Moved 1993";
      out.phase.textContent = st.phase;
      out.t.textContent = st.moveT > 0 ? "1993" : String(Math.floor(st.year));
      const idx = Math.round((st.year - 1875) / 113 * (trace.length - 1));
      for (let i = 0; i < trace.length; i++) trace[i] = i <= idx ? lostAt(1875 + i / (trace.length - 1) * 113) : 0;
      const w = tr.width / dpr, h = tr.height / dpr; tctx.clearRect(0, 0, w, h);
      tctx.strokeStyle = P.grid; [.33, .66].forEach((f) => { tctx.beginPath(); tctx.moveTo(0, h * f); tctx.lineTo(w, h * f); tctx.stroke(); });
      const px = (i) => i / (trace.length - 1) * w, py = (v) => h - 3 - v / 280 * (h - 6);
      tctx.beginPath(); for (let i = 0; i <= idx; i++) i ? tctx.lineTo(px(i), py(trace[i])) : tctx.moveTo(px(i), py(trace[i]));
      const line = tctx.createLinearGradient(0, 0, w, 0); line.addColorStop(0, P.trLine[0]); line.addColorStop(1, P.trLine[1]);
      tctx.strokeStyle = line; tctx.lineWidth = 1.5; tctx.stroke();
      tctx.lineTo(px(idx), h); tctx.lineTo(0, h); tctx.closePath();
      const fill = tctx.createLinearGradient(0, 0, 0, h); fill.addColorStop(0, P.trFill[0]); fill.addColorStop(1, P.trFill[1]); tctx.fillStyle = fill; tctx.fill();
    }
    function frame(now) {
      if (!visible) { raf = null; return; }
      const dt = Math.min(.05, (now - last) / 1000); last = now; clock += dt;
      telemetry(draw(dt)); raf = requestAnimationFrame(frame);
    }
    $(".cv-restart", root).addEventListener("click", () => { t0 = performance.now(); fired = 0; parts.length = 0; if (reduce) telemetry(draw(0)); });
    new ResizeObserver(resize).observe(root);
    new IntersectionObserver((entries) => entries.forEach((en) => {
      visible = en.isIntersecting;
      if (visible && t0 == null && en.intersectionRatio > .3) t0 = performance.now();
      if (reduce) { telemetry(draw(0)); return; }
      if (visible && !raf) { last = performance.now(); raf = requestAnimationFrame(frame); }
    }), { threshold: [0, .35, .6] }).observe(root);
    resize(); telemetry(state());
  }
  $$("[data-century]").forEach(century);

  /* =========================================================
     4. MILESTONES
     ========================================================= */
  (() => {
    const track = $("#msTrack"); if (!track) return;
    const items = $$(".ms-item", track), rail = $(".ms-rail", track);
    const yearTrack = $("#msYear"), stateEl = $("#msState"), meter = $("#msMeter");
    const years = items.map((it) => +$(".ms-head span", it).textContent);
    let active = -1, ticking = false;
    function update() {
      ticking = false;
      if (!track.offsetParent) return;
      const line = innerHeight * .55, r = rail.getBoundingClientRect();
      track.style.setProperty("--p", Math.max(0, Math.min(1, (line - r.top) / r.height)).toFixed(4));
      let a = 0;
      items.forEach((it, i) => { const n = $(".ms-node", it).getBoundingClientRect(); const lit = i === 0 || n.top + n.height / 2 <= line; it.classList.toggle("lit", lit); if (lit) a = i; });
      if (a === active) return; active = a;
      items.forEach((it, i) => it.classList.toggle("active", i === a));
      yearTrack.style.transform = `translateY(${-a}em)`;
      const b = document.createElement("b"); b.textContent = items[a].dataset.status;
      stateEl.replaceChildren(b, " · " + $("h3", items[a]).textContent);
      meter.style.setProperty("--m", ((years[a] - years[0]) / (years[years.length - 1] - years[0])).toFixed(3));
    }
    addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    addEventListener("resize", update); update();
  })();

  /* =========================================================
     5. SITE-PLAN STEPPER
     ========================================================= */
  const SHEET = "https://www.loc.gov/item/ri0392/";
  const KEY_NOTE = "Thin lines below the bluff are earlier edges, labeled with their year.";
  const PLANS = [
    { label: "1875", img: "../images/plan-1875.jpg", desc: "The light station as built. The wagon road runs between the lighthouse and the top of the bluff.", keyHead: "Also on this plan", key: "Lighthouse (built 1875), fog signal house, shed, picket fence, flag pole, privy.", note: KEY_NOTE },
    { label: "1909", img: "../images/plan-1909.jpg", desc: "Radio towers and a wireless telegraph station have joined the light. A thin line below the bluff marks where the edge was in 1873.", keyHead: "Also on this plan", key: "Oil house (c. 1890), siren house, wireless telegraph station (1903), radio tower, weather signal tower.", note: KEY_NOTE },
    { label: "1950", img: "../images/plan-1950.jpg", desc: "The Army planned a radio station here in 1945. Thin lines mark the 1873 and 1909 edges, out beyond the bluff of 1950.", keyHead: "Also on this plan", key: "Garage (1939), Army radio station (proposed 1945), radio tower, power house, transmitter.", note: KEY_NOTE },
    { label: "1988", img: "../images/plan-1988.jpg", desc: "A chain-link fence guards the edge, with the 1873, 1909 and 1950 edges marked beyond it. Five years later, the lighthouse was moved.", keyHead: "Also on this plan", key: "Radio tower and engine house (both abandoned), garage, lightkeeper’s residence, chain-link fence.", note: KEY_NOTE },
    { label: "All edges", img: "../images/plan-all.jpg", all: true, desc: "The 1988 plan marks every earlier edge: 1873, 1909 and 1950. Between 1875 and 1988 the bluff lost about 262 feet, measured at the property’s southwest corner.", keyHead: "Reading the lines", key: "Lines labeled 1873, 1909 and 1950 run below the 1988 bluff, nearest first: 1950, then 1909, then 1873.", note: "Source for 262 feet: National Park Service, 1988, in the BISE Long-term Resilience Plan, Table 3." },
  ];
  PLANS.forEach((p) => { const i = new Image(); i.src = p.img; });
  let uid = 0;
  $$("[data-stepper]").forEach((root) => {
    const n = ++uid;
    root.innerHTML = `
      <div class="st-tabs" role="tablist" aria-label="Survey year">
        ${PLANS.map((p, i) => `<button type="button" role="tab" class="st-tab" id="st${n}-t${i}" aria-controls="st${n}-p" aria-selected="${i === 0}" tabindex="${i === 0 ? 0 : -1}">${p.label}</button>`).join("")}
      </div>
      <div class="st-body" id="st${n}-p" role="tabpanel" aria-labelledby="st${n}-t0">
        <div class="st-plan"><img alt="" src="${PLANS[0].img}" style="opacity:1"><img alt="" style="opacity:0"></div>
        <div class="st-panel">
          <p class="st-label">Survey</p><p class="st-year"></p><p class="st-desc"></p>
          <div class="st-key"><p class="st-label"></p><p></p></div><p class="st-note"></p>
          <a class="st-link" href="${SHEET}" target="_blank" rel="noopener">View the original drawing sheet →</a>
        </div>
      </div>`;
    const tabs = $$(".st-tab", root), panel = $(".st-body", root), plan = $(".st-plan", root), imgs = $$("img", plan);
    const year = $(".st-year", root), desc = $(".st-desc", root), keyHead = $(".st-key .st-label", root), key = $(".st-key p:last-child", root), note = $(".st-note", root);
    let front = 0, current = -1;
    const fill = (p) => { year.textContent = p.label; year.classList.toggle("is-long", p.label.length > 4); desc.textContent = p.desc; keyHead.textContent = p.keyHead; key.textContent = p.key; note.textContent = p.note; imgs[front].alt = `HAER site plan, ${p.all ? "1988 plan with every earlier edge marked" : "light station in " + p.label}.`; };
    function select(i, focus) {
      if (i === current) return; const p = PLANS[i];
      tabs.forEach((t, j) => { t.setAttribute("aria-selected", j === i); t.tabIndex = j === i ? 0 : -1; });
      panel.setAttribute("aria-labelledby", tabs[i].id); if (focus) tabs[i].focus();
      plan.dataset.all = !!p.all;
      if (current === -1) { current = i; fill(p); return; }
      const back = 1 - front; imgs[back].src = p.img; imgs[back].alt = ""; imgs[back].style.opacity = 1; imgs[front].style.opacity = 0; imgs[front].alt = ""; front = back;
      root.classList.add("is-swapping"); setTimeout(() => { fill(p); root.classList.remove("is-swapping"); }, 100); current = i;
    }
    tabs.forEach((t, i) => {
      t.addEventListener("click", () => select(i));
      t.addEventListener("keydown", (e) => {
        const k = e.key; if (!["ArrowRight", "ArrowLeft", "Home", "End"].includes(k)) return;
        e.preventDefault(); e.stopPropagation();
        select(k === "Home" ? 0 : k === "End" ? tabs.length - 1 : (i + (k === "ArrowRight" ? 1 : -1) + tabs.length) % tabs.length, true);
      });
    });
    select(0);
  });

  /* =========================================================
     6. PHONE: horizontal swipe; screens 1–5 drive the scene
     ========================================================= */
  const ptrack = $(".ph-track");
  if (ptrack) {
    const screens = $$(".screen", ptrack), total = screens.length;
    const nameEl = $(".ph-name"), countEl = $(".ph-count"), bar = $(".ph-progress span");
    const [prev, next] = $$(".ph-arrow");
    // where the scene rests on each of the first five screens: sunset, setting, dusk, night, the light moved
    const STOPS = [0, .3, .55, .92, 1];
    let idx = 0;
    screens.forEach((s, i) => {
      s.setAttribute("aria-roledescription", "section");
      s.setAttribute("aria-label", `Section ${i + 1} of ${total}, ${s.dataset.name}`);
      const more = document.createElement("p"); more.className = "more-below"; more.setAttribute("aria-hidden", "true"); more.textContent = "More below ↓"; s.appendChild(more);
      const check = () => { const over = s.scrollHeight - s.clientHeight > 8; more.style.display = over ? "" : "none"; more.style.opacity = s.scrollTop + s.clientHeight >= s.scrollHeight - 24 ? 0 : 1; };
      s.addEventListener("scroll", check, { passive: true }); new ResizeObserver(check).observe(s);
    });
    // the sections list: one entry per section of the page, each opening at its first screen
    const where = $(".ph-where"), pmenu = $("#ph-menu"), plist = $(".ph-menu-list");
    // each page lists its sections on the track (data-groups: [number, title, first screen's data-name]); Chapter 3's list is the default
    const GROUPS = (ptrack.dataset.groups ? JSON.parse(ptrack.dataset.groups) : [["0", "Cover", "Cover"], ["I", "The Numbers", "Headline numbers"], ["II", "Measured Retreat", "Measured retreat"], ["III", "The Edge", "Survey by survey"], ["IV", "Later Studies", "Later studies"], ["§", "Sources", "Sources"]])
      .map(([n, t, from]) => ({ n, t, at: screens.findIndex((s) => s.dataset.name === from) })).filter((g) => g.at >= 0);
    const toggleList = (o) => { pmenu.hidden = !o; where.setAttribute("aria-expanded", String(o)); };
    const groupBtns = GROUPS.map((g) => {
      const b = document.createElement("button"); b.type = "button"; if (g.n === "§") b.className = "pm-src"; else b.setAttribute("aria-label", `Section ${g.n}, ${g.t}`);
      b.innerHTML = `<span class="pm-n" aria-hidden="true">${g.n}</span><span class="pm-t">${g.t}</span>`;
      b.addEventListener("click", () => { go(g.at); toggleList(false); }); plist.append(b); return b;
    });
    where.addEventListener("click", (e) => { e.stopPropagation(); toggleList(pmenu.hidden); });
    document.addEventListener("click", (e) => { if (!pmenu.hidden && !pmenu.contains(e.target)) toggleList(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !pmenu.hidden) toggleList(false); });
    // in the chapter menu on phone, Chapter 3 goes to the cover and Sources to the sources section
    const cm = $("#cmenu");
    if (cm) cm.addEventListener("click", (e) => {
      const a = phoneMQ.matches && e.target.closest(".cm-list a"); if (!a) return;
      const href = a.getAttribute("href"), to = href === "#top" ? 0 : href === "#sources" ? GROUPS[GROUPS.length - 1].at : -1;
      if (to >= 0) { e.preventDefault(); go(to); }
    });
    const show = (i) => {
      idx = i; const s = screens[i];
      nameEl.textContent = i === 0 ? `${ptrack.dataset.chapter || "Chapter 3"} · Cover` : s.dataset.name;
      countEl.textContent = `Section ${i + 1} of ${total}`;
      let cur = -1; GROUPS.forEach((g, k) => { if (i >= g.at) cur = k; }); if (i === total - 1) cur = -1; // the next-chapter screen sits outside the sections
      groupBtns.forEach((b, k) => b.setAttribute("aria-current", String(k === cur)));
      bar.style.width = `${((i + 1) / total) * 100}%`;
      prev.disabled = i === 0; next.disabled = i === total - 1;
      screens.forEach((el, j) => el.toggleAttribute("inert", j !== i));
    };
    const go = (i) => { i = Math.max(0, Math.min(total - 1, i)); ptrack.scrollTo({ left: i * ptrack.clientWidth, behavior: reduce ? "auto" : "smooth" }); show(i); };
    const drive = () => {
      if (!master || !phoneMQ.matches) return;
      const f = Math.max(0, Math.min(STOPS.length - 1, ptrack.scrollLeft / ptrack.clientWidth));
      const i = Math.min(STOPS.length - 2, Math.floor(f));
      const p = STOPS[i] + (STOPS[i + 1] - STOPS[i]) * (f - i);
      gsap.to(master, { progress: p, duration: .9, ease: "power2.out", overwrite: true });
    };
    let raf = 0;
    ptrack.addEventListener("scroll", () => {
      drive();
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => { const i = Math.round(ptrack.scrollLeft / ptrack.clientWidth); if (i !== idx) show(i); });
    }, { passive: true });
    prev.addEventListener("click", () => go(idx - 1));
    next.addEventListener("click", () => go(idx + 1));
    $$("[data-goto]").forEach((b) => b.addEventListener("click", () => go(+b.dataset.goto)));
    document.addEventListener("keydown", (e) => {
      if (!phoneMQ.matches || (e.target.closest && e.target.closest('[role="tablist"]'))) return;
      if (e.key === "ArrowRight") { e.preventDefault(); go(idx + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(idx - 1); }
    });
    addEventListener("resize", () => ptrack.scrollTo({ left: idx * ptrack.clientWidth }));
    show(0); drive();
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
