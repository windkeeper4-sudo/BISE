/* Var1 dry-brush heroes (Home, Chapter 1, Chapter 2): layered art from tools hero/v1layers.py + cut.py.
   Home: the sun rises, the clouds drift, the lamp fades with first light.
   Chapter 1: the bluff's layers paint in, sand and gravel first, then the line where it meets the till, the springs, the boulders.
   Chapter 2: rain falls, the squall drifts, white water washes at the foot, the springs seep.
   Every page: on wider screens the layers part at different speeds as you scroll past the hero. */
(() => {
  const svg = document.querySelector('.hero-art.db'); if (!svg || !window.gsap) return;
  gsap.registerPlugin(ScrollTrigger);
  const phone = matchMedia('(max-width:760px)'), frame = () => svg.setAttribute('viewBox', phone.matches ? svg.dataset.vbp : svg.dataset.vb);
  frame(); phone.addEventListener('change', frame);   /* phones: start the picture at the house so the station and the edge both show */
  const page = svg.dataset.page, $ = (s) => svg.querySelector(s), has = (s) => !!$(s);
  const mm = gsap.matchMedia();
  mm.add('(prefers-reduced-motion: reduce)', () => { if (page === 'ch1') gsap.set('.db-clip', { attr: { width: 2000, height: 1200 } }); });
  mm.add('(prefers-reduced-motion: no-preference)', () => {
    if (has('#db-clouds')) gsap.to('#db-clouds', { x: page === 'ch2' ? 120 : 70, duration: page === 'ch2' ? 14 : 26, ease: 'sine.inOut', yoyo: true, repeat: -1 });
    if (has('#db-glow')) gsap.to('#db-glow', { opacity: .55, duration: 1.6, ease: 'sine.inOut', yoyo: true, repeat: -1 });
    if (page === 'home') gsap.from('#db-sun', { y: 70, duration: 2.6, ease: 'power2.out' });
    if (page === 'ch1') {
      gsap.from('#db-sun', { y: 50, duration: 2.4, ease: 'power2.out' });
      gsap.timeline({ delay: .5, defaults: { ease: 'power2.inOut' } })
        .to('#db-clip-sand', { attr: { width: 1100 }, duration: 1.3 })
        .to('#db-clip-bed', { attr: { width: 1100 }, duration: 1.0 }, '-=.6')
        .to('#db-clip-bnd', { attr: { width: 1100 }, duration: 1.0 }, '-=.3')
        .to('#db-clip-spr', { attr: { height: 300 }, duration: 1.4, ease: 'power1.in' }, '-=.2')
        .to('#db-clip-bld', { attr: { width: 1100 }, duration: .8 }, '-=.9');
    }
    if (page === 'ch2') {
      gsap.fromTo('#db-rainfall', { x: -400, y: -1140 }, { x: 0, y: 0, duration: 1.1, ease: 'none', repeat: -1 });
      gsap.to('#db-surf', { opacity: .35, x: -14, duration: 2.2, ease: 'sine.inOut', yoyo: true, repeat: -1 });
      gsap.fromTo('#db-spr', { opacity: .35 }, { opacity: 1, duration: 3, ease: 'sine.inOut', yoyo: true, repeat: -1 });
    }
  });
  mm.add('(min-width:761px) and (prefers-reduced-motion: no-preference)', () => {
    const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: svg.closest('section') || svg, start: 'top top', end: 'bottom top', scrub: 1 } });
    if (has('#db-sun')) tl.to('#db-sun', { y: page === 'home' ? -170 : -110 }, 0);
    tl.to('#db-clouds', { y: -30 }, 0).to('#db-sea', { y: 24 }, 0).to('#db-land', { y: 60 }, 0).to('#db-scrub', { y: 130 }, 0);
    if (page === 'home') tl.to('#db-lamp', { opacity: 0 }, 0);
  });
})();
