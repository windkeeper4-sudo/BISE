"""Var2 (Tokenhaus): Chapter 1 and 2 desktop pages on Var2/styles.css + app.js (tiles, echo words). Hero comes from Figma.
usage: python3 build_v2.py"""
import re
from content import C1, C2
import diagrams as D

R = '/home/claude/BISE'
src = open(f'{R}/Var2/index.html').read()
head = src[:src.index('<main>')]

P = dict(bg='#fdfefd', sand='#ffa802', sandDot='#d98a00', till='#212445', tillDot='#4a4e80', sea='#00a9ff', water='#00a9ff',
         ink='#212445', onbg='#212445', lab='#fdfefd', muted='#6b6f8c', accent='#ff73a5', accent2='#212445', bgOn='#212445',
         font='Gabarito', mono='Instrument Sans')

CSS = """<style>
html{scrollbar-gutter:auto!important}
.site-head,.cmenu{display:none!important}
main>section:first-child{padding-top:clamp(80px,9vw,140px)}
.c-item.is-open .c-row{border-radius:52px 52px 0 0}
.c-row{cursor:default}
.c-num{display:inline-grid;place-items:center;width:52px;height:52px;border-radius:50%;background:var(--pink);color:var(--ink);font:900 24px/1 var(--display);margin-right:18px;vertical-align:middle}
.c-body .c-facts{grid-column:7/13;grid-template-columns:1fr 1fr;gap:6px 24px}
.c-body .c-facts dt{grid-row:1}.c-body .c-facts dd{grid-row:2;font:800 20px/1.2 var(--display);color:var(--light)}
.c-body .c-facts dd+dt{margin-top:0}
.dia{background:var(--light);border-radius:0 clamp(64px,9vw,140px) 0 0;padding:clamp(40px,5vw,72px) clamp(22px,3vw,40px) clamp(22px,3vw,40px);display:grid;gap:14px}
.dia svg{display:block}
.dia .src{margin-top:4px}
.tagrow{display:flex;justify-content:space-between;align-items:center;gap:16px}
.tag{font:800 13px/1 var(--display);letter-spacing:.08em;text-transform:uppercase;padding:9px 14px;border-radius:999px;background:var(--ink);color:var(--light)}
.about-photo.plain{padding:clamp(40px,5vw,72px) clamp(22px,3vw,40px) clamp(22px,3vw,40px)}
.about-photo.plain img{width:100%;height:auto}
.about-photo.plain figcaption{margin-top:14px}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:20px var(--gap);margin-top:clamp(32px,4vw,56px)}
.cols2 p{font-size:18px}
.process .pr-head .dia{margin-top:8px}
.pr-step .h3{font-size:clamp(28px,3vw,44px)}
.w-grid2{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:0}
.w-grid2 figure{position:relative;margin:0;background:#fff;overflow:hidden}
.w-grid2 img{width:100%;height:100%;object-fit:contain;display:block}
.w-grid2 figcaption{position:absolute;left:12px;bottom:12px;max-width:calc(100% - 24px);padding:7px 14px;border-radius:18px;background:var(--paper);font-size:13px;line-height:1.3;font-weight:500}
.w-grid2 .t{aspect-ratio:1}
.proj{padding-block:var(--pad)}
.ptable{width:100%;border-collapse:separate;border-spacing:0 10px;font-size:18px}
.ptable th,.ptable td{padding:20px 24px;text-align:right;background:var(--light)}
.ptable thead th{background:var(--ink);color:var(--light);font:800 22px/1 var(--display)}
.ptable thead th:first-child{text-align:left;border-radius:999px 0 0 999px}
.ptable thead th:last-child{border-radius:0 999px 999px 0}
.ptable tbody th{text-align:left;font-weight:600;border-radius:999px 0 0 999px;padding-left:32px}
.ptable tbody td{font:900 30px/1 var(--display)}
.ptable tbody td:last-child{border-radius:0 999px 999px 0;padding-right:36px;color:var(--pink)}
.ptable tbody td:nth-child(4){color:var(--sky)}
.bignote{font:800 clamp(24px,2.4vw,34px)/1.15 var(--display);max-width:30ch;margin-top:clamp(40px,5vw,72px)}
.tutors .cols2 p{color:color-mix(in oklab,var(--light) 82%,var(--ink))}
.nu-card p{font-weight:600}
.sheetfig{margin:0;background:#fff;padding:20px;border-radius:0 80px 0 0;color:var(--ink)}.sheetfig img{width:100%;height:auto}.sheetfig figcaption{font-size:13px;margin-top:10px}
</style>"""


