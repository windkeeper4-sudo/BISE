/* The Moving Bluff · Chapter 3 · Variant A2 behaviour
   - distance ruler (drawn to scale: 1.75 px per foot in the 560-wide drawing)
   - site-plan stepper (tabs, 200 ms crossfade)
   - hero: scroll-linked sunset-to-night tint, first screen only
   - phone: one screen per swipe, arrows, counter, section name, progress, "More below" */

(() => {
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  const NS = "http://www.w3.org/2000/svg";

  /* ---------- distance ruler ---------- */
  function ruler(mobile) {
    const o = mobile ? 30 : 0;               // extra headroom for bigger phone labels
    const H = mobile ? 300 : 222;
    const g = 118 + o;                        // ground line
    const hatch = [];
    for (let x = 122 - 40; x < 552; x += 7) hatch.push(`M${x} ${g + 40}L${x + 40} ${g}`);
    const lostText = mobile ? "Nearly 250 ft lost" : "Nearly 250 ft lost to erosion";
    const lostW = mobile ? 230 : 298;
    const lostX = 122 + (430 - lostW) / 2;
    const s1 = mobile ? 70 : 52, s0 = mobile ? 40 : 22; // label baselines
    return `
<svg viewBox="0 0 560 ${H}" xmlns="${NS}" aria-hidden="true" focusable="false">
  <defs><clipPath id="lost-${mobile ? "m" : "d"}"><rect x="122" y="${g}" width="430" height="40"/></clipPath></defs>
  <rect x="0" y="${g}" width="122" height="40" fill="#3a2a4a"/>
  <g clip-path="url(#lost-${mobile ? "m" : "d"})"><path d="${hatch.join("")}" stroke="#a39cbc" stroke-opacity=".45" stroke-width="1.2" fill="none"/></g>
  <rect x="122" y="${g}" width="430" height="40" fill="none" stroke="#a39cbc" stroke-opacity=".5"/>
  <path d="M0 ${g}H122" stroke="#ece8f5" stroke-width="2"/>
  <path d="M552 ${g - 46}V${g + 40}" stroke="#a39cbc" stroke-width="1.5"/>
  <path d="M162 ${g}V${g + 58}" stroke="#a39cbc" stroke-width="1.5"/>
  <path d="M122 ${g - 46}V${g + 40}" stroke="#fd75a8" stroke-width="3"/>
  <g fill="#191628" stroke="#ece8f5" stroke-width="1.96" stroke-linejoin="round">
    <path d="M17 ${g}L19.5 ${g - 45}H32.5L35 ${g}Z"/>
    <rect x="18" y="${g - 56}" width="16" height="11"/>
    <path d="M14 ${g - 56}L26 ${g - 66}L38 ${g - 56}Z"/>
  </g>
  <rect x="${lostX}" y="${g + 9}" width="${lostW}" height="${mobile ? 24 : 23}" fill="#191628"/>
  <text class="r-lost" x="${122 + 215}" y="${g + (mobile ? 28 : 26)}" text-anchor="middle">${lostText.toUpperCase()}</text>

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
  document.querySelectorAll("[data-ruler]").forEach((el) => {
    el.innerHTML = ruler(el.dataset.ruler === "mobile");
  });

  /* ---------- site-plan stepper ---------- */
  const SHEET = "https://www.loc.gov/item/ri0392/";
  const KEY_NOTE = "Thin lines below the bluff are earlier edges, labeled with their year.";
  const PLANS = [
    { id: "1875", label: "1875", img: "images/plan-1875.jpg",
      desc: "The light station as built. The wagon road runs between the lighthouse and the top of the bluff.",
      keyHead: "Also on this plan", key: "Lighthouse (built 1875), fog signal house, shed, picket fence, flag pole, privy.", note: KEY_NOTE },
    { id: "1909", label: "1909", img: "images/plan-1909.jpg",
      desc: "Radio towers and a wireless telegraph station have joined the light. A thin line below the bluff marks where the edge was in 1873.",
      keyHead: "Also on this plan", key: "Oil house (c. 1890), siren house, wireless telegraph station (1903), radio tower, weather signal tower.", note: KEY_NOTE },
    { id: "1950", label: "1950", img: "images/plan-1950.jpg",
      desc: "The Army planned a radio station here in 1945. Thin lines mark the 1873 and 1909 edges, out beyond the bluff of 1950.",
      keyHead: "Also on this plan", key: "Garage (1939), Army radio station (proposed 1945), radio tower, power house, transmitter.", note: KEY_NOTE },
    { id: "1988", label: "1988", img: "images/plan-1988.jpg",
      desc: "A chain-link fence guards the edge, with the 1873, 1909 and 1950 edges marked beyond it. Five years later, the lighthouse was moved.",
      keyHead: "Also on this plan", key: "Radio tower and engine house (both abandoned), garage, lightkeeper’s residence, chain-link fence.", note: KEY_NOTE },
    { id: "all", label: "All edges", img: "images/plan-all.jpg", all: true,
      desc: "The 1988 plan marks every earlier edge: 1873, 1909 and 1950. Between 1875 and 1988 the bluff lost about 262 feet, measured at the property’s southwest corner.",
      keyHead: "Reading the lines", key: "Lines labeled 1873, 1909 and 1950 run below the 1988 bluff, nearest first: 1950, then 1909, then 1873.",
      note: "Source for 262 feet: National Park Service, 1988, in the BISE Long-term Resilience Plan, Table 3." },
  ];
  PLANS.forEach((p) => { const i = new Image(); i.src = p.img; }); // preload so the crossfade never waits

  let uid = 0;
  document.querySelectorAll("[data-stepper]").forEach((root) => {
    const n = ++uid;
    root.innerHTML = `
      <div class="st-tabs" role="tablist" aria-label="Survey year">
        ${PLANS.map((p, i) => `<button type="button" role="tab" class="st-tab" id="st${n}-t${i}" aria-controls="st${n}-p" aria-selected="${i === 0}" tabindex="${i === 0 ? 0 : -1}">${p.label}</button>`).join("")}
      </div>
      <div class="st-body" id="st${n}-p" role="tabpanel" aria-labelledby="st${n}-t0">
        <div class="st-plan"><img alt="" src="${PLANS[0].img}" style="opacity:1"><img alt="" style="opacity:0"></div>
        <div class="st-panel">
          <p class="st-label">Survey</p>
          <p class="st-year"></p>
          <p class="st-desc"></p>
          <div class="st-key"><p class="st-label"></p><p></p></div>
          <p class="st-note"></p>
          <a class="st-link" href="${SHEET}" target="_blank" rel="noopener">View the original drawing sheet →</a>
        </div>
      </div>`;
    const tabs = [...root.querySelectorAll(".st-tab")];
    const panel = root.querySelector(".st-body");
    const plan = root.querySelector(".st-plan");
    const imgs = [...plan.querySelectorAll("img")];
    const year = root.querySelector(".st-year");
    const desc = root.querySelector(".st-desc");
    const keyHead = root.querySelector(".st-key .st-label");
    const key = root.querySelector(".st-key p:last-child");
    const note = root.querySelector(".st-note");
    let front = 0, current = -1;

    function fill(p) {
      year.textContent = p.label;
      desc.textContent = p.desc;
      keyHead.textContent = p.keyHead;
      key.textContent = p.key;
      note.textContent = p.note;
      imgs[front].alt = `HAER site plan, ${p.all ? "1988 plan with every earlier edge marked" : "light station in " + p.label}.`;
    }
    function select(i, focus) {
      if (i === current) return;
      const p = PLANS[i];
      tabs.forEach((t, j) => { t.setAttribute("aria-selected", j === i); t.tabIndex = j === i ? 0 : -1; });
      panel.setAttribute("aria-labelledby", tabs[i].id);
      if (focus) tabs[i].focus();
      plan.dataset.all = !!p.all;
      if (current === -1) { current = i; fill(p); return; }
      // crossfade the plan (kept under reduced motion: it confirms the choice)
      const back = 1 - front;
      imgs[back].src = p.img;
      imgs[back].alt = "";
      imgs[back].style.opacity = 1;
      imgs[front].style.opacity = 0;
      imgs[front].alt = "";
      front = back;
      root.classList.add("is-swapping");
      setTimeout(() => { fill(p); root.classList.remove("is-swapping"); }, 100);
      current = i;
    }
    tabs.forEach((t, i) => {
      t.addEventListener("click", () => select(i));
      t.addEventListener("keydown", (e) => {
        const k = e.key;
        if (k === "ArrowRight" || k === "ArrowLeft" || k === "Home" || k === "End") {
          e.preventDefault(); e.stopPropagation();
          const to = k === "Home" ? 0 : k === "End" ? tabs.length - 1 : (i + (k === "ArrowRight" ? 1 : -1) + tabs.length) % tabs.length;
          select(to, true);
        }
      });
    });
    select(0);
  });

  /* ---------- hero: sunset to night, scroll-linked, first screen only ---------- */
  const hero = document.querySelector(".hero");
  const night = document.querySelector(".hero__night");
  if (hero && night) {
    let ticking = false;
    const update = () => {
      ticking = false;
      if (reduced.matches) { night.style.opacity = 0; return; }
      const h = hero.offsetHeight;
      const y = window.scrollY;
      if (y > h) return;                     // stops once past the hero
      night.style.opacity = (Math.min(1, Math.max(0, y / h)) * 0.9).toFixed(3);
    };
    window.addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  /* ---------- phone: horizontal swipe ---------- */
  const track = document.querySelector(".ph-track");
  if (track) {
    const screens = [...track.querySelectorAll(".screen")];
    const total = screens.length;
    const nameEl = document.querySelector(".ph-name");
    const countEl = document.querySelector(".ph-count");
    const bar = document.querySelector(".ph-progress span");
    const [prev, next] = document.querySelectorAll(".ph-arrow");
    let idx = 0;

    screens.forEach((s, i) => {
      s.setAttribute("aria-roledescription", "screen");
      if (!s.hasAttribute("aria-label")) s.setAttribute("aria-label", `Screen ${i + 1} of ${total}, ${s.dataset.name}`);
      const more = document.createElement("p");
      more.className = "more-below";
      more.setAttribute("aria-hidden", "true");
      more.textContent = "More below ↓";
      s.appendChild(more);
      const check = () => {
        const overflowing = s.scrollHeight - s.clientHeight > 8;
        const atEnd = s.scrollTop + s.clientHeight >= s.scrollHeight - 24;
        more.style.display = overflowing ? "" : "none";
        more.style.opacity = atEnd ? 0 : 1;
      };
      s.addEventListener("scroll", check, { passive: true });
      new ResizeObserver(check).observe(s);
    });

    const show = (i) => {
      idx = i;
      const s = screens[i];
      nameEl.textContent = i === 0 ? "Chapter 3 · Cover" : s.dataset.name;
      countEl.textContent = `Screen ${i + 1} of ${total}`;
      bar.style.width = `${((i + 1) / total) * 100}%`;
      prev.disabled = i === 0;
      next.disabled = i === total - 1;
      screens.forEach((el, j) => el.toggleAttribute("inert", j !== i));
    };
    const go = (i) => {
      i = Math.max(0, Math.min(total - 1, i));
      track.scrollTo({ left: i * track.clientWidth, behavior: reduced.matches ? "auto" : "smooth" });
      show(i);
    };

    let raf = 0;
    track.addEventListener("scroll", () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const i = Math.round(track.scrollLeft / track.clientWidth);
        if (i !== idx) show(i);
      });
    }, { passive: true });
    prev.addEventListener("click", () => go(idx - 1));
    next.addEventListener("click", () => go(idx + 1));
    document.querySelectorAll("[data-goto]").forEach((b) => b.addEventListener("click", () => go(+b.dataset.goto)));
    document.addEventListener("keydown", (e) => {
      if (!track.offsetParent && getComputedStyle(document.querySelector(".phone")).display === "none") return;
      if (e.target.closest && e.target.closest('[role="tablist"]')) return;
      if (e.key === "ArrowRight") { e.preventDefault(); go(idx + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(idx - 1); }
    });
    window.addEventListener("resize", () => track.scrollTo({ left: idx * track.clientWidth }));
    show(0);
  }
})();
