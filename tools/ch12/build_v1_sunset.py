"""Var1 "Paper carries the sunset" versions of Chapters 1 and 2 (after the Figma mockup 256:1505 and the live Ch3 page).
Built on Var1/styles.css (its .content paper rules) plus a small page stylesheet. Desktop capture sources for Figma;
the hero comes from the Figma Heroes board, so the page starts with the hill bands stepping down into paper.

usage: python3 build_v1_sunset.py   → writes Var1/sunset-chapter-1.html and Var1/sunset-chapter-2.html
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import C1, C2
import diagrams as D

R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
src = open(f'{R}/Var1/index.html').read()
head = src[:src.index('<body')]

PAPER, SAND = '#f8eee4', '#f2e0d1'
def pal(bg):
    return dict(bg=bg, sand='#e8a28c', sandDot='#c97b8c', till='#8e5a7c', tillDot='#4a2a4e', sea='#2e1f38', water='#3a78a8',
                ink='#2a1a2c', onbg='#2a1a2c', lab='#ffffff', muted='#8a7480', accent='#d9507a', accent2='#7c9a62', bgOn='#ffffff',
                seaLab='#c9a3b5', font='Space Grotesk', mono='JetBrains Mono')

HILLS = ('<div class="hills" aria-hidden="true"><svg viewBox="0 0 1440 160" preserveAspectRatio="none">'
         '<path fill="#e8a28c" d="M0 150C240 128 480 172 720 150C960 128 1200 128 1440 154V0H0Z"/>'
         '<path fill="#c97b8c" d="M0 104C240 86 480 122 720 104C960 86 1200 86 1440 108V0H0Z"/>'
         '<path fill="#8e5a7c" d="M0 56C240 42 480 70 720 56C960 42 1200 42 1440 60V0H0Z"/></svg></div>')

CSS = """<style>
html{scrollbar-gutter:auto!important}
.reveal{opacity:1!important;transform:none!important}
.nav,.cmenu,.cm-scrim,.skip{display:none!important}
body{background:#f8eee4}
.content::before{display:none}
.hills{background:#f8eee4}
.content .section h3.sx-h3{font:500 28px/1.2 var(--display);letter-spacing:-.01em;color:var(--p-ink)}
.content .section p.body{color:var(--p-body);font:400 18px/1.67 var(--sans);max-width:640px}
.sx-split{display:grid;grid-template-columns:minmax(0,560px) minmax(0,600px);justify-content:space-between;gap:64px;margin-top:40px;align-items:start}
.sx-split .col{display:flex;flex-direction:column;gap:20px}
.sx-split .col p{color:var(--p-body);font:400 18px/1.67 var(--sans)}
.sx-split .col p.source{font:400 13px/1.5 var(--sans);color:var(--p-faint);margin-top:8px}
.sx-two{display:grid;grid-template-columns:1fr 1px 1fr;margin-top:48px}
.sx-two::before{content:"";grid-column:2;grid-row:1 / span 9;background:var(--p-rule)}
.sx-two > p{color:var(--p-body);font:400 17px/1.65 var(--sans);padding-right:clamp(24px,4.2vw,60px)}
.sx-two > p:nth-child(even){grid-column:3;padding:0 0 0 clamp(24px,4.2vw,60px)}
.sx-two > p:nth-child(odd){grid-column:1}
.sx-two > p + p{margin-top:0}
.sx-two > p:nth-child(n+3){margin-top:20px}
.content .photo{display:grid;gap:12px;margin:0}
.content .photo img{display:block;width:100%;height:auto;aspect-ratio:auto;object-fit:fill}
.content .photo figcaption{color:var(--p-faint);font:400 12px/1.5 var(--mono);letter-spacing:.02em}
.content .sx-band img{aspect-ratio:16/6.4;object-fit:cover;object-position:50% 52%}
.sx-photos{display:grid;grid-template-columns:2fr 1fr;gap:40px 32px;margin-top:72px;align-items:start}
.sx-photos.even{grid-template-columns:1fr 1fr}
.sx-quote{margin:48px 0 0;max-width:880px;display:grid;gap:14px}
.sx-quote p{font:500 clamp(1.9rem,2.8vw,2.5rem)/1.2 var(--display);letter-spacing:-.02em;color:var(--p-plum);text-wrap:balance}
.sx-quote figcaption{color:var(--p-faint);font:400 13px/1.5 var(--sans)}
.sx-fig{margin:56px 0 0;display:grid;gap:14px}
.sx-fig__k{display:flex;gap:16px;align-items:baseline;color:var(--p-label);font:400 13px/1.3 var(--mono);letter-spacing:.02em}
.sx-fig__k span{color:var(--p-faint)}
.sx-fig svg{display:block;width:100%;height:auto}
.sx-rows{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--p-rule);margin-top:72px}
.sx-rows.two{grid-template-columns:repeat(2,1fr)}
.sx-rows > *{padding:24px 28px 28px 0;display:flex;flex-direction:column;gap:8px}
.sx-rows > * + *{border-left:1px solid var(--p-hair);padding-left:28px}
.sx-rows.two > :nth-child(3){border-left:0;padding-left:0}
.sx-rows.two > :nth-child(n+3){border-top:1px solid var(--p-hair)}
.sx-k{color:var(--p-label);font:400 12px/1.3 var(--mono);letter-spacing:.02em}
.sx-rows h3{font:500 22px/1.2 var(--display);letter-spacing:-.01em;color:var(--p-ink)}
.sx-rows p{color:var(--p-body);font:400 15px/1.55 var(--sans)}
.sx-rows p.sx-k,.sx-studies p.sx-k{color:var(--p-label);font:400 12px/1.3 var(--mono);letter-spacing:.02em}
.sx-force .sx-n{font:500 32px/1 var(--display);color:var(--p-hot)}
.sx-force h3{font-size:26px}
.sx-force dl{display:grid;grid-template-columns:96px 1fr;gap:6px 12px;margin-top:10px;padding-top:12px;border-top:1px solid var(--p-hair)}
.sx-force dt{color:var(--p-faint);font:400 12px/1.5 var(--mono);letter-spacing:.02em}
.sx-force dd{color:var(--p-ink);font:500 15px/1.45 var(--sans)}
.sx-note{margin-top:48px;max-width:760px;font:500 26px/1.3 var(--display);letter-spacing:-.01em;color:var(--p-plum)}
.sx-figs{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--p-rule);margin-top:48px}
.sx-figs > div{padding:24px 24px 0 0;display:flex;flex-direction:column;gap:10px}
.sx-figs > div + div{border-left:1px solid var(--p-hair);padding-left:24px}
.sx-figs b{font:500 56px/1 var(--display);letter-spacing:-.03em;color:var(--p-plum)}
.sx-figs > div:first-child b{color:var(--p-hot)}
.sx-figs span{color:var(--p-body);font:400 15px/1.5 var(--sans)}
.sx-studies{display:grid;border-top:1px solid var(--p-rule)}
.sx-studies article{padding:22px 0 24px;border-bottom:1px solid var(--p-hair);display:grid;gap:6px}
.sx-studies h3{font:500 26px/1.2 var(--display);color:var(--p-ink)}
.sx-studies p{color:var(--p-body);font:400 16px/1.6 var(--sans)}
.sx-table{width:100%;border-collapse:collapse;margin-top:40px;font-family:var(--sans)}
.sx-table th,.sx-table td{padding:16px 0;border-bottom:1px solid var(--p-hair);text-align:right;color:var(--p-ink);font-size:18px}
.sx-table thead th{color:var(--p-faint);font:400 13px/1.3 var(--mono);letter-spacing:.02em;border-bottom:1px solid var(--p-rule)}
.sx-table th:first-child{text-align:left}
.sx-table tbody th{font:400 17px/1.4 var(--sans);color:var(--p-body)}
.sx-table tbody tr:last-child th,.sx-table tbody tr:last-child td{border-bottom-color:var(--p-rule)}
.content .source{margin-top:28px}
.content .sources{margin-top:72px}
</style>"""


def esc_head(h, c):
    h = re.sub(r'<title>[^<]*</title>', f'<title>{c["title"]} · The Moving Bluff (paper)</title>', h)
    return h.replace('</head>', CSS + '</head>')


def photo(im, cls=''):
    s, w, h, alt, cap = im
    return f'<figure class="photo {cls} reveal"><img src="{s}" width="{w}" height="{h}" alt="{alt}"><figcaption>{cap}</figcaption></figure>'


def kicker(t):
    return f'<p class="kicker mono reveal">{t}</p>'


def statement(c):
    return (f'<section class="statement" aria-label="Statement"><div class="statement__in reveal"><p class="statement__head">{c["statement"]}</p>'
            f'<p class="statement__sub">{c["statement_sub"]}</p></div><span class="statement__sun" aria-hidden="true"></span></section>')


def sources(c):
    return ('<div class="sources reveal"><h3 class="kicker mono">Sources</h3><ul>' + ''.join(f'<li>{s}</li>' for s in c['sources']) + '</ul></div>')


def cta(c):
    return (f'<div class="band band--sand band--end"><section class="cta reveal" aria-labelledby="h-next"><p class="kicker mono">Next · Chapter 0{c["next_n"]}</p>'
            f'<h2 id="h-next">{c["next_t"]}.</h2><div class="btns"><a class="btn btn--line" href="#prev">{c["prev"]}</a>'
            f'<a class="btn btn--ink" href="#chapter-{c["next_n"]}">{c["nxt"]} <span aria-hidden="true">→</span></a></div></section>'
            f'<footer class="foot"><span>The Moving Bluff · Block Island Southeast Lighthouse · Chapter {c["n"]} of 6</span></footer></div>')


def two(paras):
    return '<div class="sx-two reveal">' + ''.join(f'<p>{p}</p>' for p in paras) + '</div>'


def ch1(c):
    im = c['img']
    facts = ''.join(f'<article><p class="sx-k">{a}</p><h3>{b}</h3><p>{t}</p></article>' for a, b, t in c['facts'])
    return f"""
{HILLS}
<section class="section" id="s1">
  {kicker('How the island formed')}
  <h2 class="reveal">{c['island_h']}</h2>
  <div class="sx-split">
    <div class="col">{''.join(f'<p>{p}</p>' for p in c['island'])}<p class="source">{c['island_src']}</p></div>
    {photo(im['bluffs'])}
  </div>