def shell(c):
    h = head.replace('<title>A century of retreat', f'<title>{c["title"]}')
    return h.replace('</head>', CSS + '</head>')


def img(im, cls='', style=''):
    s, w, h, alt, cap = im
    return f'<figure class="{cls}" style="{style}"><img src="{s}" width="{w}" height="{h}" alt="{alt}"><figcaption>{cap}</figcaption></figure>'


def say_len(s):
    return len(re.sub('<[^>]+>|&nbsp;', ' ', s))


def contact(c, w1, w2):
    return f"""<section id="next" class="contact"><div class="wrap">
  <p class="ct-kicker">Next · Chapter 0{c['next_n']}</p>
  <h2 class="ct-word fill"><span class="fit" style="--len:{len(w1)}">{w1}</span><span class="fit fit2" data-echo="2" style="--len:{len(w2)}">{w2}</span></h2>
  <div class="ct-grid"><div class="ct-info"><div class="actions"><a class="btn btn-line" href="#prev">{c['prev']}</a><a class="btn" href="#chapter-{c['next_n']}">{c['nxt']} <span aria-hidden="true">→</span></a></div></div>
  <div class="ct-fig" aria-hidden="true" data-tiles="q:sky/light/3 circ:amber/ink h:pink/ink/2 | lh:ink waves:sky/ink q:amber/ink/1"></div></div>
</div></section>
</main>
<footer class="foot" id="sources"><div class="wrap foot-grid">
  <a class="brand" href="#hero"><span class="mark" aria-hidden="true"><i class="t h" style="--tb:var(--ink);--tf:var(--amber);--r:0"><b></b></i></span><span>the moving bluff</span></a>
  <p class="foot-src">Sources: {' · '.join(c['sources'])}</p>
</div><div class="inks" aria-hidden="true"><i style="--c:var(--amber)"></i><i style="--c:var(--pink)"></i><i style="--c:var(--sky)"></i><i style="--c:var(--ink)"></i></div></footer>
<script src="app.js" defer></script>
</body></html>"""


