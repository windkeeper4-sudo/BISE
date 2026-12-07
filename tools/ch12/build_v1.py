"""Var1 (Solstice): Chapter 1 and 2 desktop pages, built on Var1/styles.css. Hero comes from the Figma hero frames.
usage: python3 build_v1.py   → writes Var1/chapter-1.html and Var1/chapter-2.html"""
import os, re
from content import C1, C2
import diagrams as D

R = '/home/claude/BISE'
src = open(f'{R}/Var1/index.html').read()
head = src[:src.index('<header class="hero"')]

P = dict(bg='#110f1d', sand='#f2b48a', sandDot='#c97f63', till='#8c5a86', tillDot='#5e3a62', sea='#2b2850', water='#8fd0ff',
         ink='#2a1631', onbg='#ece8f5', lab='#ece8f5', muted='#a39cbc', accent='#fd75a8', accent2='#7c9a62', bgOn='#ffffff',
         font='Space Grotesk', mono='JetBrains Mono')

CSS = """<style>
html{scrollbar-gutter:auto!important}
.reveal{opacity:1!important;transform:none!important}
.content::before{display:none}
.stat .num{white-space:nowrap;font-size:2.7rem}
.nav,.cmenu,.cm-scrim{display:none!important}
.photos.p3{grid-template-columns:2fr 1fr;align-items:start}
.photo--band img{aspect-ratio:16/6.4;object-position:50% 52%}
.split--img{grid-template-columns:1.25fr .75fr}
.split{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:start;margin-top:8px}
.split .col{display:flex;flex-direction:column;gap:18px}
.split .col p{color:var(--muted);font-size:1.08rem;line-height:1.65}
.split .col p.source{font-size:12px;line-height:1.6}
.split .col p strong{color:#fff;font-weight:600}
.photo--tall img{aspect-ratio:auto;object-fit:contain;background:#0c0b15}
.photo--plain img{aspect-ratio:auto}
.quote{padding:40px 44px;display:flex;flex-direction:column;gap:14px;background:linear-gradient(135deg,rgba(253,117,168,.16),rgba(143,116,224,.08)),var(--ink-2)}
.quote p{font:600 clamp(1.6rem,2.6vw,2.2rem)/1.2 var(--display);letter-spacing:-.02em;max-width:30ch;text-wrap:balance}
.diagram{padding:22px;display:flex;flex-direction:column;gap:16px}
.diagram svg{display:block;border-radius:12px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.fact{padding:24px;display:flex;flex-direction:column;gap:10px}
.fact h3{font:700 1.3rem/1.15 var(--display);letter-spacing:-.01em}
.fact p{color:var(--muted);font-size:.95rem;line-height:1.55}
.forces{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.force .num{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--pink);color:#fff;font:700 1rem var(--display);letter-spacing:0}
.force .ms-head{color:var(--pink)}
.figs{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.figs .fig{padding:26px 24px;display:flex;flex-direction:column;gap:8px}
.figs .fig b{font:600 2.6rem/1 var(--display);letter-spacing:-.03em;background:linear-gradient(120deg,var(--sun),var(--pink));-webkit-background-clip:text;background-clip:text;color:transparent}
.figs .fig span{color:var(--muted);font-size:.95rem;line-height:1.45}
.ctable{padding:12px 32px 20px}
.ctable td{text-align:right}.ctable thead th{text-align:right}.ctable thead th:first-child{text-align:left}
.ctable tbody th{color:var(--text)!important;font-family:var(--sans)!important;font-size:1rem!important;letter-spacing:0!important}
.ctable td{font-size:1.15rem}
.note{color:#fff;font:600 1.25rem/1.4 var(--display);max-width:44ch;border-left:3px solid var(--pink);padding-left:20px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.photos.three{grid-template-columns:1fr 1fr}
</style>"""