</section>
<div class="band band--sand">
<section class="section" id="s2">
  {kicker('What the bluff is made of')}
  <h2 class="reveal">{c['made_h']}</h2>
  <figure class="sx-quote reveal"><p>{c['made_quote']}</p><figcaption>{c['made_quote_src']}</figcaption></figure>
  <figure class="sx-fig reveal"><p class="sx-fig__k">Inside the bluff · a cross-section <span>Illustrative</span></p>{D.strata(pal(SAND))}</figure>
  {two(c['made'])}
  <p class="source">{c['made_src']}</p>
</section>
</div>
{statement(c)}
<section class="section" id="s3">
  {kicker('The site and its height')}
  <h2 class="reveal">{c['site_h']}</h2>
  <div class="sx-split">
    <div class="col">{''.join(f'<p>{p}</p>' for p in c['site'])}</div>
    <figure class="sx-fig reveal" style="margin-top:0"><p class="sx-fig__k">Height above the sea <span>Drawn to scale</span></p>{D.height(pal(PAPER), w=680)}</figure>
  </div>
  <div style="margin-top:72px">{photo(im['lantern'], 'sx-band')}</div>
  <div class="sx-rows reveal">{facts}</div>
  <p class="source">{c['site_src']}</p>
  <div class="sx-photos">{photo(im['survey'])}{photo(im['plan'])}</div>
  {sources(c)}