def ch1(c):
    im = c['img']
    rows = [('Upper layer', 'sand and gravel · loose, permeable', c['made'][0]),
            ('Clay and storms', 'what the maintenance plan adds', c['made'][1]),
            ('Where they meet', 'springs break out of the face', c['made'][2]),
            ('Already weakened', 'old scars erode faster', c['made'][3])]
    clist = ''.join(f"""<li class="c-item is-open"><div class="c-row"><span class="c-name">{a}</span><span class="c-meta">{b}</span></div>
      <div class="c-body"><p style="grid-column:1/10">{t}</p></div></li>""" for a, b, t in rows)
    steps = ''.join(f'<li class="pr-step"><span class="pr-when">{a}</span><h3 class="h3">{b}</h3><p>{t}</p></li>' for a, b, t in c['facts'])
    return shell(c) + f"""<main>
<section id="s1" class="about"><div class="wrap about-grid">
  <h2 class="say">{c['island'][0]}</h2>
  <figure class="about-photo plain"><img src="{im['bluffs'][0]}" width="511" height="736" alt="{im['bluffs'][3]}"><figcaption class="src">{im['bluffs'][4]}</figcaption></figure>
  <ul class="principles">
    <li><i class="t" data-tile="circ:amber/ink" aria-hidden="true"></i><h3 class="h3">26–28,000 years</h3><p>since the island formed at the outer edge of the Laurentide ice sheet.</p></li>
    <li><i class="t" data-tile="h:pink/ink/0" aria-hidden="true"></i><h3 class="h3">~20,000 years</h3><p>since the last ice age left the glacial deposits the island is made of.</p></li>
    <li><i class="t" data-tile="stripes:sky/ink" aria-hidden="true"></i><h3 class="h3">12 miles</h3><p>(19.3 km) off the coast of Rhode Island, alongside Nantucket and Martha’s Vineyard.</p></li>
  </ul>
</div></section>

<section id="s2" class="courses"><div class="wrap">
  <div class="sec-head"><h2 class="h2">What the bluff is made of</h2><p class="lead">{c['made_quote']} <span class="src" style="display:block;margin-top:10px;color:var(--ink)">{c['made_quote_src']}</span></p></div>
  <figure class="dia" style="margin-bottom:clamp(32px,4vw,56px)"><div class="tagrow"><span class="tag">Inside the bluff</span><span class="src">Illustrative cross-section</span></div>{D.strata(P, cid='v2s')}</figure>
  <ul class="c-list">{clist}</ul>
  <p class="src" style="margin-top:24px;color:var(--ink)">{c['made_src']}</p>
</div></section>

<section id="episodic" class="manifesto"><div class="mf-stage">
  <h2 class="mf-word fill"><span class="fit" data-echo="3" data-echo-inks style="--len:6">Layers</span></h2>
  <p class="mf-text">The layers themselves drive the erosion. Water runs along them and breaks out of the face as springs.</p>
</div></section>

<section id="s3" class="process"><div class="wrap pr-grid">
  <div class="pr-head">
    <h2 class="h2">The site and its height</h2>
    <p class="lead">{c['site'][2]}</p>
    <figure class="dia">{D.height(P)}<span class="src">Drawn to scale. The light is about 214 ft up if its center sits 10 ft below the top of the tower.</span></figure>
  </div>
  <div class="pr-list"><i class="pr-rail" aria-hidden="true"></i><i class="pr-disc" aria-hidden="true"><i></i><i></i><i></i><i></i></i>
    <ol class="pr-steps">{steps}</ol></div>
</div></section>

<section id="archive" class="work"><div class="wrap">
  <div class="sec-head"><h2 class="h2">From the archive</h2><p class="lead">A survey of the site from 1872, a site plan with the 1988 and 2015 bluff lines, and the view from the lantern today.</p></div>
  <div class="w-grid2">
    {img(im['survey'], '', 'grid-column:1/5;grid-row:1/3')}
    {img(im['plan'], '', 'grid-column:5/7;grid-row:1/3')}
    <i class="t" data-tile="q:pink/ink/1" aria-hidden="true" style="grid-column:1;grid-row:3"></i>
    <i class="t" data-tile="waves:sky/ink" aria-hidden="true" style="grid-column:1;grid-row:4"></i>
    {img(im['lantern'], '', 'grid-column:2/6;grid-row:3/5')}
    <i class="t" data-tile="lh:ink" aria-hidden="true" style="grid-column:6;grid-row:3"></i>
    <i class="t" data-tile="circ:amber/ink" aria-hidden="true" style="grid-column:6;grid-row:4"></i>
  </div>
  <p class="src" style="margin-top:20px">{c['site_src']}</p>
</div></section>
""" + contact(c, 'What wears', 'it down')