def esc_head(h, c):
    h = h.replace('<title>A century of retreat', f'<title>{c["title"]}')
    h = re.sub(r'<ul class="nav-links">.*?</ul>', '<ul class="nav-links">' + ''.join(
        f'<li><a href="#s{i}">{t}</a></li>' for i, t in enumerate(c['nav'], 1)) + '</ul>', h, flags=re.S)
    h = h.replace('Chapter 3 of 6</span>', f'Chapter {c["n"]} of 6</span>')
    h = h.replace(' aria-current="page"', '').replace('<span class="cm-here">You are here</span>', '')
    h = h.replace(f'<a href="#chapter-{c["n"]}"><span class="cm-n">0{c["n"]}</span><span class="cm-t">Chapter {c["n"]}</span></a>',
                  f'<a href="#top" aria-current="page"><span class="cm-n">0{c["n"]}</span><span class="cm-t">Chapter {c["n"]}</span><span class="cm-here">You are here</span></a>')
    h = h.replace('<a href="#top"><span class="cm-n">03</span><span class="cm-t">Chapter 3</span></a>', '<a href="#chapter-3"><span class="cm-n">03</span><span class="cm-t">Chapter 3</span></a>')
    h = h.replace('Chapter 3 of 6 · A century of retreat', f'Chapter {c["n"]} of 6 · {c["title"]}')
    h = h.replace('<a class="skip" href="#numbers">Skip the scroll story</a>', '')
    return h.replace('</head>', CSS + '</head>')


def photo(im, cls='photo'):
    s, w, h, alt, cap = im
    return f'<figure class="card {cls} reveal"><img src="{s}" width="{w}" height="{h}" alt="{alt}"><figcaption class="mono">{cap}</figcaption></figure>'


def stats(c):
    return '<dl class="stats reveal">' + ''.join(f'<div class="stat"><dd class="num">{a}</dd><dt class="label">{b}</dt></div>' for a, b in c['stats']) + '</dl>'


def sources(c):
    return '<div class="sources reveal" id="sources"><h3 class="kicker mono">// Sources</h3><ul class="mono">' + ''.join(f'<li>{s}</li>' for s in c['sources']) + '</ul></div>'


def cta(c):
    return (f'<section class="cta reveal" aria-labelledby="h-next"><p class="kicker mono">// Next — Chapter 0{c["next_n"]}</p>'
            f'<h2 id="h-next">{c["next_t"]}.</h2><div class="btns"><a class="btn btn--line" href="#prev">{c["prev"]}</a>'
            f'<a class="btn btn--light" href="#chapter-{c["next_n"]}">{c["nxt"]} <span aria-hidden="true">→</span></a></div></section>'
            f'<footer class="foot mono"><span>The Moving Bluff · Block Island Southeast Lighthouse · Chapter {c["n"]} of 6</span></footer>')


def ch1(c):
    im = c['img']
    return f"""
{stats(c)}
<section class="section" id="s1">
  <p class="kicker mono reveal">// 01 — How the island formed</p>
  <h2 class="reveal">{c['island_h']}</h2>
  <div class="split split--img">
    <div class="col">{''.join(f'<p>{p}</p>' for p in c['island'])}<p class="source mono">{c['island_src']}</p></div>
    {photo(im['bluffs'], 'photo photo--plain')}
  </div>
</section>
<section class="section" id="s2">
  <p class="kicker mono reveal">// 02 — What the bluff is made of</p>
  <h2 class="reveal">{c['made_h']}</h2>
  <figure class="card quote reveal"><p>{c['made_quote']}</p><figcaption class="source mono">{c['made_quote_src']}</figcaption></figure>
  <figure class="card diagram reveal">
    <div class="card__head"><p class="mono label-light">Inside the bluff · a cross-section</p><span class="pill pill--light mono">Illustrative</span></div>
    {D.strata(P)}
  </figure>
  <div class="two">{''.join(f'<p class="intro">{p}</p>' for p in c['made'])}</div>
  <p class="source mono">{c['made_src']}</p>
</section>
<section class="statement reveal" aria-label="Statement"><p class="statement__head">{c['statement']}</p><p class="mono statement__sub">{c['statement_sub']}</p></section>
<section class="section" id="s3">
  <p class="kicker mono reveal">// 03 — The site and its height</p>
  <h2 class="reveal">{c['site_h']}</h2>
  <div class="split">
    <div class="col">{''.join(f'<p>{p}</p>' for p in c['site'])}</div>
    <figure class="card diagram reveal"><div class="card__head"><p class="mono label-light">Height above the sea</p><span class="pill pill--light mono">Drawn to scale</span></div>{D.height(P)}</figure>
  </div>
  {photo(im['lantern'], 'photo photo--wide photo--band')}
  <div class="facts">{''.join(f'<article class="card fact reveal"><p class="mono violet">{a}</p><h3>{b}</h3><p>{t}</p></article>' for a, b, t in c['facts'])}</div>
  <p class="source mono">{c['site_src']}</p>
  <div class="photos p3">
    {photo(im['survey'], 'photo photo--plain')}
    {photo(im['plan'], 'photo photo--plain')}
  </div>
  {sources(c)}
</section>
{cta(c)}"""