</section>
{cta(c)}"""


def ch2(c):
    im = c['img']
    forces = ''.join(f"""<article class="sx-force"><p class="sx-n">{i}</p><p class="sx-k">{a}</p><h3>{h}</h3><p>{t}</p>
      <dl><dt>How fast</dt><dd>{f}</dd><dt>On site</dt><dd>{o}</dd></dl></article>""" for i, (a, h, t, f, o) in enumerate(c['forces'], 1))
    figs = lambda L: '<div class="sx-figs reveal">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in L) + '</div>'
    table = ('<table class="sx-table reveal"><thead><tr><th scope="col">Indicator</th>' + ''.join(f'<th scope="col">{x}</th>' for x in c['table_cols']) +
             '</tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{r}</th>' + ''.join(f'<td>{v}</td>' for v in vals) + '</tr>' for r, vals in c['table']) + '</tbody></table>')
    studies = ''.join(f'<article><p class="sx-k">{a}</p><h3>{b}</h3><p>{t}</p></article>' for a, b, t in c['slow'])
    return f"""
{HILLS}
<section class="section" id="s1">
  {kicker('The four erosion forces')}
  <h2 class="reveal">{c['four_h']}</h2>
  <p class="intro reveal">{c['four_intro']}</p>
  <figure class="sx-fig reveal"><p class="sx-fig__k">Where each force works <span>Illustrative</span></p>{D.forces(pal(PAPER))}</figure>
  <div class="sx-rows two reveal">{forces}</div>
  <p class="sx-note reveal">{c['four_note']}</p>
  <p class="source">{c['four_src']}</p>
