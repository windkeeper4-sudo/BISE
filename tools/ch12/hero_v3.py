"""Var3: the Chapter 1 and 2 heroes on the live pages, after the Figma Heroes boards ("Day passes, edge creeps").

Ch1 = sunrise: a low sun behind the title, the usual strata (top band a little greener), lighthouse at 56%, cliff edge at 84%.
Ch2 = grey squall, midday: no sun, rain over the scene, the strata washed out, cliff edge at 80%.
The desktop hero is Chapter 3's hero (same scroll motion: notes write in, strata sink) with these changes; the phone
cover is styled by the same CSS (phone_v3.py writes the cover and imports RAIN_PH from here).

usage: python3 hero_v3.py   (after phone_v3.py; rerunnable, replaces its own blocks)"""
import random
import re

R = '/home/claude/bise/Var3'


def rain(w, h, n, seed, stroke):
    rnd = random.Random(seed)
    lines = []
    for _ in range(n):
        x, y = rnd.uniform(-40, w), rnd.uniform(-20, h)
        L = rnd.uniform(18, 34)
        lines.append(f'M{x:.0f},{y:.0f}l{-L * .32:.1f},{L:.1f}')
    return (f'<svg class="rain" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
            f'<path d="{" ".join(lines)}" stroke="{stroke}" stroke-width="1.3" stroke-linecap="round" fill="none"/></svg>')


RAIN_PH = rain(390, 310, 90, 11, 'hsl(220 8% 40% / .55)')
RAIN_DESK = rain(1440, 640, 420, 7, 'hsl(220 8% 38% / .5)')

CSS = """<style id="hero-ch">
/* Ch1 sunrise: low sun behind the title */
.hero--ch1 .hero-sun { top: -3.5rem; right: auto; left: 40%; width: clamp(300px, 34vw, 480px); }
.hero--ch1 .hero-sun i:nth-child(1) { --c: hsl(38 92% 94%); } .hero--ch1 .hero-sun i:nth-child(2) { --c: hsl(33 96% 89%); }
.hero--ch1 .hero-sun i:nth-child(3) { --c: hsl(30 96% 84%); } .hero--ch1 .hero-sun i:nth-child(4) { --c: hsl(38 96% 77%); } .hero--ch1 .hero-sun i:nth-child(5) { --c: hsl(46 92% 62%); }
.hero--ch1 .parallax__layer__0 { filter: hue-rotate(22deg) saturate(1.05); }
/* Ch2 grey squall: no sun, washed-out strata, rain */
.hero--ch2 .hero-sun { display: none; }
.hero--ch2 .hero-sheet.paper, .hero--ch2 .hero-pin, .hero--ch2 .parallax { background-color: hsl(42 14% 92%); }
.hero--ch2 .parallax__layer { filter: saturate(.32) sepia(.12) brightness(.97); }
.hero .rain { position: absolute; left: 0; right: 0; top: -14%; bottom: 0; width: 100%; height: 114%; z-index: 4; pointer-events: none; }
/* the edge creeps: lighthouse at 56%, the ground drawn closer (Home 88% · Ch1 84% · Ch2 80%) */
.hero--ch1 .lh--hero, .hero--ch2 .lh--hero { left: 56%; }
.hero--ch1 .parallax__layer__6 > svg { translate: -4% 0; }
.hero--ch2 .parallax__layer__6 > svg { translate: -8% 0; }
@media (max-width: 900px) { .hero--ch1 .lh--hero, .hero--ch2 .lh--hero { left: 56%; } }
@media (max-width: 760px) {
  .cover--ch1 .ph-bluff .hero-sun { right: auto; left: 200px; top: 22px; width: 150px; }
  .cover--ch1 .ph-bluff .hero-sun i:nth-child(1) { --c: hsl(38 92% 94%); } .cover--ch1 .ph-bluff .hero-sun i:nth-child(2) { --c: hsl(33 96% 89%); }
  .cover--ch1 .ph-bluff .hero-sun i:nth-child(3) { --c: hsl(30 96% 84%); } .cover--ch1 .ph-bluff .hero-sun i:nth-child(4) { --c: hsl(38 96% 77%); } .cover--ch1 .ph-bluff .hero-sun i:nth-child(5) { --c: hsl(46 92% 62%); }
  .cover--ch1 .ph-stratum:nth-of-type(1) { filter: hue-rotate(22deg) saturate(1.05); }
  .cover--ch2 { background-color: hsl(42 14% 92%); }
  .cover--ch2 .ph-bluff .hero-sun { display: none; }
  .cover--ch2 .ph-stratum { filter: saturate(.32) sepia(.12) brightness(.97); }
  .cover--ch2 .ph-bluff .rain { position: absolute; inset: 0; width: 100%; height: 100%; z-index: 3; pointer-events: none; }
  .cover--ch1 .lh--ph, .cover--ch2 .lh--ph { left: 56%; }
  .cover--ch1 .ph-ground { translate: -4% 0; } .cover--ch2 .ph-ground { translate: -8% 0; }
}
</style>"""