def ch2(c):
    im = c['img']
    clist = ''.join(f"""<li class="c-item is-open"><div class="c-row"><span class="c-name"><span class="c-num">{i}</span>{a}</span><span class="c-meta">{h}</span></div>
      <div class="c-body"><p>{t}</p><dl class="c-facts"><dt>How fast</dt><dd>{f}</dd><dt>On site</dt><dd>{o}</dd></dl></div></li>"""
                    for i, (a, h, t, f, o) in enumerate(c['forces'], 1))
    tu = [('amber', 'half', 'Slow', c['slow'][0][1], c['slow'][0][2]), ('pink', 'quarter', 'Sudden', c['slow'][1][1], c['slow'][1][2]),
          ('sky', 'sun', '157 ft', 'Above the surge', c['slow_more'][2])]
    tus = ''.join(f'<li class="tu" style="--tb:var(--{k})"><figure class="tu-photo" aria-hidden="true"><b class="tu-shape {sh}"></b></figure><p class="tu-fig">{f}</p><h3 class="h3">{h}</h3><p class="tu-role">{t}</p></li>' for k, sh, f, h, t in tu)
    inks = ['amber', 'pink', 'sky', 'ink']
    nu = lambda L: ''.join(f'<li class="nu-card" style="--tb:var(--{inks[i]}){";--tx:var(--light)" if inks[i] == "ink" else ""}"><span class="nu-fig" style="--len:{max(3, len(a))}">{a}</span><p>{b}</p></li>' for i, (a, b) in enumerate(L))
    sea_steps = [('Since 1930', '10+ inches', c['sea'][0].split('. ')[0] + '.'),
                 ('By 2050', '+10–12 inches', 'Projected rise along coastal Rhode Island.'),
                 ('By 2100', '+1–4 feet', 'Under higher emissions. Rising seas will accelerate bluff erosion and bring more block slump events along the Mohegan Bluffs.'),
                 ('Storms', '6–8 ft surge', c['sea'][1]),
                 ('Winters', 'Freeze and thaw', c['sea'][2])]
    steps = ''.join(f'<li class="pr-step"><span class="pr-when">{a}</span><h3 class="h3">{b}</h3><p>{t}</p></li>' for a, b, t in sea_steps)
    table = ('<table class="ptable"><thead><tr><th scope="col">Indicator</th>' + ''.join(f'<th scope="col">{x}</th>' for x in c['table_cols']) + '</tr></thead><tbody>' +
             ''.join(f'<tr><th scope="row">{r}</th>' + ''.join(f'<td>{v}</td>' for v in vals) + '</tr>' for r, vals in c['table']) + '</tbody></table>')
    return shell(c) + f"""<main>
<section id="s1" class="about"><div class="wrap about-grid">
  <h2 class="say">{c['four_intro']}</h2>
  <figure class="about-photo plain" style="grid-column:1/13"><div class="tagrow"><span class="tag">Where each force works</span><span class="src">Illustrative cross-section</span></div>{D.forces(P)}</figure>
</div></section>

<section id="s2" class="courses"><div class="wrap">
  <div class="sec-head"><h2 class="h2">The four erosion forces</h2><p class="lead">{c['four_note']}</p></div>
  <ul class="c-list">{clist}</ul>
  <p class="src" style="margin-top:24px;color:var(--ink)">{c['four_src']}</p>
</div></section>

<section class="manifesto"><div class="mf-stage">
  <h2 class="mf-word fill"><span class="fit" data-echo="3" data-echo-inks style="--len:6">Sudden</span></h2>
  <p class="mf-text">Waves wear the bluff slowly and steadily. Storm surge takes it in bursts.</p>
</div></section>

<section id="s3" class="tutors"><div class="wrap">
  <div class="sec-head"><h2 class="h2">Slow versus sudden</h2><p class="lead">{c['slow_more'][0]}</p></div>
  <ul class="tu-grid">{tus}</ul>
  <div class="cols2"><p>{c['slow_more'][1]}</p>{img(im['sheet'], 'sheetfig', '')}</div>
  <p class="tu-src">{c['slow_src']}</p>
</div></section>

<section id="s4" class="numbers"><div class="wrap">
  <div class="sec-head"><h2 class="h2">Rain &amp; groundwater</h2><p class="lead">{c['rain'][0]}</p></div>
  <ul class="nu-top">{nu(c['rain_figs'])}</ul>
  <div class="cols2" style="margin-top:0">{''.join(f'<p>{p}</p>' for p in c['rain'][1:])}<p class="src">{c['rain_src']}</p></div>
  <div class="w-grid2" style="margin-top:clamp(40px,5vw,72px)">
    {img(im['land'], '', 'grid-column:1/4;aspect-ratio:966/774')}
    {img(im['lawn'], '', 'grid-column:4/7;aspect-ratio:964/766')}
  </div>
</div></section>

<section id="s5" class="process"><div class="wrap pr-grid">
  <div class="pr-head"><h2 class="h2">Waves &amp; the sea</h2><p class="lead">Higher seas and stronger storms reach the base of the bluff more often.</p><p class="src" style="color:var(--ink)">{c['sea_src']}</p></div>
  <div class="pr-list"><i class="pr-rail" aria-hidden="true"></i><i class="pr-disc" aria-hidden="true"><i></i><i></i><i></i><i></i></i><ol class="pr-steps">{steps}</ol></div>
</div></section>

<section id="s6" class="proj"><div class="wrap">
  <div class="sec-head"><h2 class="h2">Projected climate changes</h2><p class="lead">{c['table_lead']}</p></div>
  {table}
  <p class="src" style="margin-top:16px">{c['table_src']}</p>
</div></section>
""" + contact(c, 'A century of', 'Retreat')


for c, fn in ((C1, ch1), (C2, ch2)):
    open(f'{R}/Var2/chapter-{c["n"]}.html', 'w').write(fn(c))
    print('wrote', c['n'])