</section>
{statement(c)}
<div class="band band--sand">
<section class="section" id="s2">
  {kicker('Slow versus sudden')}
  <h2 class="reveal">{c['slow_h']}</h2>
  <div class="sx-split">
    <div class="col"><div class="sx-studies">{studies}</div>{''.join(f'<p>{p}</p>' for p in c['slow_more'])}<p class="source">{c['slow_src']}</p></div>
    {photo(im['sheet'])}
  </div>
</section>
</div>
<section class="section" id="s3">
  {kicker('Rain and groundwater: the trends')}
  <h2 class="reveal">{c['rain_h']}</h2>
  {figs(c['rain_figs'])}
  {two(c['rain'])}
  <p class="source">{c['rain_src']}</p>
  <div class="sx-photos even">{photo(im['land'])}{photo(im['lawn'])}</div>
</section>
<div class="band band--sand">
<section class="section" id="s4">
  {kicker('Waves and the sea: the trends')}
  <h2 class="reveal">{c['sea_h']}</h2>
  {figs(c['sea_figs'])}
  {two(c['sea'])}
  <p class="source">{c['sea_src']}</p>
</section>
</div>
<section class="section" id="s5">
  {kicker('Projected climate changes')}
  <h2 class="reveal">{c['table_h']}.</h2>
  <p class="intro reveal">{c['table_lead']}</p>
  {table}
  <p class="source">{c['table_src']}</p>
  {sources(c)}