INDEX = open(f'{R}/index.html').read()
HERO = re.search(r'<section class="hero" id="ridgeTrack".*?\n</section>\n', INDEX, re.S).group(0)


def mk(s, col):
    split = ' data-split' if len(s.split()) > 1 else ''
    return f'<mark{split} class="hl-{col}">{s}</mark>'


def notes(head, lines, pencil):
    rows = ''.join(f'\n        <p class="ln"><span class="yr">{a}</span>{b}</p>' for a, b in lines)
    return (f'<div class="note-sheet paper" id="term">\n        <p class="note-sheet__head">{head}</p>{rows}\n'
            f'        <p class="ln ln--pencil"><span class="scrawl">{pencil}</span></p>\n      </div>')


SPEC = {
    1: dict(label='Chapter 1 of 6', title=f'How the Bluff {mk("Formed", "yellow")}', lede='What is this cliff made of, and why is it so easy to wear away?',
            notes=notes('Field notes · the layers', [('top', f'{mk("sand and gravel", "yellow")}, loose'), ('below', f'{mk("glacial till", "yellow")}, packed'),
                                                     ('left by', 'a melting ice sheet')], 'water runs along the layers.'), rain=False),
    2: dict(label='Chapter 2 of 6', title=f'What Wears It {mk("Down", "orange")}', lede='What forces are taking the bluff apart, and how?',
            notes=notes('Field notes · four forces', [('1', 'rain on the face'), ('2', 'runoff from above'), ('3', f'{mk("springs", "cyan")} from the layers'),
                                                      ('4', f'{mk("waves", "orange")} at the base')], 'slow waves, sudden storms.'), rain=True),
}


def hero(n):
    s = SPEC[n]
    h = HERO.replace('<section class="hero" id="ridgeTrack"', f'<section class="hero hero--ch{n}" id="ridgeTrack"', 1)
    h = re.sub(r'<p class="label">Chapter 3 of 6 · A century of retreat</p>', f'<p class="label">{s["label"]}</p>', h)
    h = re.sub(r'<h1 id="h1">.*?</h1>', f'<h1 id="h1">{s["title"]}</h1>', h, flags=re.S)
    h = re.sub(r'<p class="lede">.*?</p>', f'<p class="lede">{s["lede"]}</p>', h, flags=re.S)
    h = re.sub(r'<div class="cta">.*?</div>', '<div class="cta"><a class="btn btn--fill" href="#start">Start reading</a>'
               '<button class="btn btn--line" type="button" data-open-chapters>All chapters</button></div>', h, flags=re.S)
    h = re.sub(r'<div class="note-sheet paper" id="term">.*?\n      </div>', s['notes'], h, flags=re.S)
    if n == 1:
        h = h.replace('<span class="beam"></span>', '')  # sunrise: the lamp is lit but not sweeping yet
    if s['rain']:
        h = h.replace('<div class="parallax__cover"></div>', '<div class="parallax__cover"></div>\n      ' + RAIN_DESK, 1)
    return h


OPEN_JS = """<script>document.querySelectorAll('[data-open-chapters]').forEach((b) => b.addEventListener('click', () => { const m = [...document.querySelectorAll('.cm-btn')].find((x) => x.offsetParent); if (m) m.click(); }));</script>"""

if __name__ == '__main__':
    for n in (1, 2):
        path = f'{R}/chapter-{n}.html'
        s = open(path).read()
        s = re.sub(r'<!-- HERO -->.*?<!-- /HERO -->\n', '', s, flags=re.S)
        s = re.sub(r'<style id="hero-ch">.*?</style>', '', s, flags=re.S)
        s = re.sub(r'<script>document\.querySelectorAll\(\'\[data-open-chapters\]\'\).*?</script>', '', s, flags=re.S)
        s = s.replace('<main>', '<main><!-- HERO -->\n' + hero(n) + '<!-- /HERO -->\n', 1)
        s = s.replace('<section class="plate1 plate1--tall" aria-label="Plate I">', '<section class="plate1 plate1--tall" id="start" aria-label="Plate I">', 1)
        s = s.replace('</head>', CSS + '</head>', 1)
        s = s.replace('<script src="unslop.js"></script>', OPEN_JS + '\n<script src="unslop.js"></script>', 1)
        open(path, 'w').write(s)
        print('hero', n, 'ok')