def ch2(c):
    im = c['img']
    forces = ''.join(f"""<article class="ms-card force reveal"><div class="ms-head mono"><span class="num">{i}</span><span class="ms-tag">{a}</span></div>
      <h3>{h}</h3><p>{t}</p><dl class="ms-metrics"><div><dt>How fast</dt><dd>{f}</dd></div><div><dt>On site</dt><dd>{o}</dd></div></dl></article>"""
                     for i, (a, h, t, f, o) in enumerate(c['forces'], 1))
    figs = lambda L: '<div class="figs">' + ''.join(f'<div class="card fig reveal"><b>{a}</b><span>{b}</span></div>' for a, b in L) + '</div>'
    table = ('<div class="card ctable reveal"><table class="spec-table"><thead><tr><th scope="col">Indicator</th>' + ''.join(f'<th scope="col">{x}</th>' for x in c['table_cols']) +
             '</tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{r}</th>' + ''.join(f'<td>{v}</td>' for v in vals) + '</tr>' for r, vals in c['table']) + '</tbody></table></div>')
    return f"""
{stats(c)}
<section class="section" id="s1">
  <p class="kicker mono reveal">// 01 — The four erosion forces</p>
  <h2 class="reveal">{c['four_h']}</h2>
  <p class="intro reveal">{c['four_intro']}</p>
  <figure class="card diagram reveal"><div class="card__head"><p class="mono label-light">Where each force works</p><span class="pill pill--light mono">Illustrative</span></div>{D.forces(P)}</figure>
  <div class="forces">{forces}</div>
  <p class="note reveal">{c['four_note']}</p>
  <p class="source mono">{c['four_src']}</p>
</section>
<section class="statement reveal" aria-label="Statement"><p class="statement__head">{c['statement']}</p><p class="mono statement__sub">{c['statement_sub']}</p></section>
<section class="section" id="s2">
  <p class="kicker mono reveal">// 02 — Slow versus sudden</p>
  <h2 class="reveal">{c['slow_h']}</h2>
  <div class="split">
    <div class="col">
      <div class="studies" style="grid-template-columns:1fr;margin:0">{''.join(f'<article class="card study reveal"><p class="mono violet">{a}</p><h3>{b}</h3><p>{t}</p></article>' for a, b, t in c['slow'])}</div>
      {''.join(f'<p>{p}</p>' for p in c['slow_more'])}
      <p class="source mono">{c['slow_src']}</p>
    </div>
    {photo(im['sheet'], 'photo photo--plain')}
  </div>
</section>
<section class="section" id="s3">
  <p class="kicker mono reveal">// 03 — Rain and groundwater: the trends</p>
  <h2 class="reveal">{c['rain_h']}</h2>
  {figs(c['rain_figs'])}
  <div class="two">{''.join(f'<p class="intro">{p}</p>' for p in c['rain'])}</div>
  <p class="source mono">{c['rain_src']}</p>
  <div class="photos">{photo(im['land'])}{photo(im['lawn'])}</div>
</section>
<section class="section" id="s4">
  <p class="kicker mono reveal">// 04 — Waves and the sea: the trends</p>
  <h2 class="reveal">{c['sea_h']}</h2>
  {figs(c['sea_figs'])}
  <div class="two">{''.join(f'<p class="intro">{p}</p>' for p in c['sea'])}</div>
  <p class="source mono">{c['sea_src']}</p>
</section>
<section class="section" id="s5">
  <p class="kicker mono reveal">// 05 — Projected climate changes</p>
  <h2 class="reveal">{c['table_h']}.</h2>
  <p class="intro reveal">{c['table_lead']}</p>
  {table}
  <p class="source mono">{c['table_src']}</p>
  {sources(c)}
</section>
{cta(c)}"""


C1['nav'] = ['Formed', 'Layers', 'The site', 'Sources']
C2['nav'] = ['Four forces', 'Slow vs sudden', 'Rain', 'The sea', 'Projections']
for c, fn in ((C1, ch1), (C2, ch2)):
    html = esc_head(head, c) + '<main class="content">' + fn(c) + '</main>\n</body>\n</html>\n'
    open(f'{R}/Var1/chapter-{c["n"]}.html', 'w').write(html)
    print('wrote', c['n'], len(html))