</section>
{cta(c)}"""


if __name__ == '__main__':
    for c, fn in ((C1, ch1), (C2, ch2)):
        html = esc_head(head, c) + '<body class="paper"><main class="content">' + fn(c) + '</main>\n</body>\n</html>\n'
        open(f'{R}/Var1/sunset-chapter-{c["n"]}.html', 'w').write(html)
        print('wrote', c['n'], len(html))


# ---------------- Home ----------------
HOME_CSS = """<style>
.sx-lede{color:var(--p-body);font:400 20px/1.6 var(--sans);max-width:640px;margin-top:28px}
.sx-meta{margin-top:24px;color:var(--p-faint);font:400 13px/1.3 var(--mono);letter-spacing:.02em}
.sx-map{margin:56px 0 0;display:grid;gap:14px}
.sx-map svg{display:block;width:100%;height:auto}
.sx-map figcaption{display:flex;justify-content:space-between;gap:24px;color:var(--p-faint);font:400 12px/1.5 var(--mono);letter-spacing:.02em}
.sx-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:72px 40px;margin-top:56px}
.sx-card{display:flex;flex-direction:column;gap:10px;border-top:1px solid var(--p-rule);padding-top:20px}
.sx-card .art{position:relative;aspect-ratio:4/3;overflow:hidden;margin-bottom:10px}
.sx-card .art img,.sx-card .art svg{display:block;width:100%;height:100%;object-fit:cover}
.sx-card .tag{position:absolute;left:12px;bottom:12px;background:var(--paper);color:var(--p-ink);font:400 11px/1 var(--mono);letter-spacing:.04em;padding:6px 8px}
.sx-card .meta{display:flex;justify-content:space-between;color:var(--p-faint);font:400 12px/1.3 var(--mono);letter-spacing:.02em}
.sx-card .meta b{color:var(--p-label);font-weight:400}
.sx-card h3{font:500 28px/1.15 var(--display);letter-spacing:-.015em;color:var(--p-ink)}
.sx-card p{color:var(--p-body);font:400 16px/1.55 var(--sans)}
.sx-card a{margin-top:6px;color:var(--p-ink);font:500 15px/1.3 var(--sans);text-decoration:underline;text-underline-offset:3px}
.sx-card .off{margin-top:6px;color:var(--p-faint);font:400 15px/1.3 var(--sans)}
.content .statement .kicker{color:#f2a0b8}
.sx-start .btns{display:flex;gap:12px;margin-top:8px}
.sx-start .btn--sun{background:#f6c9b0;color:#2e1f38}
.sx-start .btn--ghost{border:1px solid #c9a3b5;color:#f6c9b0}
.foot--home{display:flex;justify-content:space-between}
.foot--home nav{display:flex;gap:28px}
.foot--home a{color:var(--p-ink)}
</style>"""


def survey_map(w=1200, h=440):
    import math
    def edge(x0, amp, ph, n=7):
        pts = []
        for i in range(0, 41):
            y = 24 + (h - 48) * i / 40
            pts.append(f'{x0 + amp * math.sin(i / 40 * n * math.pi + ph) + amp * .45 * math.sin(i / 40 * 17 + ph * 2):.1f},{y:.1f}')
        return pts
    today = edge(560, 14, 0.4)
    lines = [(700, 'Mid-1900s', 0.9), (820, 'Early 1900s', 1.7), (940, '1875', 2.6)]
    s = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Illustrative map: dashed lines mark surveyed bluff edges, each one further out to sea than the next; the pink line is today’s edge, with the lighthouse inland of it." xmlns="http://www.w3.org/2000/svg">',
         f'<rect width="{w}" height="{h}" fill="#2e1f38"/>',
         f'<path d="M0,0 L{today[0].split(",")[0]},0 L' + ' L'.join(today) + f' L{today[-1].split(",")[0]},{h} L0,{h} Z" fill="#e8a28c"/>',
         f'<path d="M{today[0].split(",")[0]},0 L' + ' L'.join(today) + f' L{today[-1].split(",")[0]},{h} L1000,{h} L1000,0 Z" fill="#f8eee4" opacity=".12"/>']
    for x0, lab, ph in lines:
        pts = edge(x0, 12, ph)
        s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#f6c9b0" stroke-width="2" stroke-dasharray="7 7" opacity=".85"/>')
        s.append(f'<text x="{x0 + 26}" y="40" transform="rotate(90 {x0 + 26} 40)" font-family="JetBrains Mono" font-size="12" letter-spacing="1.2" fill="#f6c9b0">{lab.upper()}</text>')
    s.append(f'<polyline points="{today[0].split(",")[0]},0 {" ".join(today)} {today[-1].split(",")[0]},{h}" fill="none" stroke="#d9507a" stroke-width="4"/>')
    s.append(f'<text x="598" y="40" transform="rotate(90 598 40)" font-family="JetBrains Mono" font-size="12" letter-spacing="1.2" fill="#d9507a" font-weight="500">TODAY</text>')
    s.append('<circle cx="300" cy="220" r="11" fill="#f2c14e" stroke="#2a1a2c" stroke-width="2"/>')
    s.append('<text x="300" y="262" text-anchor="middle" font-family="Space Grotesk" font-size="20" font-weight="500" fill="#2a1a2c">Lighthouse</text>')
    s.append(f'<text x="24" y="{h - 22}" font-family="JetBrains Mono" font-size="12" letter-spacing="1.2" fill="#4a2a4e">ISLAND</text>')
    s.append(f'<text x="{w - 24}" y="{h - 22}" text-anchor="end" font-family="JetBrains Mono" font-size="12" letter-spacing="1.2" fill="#c9a3b5">OCEAN</text>')
    s.append('</svg>')
    return ''.join(s)


def art(kind):
    if kind == 'slump':   # Ch4: a wedge of bluff slumping toward the sea, storm sky
        return ('<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="300" fill="#4a2a4e"/>'
                '<path d="M0,120 L190,120 L232,250 L0,250 Z" fill="#e8a28c"/><path d="M196,132 L262,150 L300,262 L224,262 Z" fill="#c97b8c"/>'
                '<path d="M0,120 L190,120" stroke="#7c9a62" stroke-width="5"/><rect y="250" width="400" height="50" fill="#2e1f38"/>'
                '<path d="M300,40 l-22,46 h18 l-14,40" stroke="#f2c14e" stroke-width="4" fill="none" stroke-linejoin="round"/></svg>')
    return ('<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="300" fill="#f2e0d1"/>'   # Ch6: morning, future edge
            '<circle cx="300" cy="96" r="44" fill="#f2c14e"/><path d="M0,170 L250,170 C276,176 290,206 300,250 L0,250 Z" fill="#e8a28c"/>'
            '<path d="M0,170 L250,170" stroke="#7c9a62" stroke-width="5"/><path d="M180,170 C200,200 208,226 214,250" stroke="#d9507a" stroke-width="3" stroke-dasharray="8 7" fill="none"/>'
            '<path d="M86,170 L92,118 L108,118 L114,170 Z" fill="#2a1a2c"/><rect x="90" y="104" width="20" height="14" fill="#f2c14e"/><path d="M88,104 L100,92 L112,104 Z" fill="#2a1a2c"/>'
            '<rect y="250" width="400" height="50" fill="#2e1f38"/></svg>')


HOME_CARDS = [
    (1, 'How the bluff formed', 'Block Island is made of loose leftovers from an ice sheet: sand, gravel, clay and stone, piled up in layers. Those layers are the reason the cliff wears away so easily.', ('img', '../images/ch1-lantern-2015.jpg', 'Looking out through the lantern’s glass over the Mohegan Bluffs and the Atlantic, 2015.'), 'Read chapter 1'),
    (2, 'What wears it down', 'Rain, runoff, underground springs and waves all chip away at the bluff. Waves work a little every day, while big storms can take a lot at once.', ('img', '../images/ch2-station-58.jpg', 'The lighthouse and keeper’s house beside a wide lawn running out to the Atlantic, 2015.'), 'Read chapter 2'),
    (3, 'A century of retreat', 'Between 1875 and 1988, the edge moved back about 260 feet, and it moved in bursts rather than at a steady pace.', ('img', '../images/aerial-1962.jpg', 'U.S. Coast Guard aerial view of the light station and the bluff, 1962.'), 'Read chapter 3'),
    (4, 'When the cliff lets go', 'Sometimes whole sections of the cliff slump off at once. A few big storms have taken a large share of the cliff in just a few years.', ('art', 'slump'), None),
    (5, 'Moving the lighthouse', 'By the 1990s the edge was so close that the lighthouse had to be moved. How do you move a brick lighthouse that weighs nearly 2,000 tons?', ('img', '../images/aerial-1951.jpg', 'U.S. Coast Guard aerial photograph of the light station, 1951.'), 'Read chapter 5'),
    (6, 'What happens next', 'At the rates measured so far, the edge could reach the lighthouse again in a generation or two, and sooner if erosion speeds up.', ('art', 'future'), None),
]


def home():
    cards = ''
    for n, t, d, a, link in HOME_CARDS:
        pic = (f'<img src="{a[1]}" alt="{a[2]}">' if a[0] == 'img' else art(a[1]) + '<span class="tag">Photo to come</span>')
        foot = f'<a href="#chapter-{n}">{link} <span aria-hidden="true">→</span></a>' if link else '<p class="off">Not in this prototype</p>'
        cards += (f'<article class="sx-card"><div class="art">{pic}</div><p class="meta"><b>0{n}</b><span>Chapter {n} of 6</span></p>'
                  f'<h3>{t}</h3><p>{d}</p>{foot}</article>')
    return f"""
{HILLS}
<section class="section" id="chapters-intro">
  {kicker('Six chapters')}
  <h2 class="reveal">One bluff. Six chapters.</h2>
  <p class="sx-lede reveal">This is the story of one cliff and the lighthouse on top of it. It starts with how the cliff was made, then looks at what wears it away, how far it has moved, and what that means for the lighthouse. You can read the chapters in order or jump to the one that interests you most.</p>
  <p class="sx-meta">About 10 minutes</p>
</section>
<div class="band band--sand">
<section class="section" id="record">
  {kicker('The survey record')}
  <h2 class="reveal">Every line is further inland.</h2>
  <p class="intro reveal">Each dashed line on the map marks a place where surveyors once found the edge of the bluff. The pink line is where the edge is today. By 1993, the edge had come so close that the lighthouse itself was lifted and rolled inland to stay ahead of it.</p>
  <figure class="sx-map reveal"><p class="sx-fig__k">Bluff edge · survey by survey <span>Illustrative</span></p>{survey_map()}
    <figcaption><span>Edge positions illustrative</span><span>Final art: NPS bluff-edge map and aerial surveys</span></figcaption></figure>
</section>
</div>
<section class="section" id="chapters">
  {kicker('The chapters')}
  <h2 class="reveal">The story in six chapters.</h2>
  <p class="intro reveal">Each chapter answers the question the last one raises.</p>
  <div class="sx-cards">{cards}</div>
</section>
<section class="statement sx-start" aria-label="Start here"><div class="statement__in reveal">
  <p class="kicker mono">Start here · Chapter 01</p>
  <p class="statement__head">How the bluff formed.</p>
  <p class="statement__sub">What is this cliff made of, and why is it so easy to wear away?</p>
  <div class="btns"><a class="btn btn--sun" href="#chapter-1">Chapter 01 <span aria-hidden="true">→</span></a><a class="btn btn--ghost" href="#record">See the survey lines</a></div>
</div><span class="statement__sun" aria-hidden="true"></span></section>
<div class="band band--sand band--end">
<footer class="foot foot--home"><span>The Moving Bluff · Block Island Southeast Lighthouse</span><nav><a href="#chapters">Chapters</a><a href="#about">About the lighthouse</a><a href="#accessibility">Accessibility</a></nav></footer>
</div>"""


if __name__ == '__main__':
    c = dict(title='Home')
    html = esc_head(head, c).replace('</head>', HOME_CSS + '</head>') + '<body class="paper"><main class="content">' + home() + '</main>\n</body>\n</html>\n'
    open(f'{R}/Var1/sunset-home.html', 'w').write(html)
    print('wrote home', len(html))
