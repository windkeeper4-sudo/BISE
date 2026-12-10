"""Var2: phone layout (one screen per swipe, the Chapter 3 pattern) for Home, Chapter 1 and Chapter 2.
Wording is the desktop wording (content.py for the chapters, the live Home page for Home); long sections are split
so each screen fits 390 x 720. Re-runnable: replaces its own block.

usage: python3 phone_v2.py   (from tools/ch12)"""
import re
import json
from content import C1, C2
from phdia import strata_ph, forces_ph, height_ph

R = '/home/claude/bise/Var2'
P = dict(bg='#fdfefd', sand='#ffa802', sandDot='#d98a00', till='#212445', tillDot='#4a4e80', sea='#00a9ff', water='#00a9ff',
         ink='#212445', onbg='#212445', lab='#fdfefd', muted='#6b6f8c', accent='#ff73a5', accent2='#212445', bgOn='#212445',
         font='Gabarito', mono='Instrument Sans')  # build_v2.py's palette
CH3 = open(f'{R}/chapter-3.html').read()
HEAD = re.search(r'  <header class="ph-head">.*?</header>\n', CH3, re.S).group(0)

CSS = """<style id="phone-v2">
@media (max-width: 760px) {
  .ph-body.sm { font-size: 16px; line-height: 1.55; }
  .ph-say.md { font-size: 30px; }
  .ph-dia { background: var(--light); padding: 14px 14px 12px; border-radius: 0 60px 0 0; display: grid; gap: 10px; }
  .ph-dia svg { display: block; width: 100%; height: auto; }
  .ph-dia .tag { justify-self: start; font-size: 12px !important; padding: 7px 12px; }
  .ph-key { display: grid; gap: 7px; font-size: 13.5px; line-height: 1.4; }
  .ph-key li { display: grid; grid-template-columns: 24px 1fr; gap: 10px; align-items: start; }
  .ph-key .sw { width: 24px; height: 14px; margin-top: 2px; border-radius: 4px; }
  .ph-key .sw.line { height: 0; margin-top: 9px; border-top: 4px dashed var(--sw); border-radius: 0; }
  .ph-key .n { width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center; font: 800 13px/1 var(--display); color: var(--ink); }
  .ph-key b { font-weight: 800; font-family: var(--display); }
  .ph-card p { font-size: 15.5px; line-height: 1.45; }
  .ph-card .ff { font-size: 13px; line-height: 1.4; opacity: .85; }
  .ph-card .ff b { font-family: var(--display); font-weight: 800; }
  .s-ink .ph-card { --tx: var(--ink); }
  .ph-cards.two .ph-card { padding: 16px 18px; }
  .ph-photo { margin: 0; display: grid; gap: 8px; }
  .ph-photo img { width: 100%; height: auto; display: block; }
  .ph-photo.crop img { aspect-ratio: 4 / 3; object-fit: cover; }
  .ph-photo figcaption { font-size: 12.5px; line-height: 1.35; }
  .ph-grid .pg-a img, .ph-grid .pg-c img { aspect-ratio: auto; }
  .ph-grid.site .pg-b img { height: 100%; object-fit: cover; }
  .ph-rail.facts li { padding-bottom: 18px; font-size: 16px; }
  .ph-rail.facts strong { font-size: 24px; }
  .ph-rail .pr-when { justify-self: start; font: 800 12px/1 var(--display); padding: 6px 10px; border-radius: var(--pill); background: var(--ink); color: var(--light); }
  .ph-tbl { background: var(--light); border-radius: 0 40px 0 0; padding: 12px 14px; font-size: 13.5px; }
  .ph-tbl .hd, .ph-tbl .vals { display: grid; grid-template-columns: repeat(4, 1fr); text-align: right; }
  .ph-tbl .hd { font: 800 12px/1 var(--display); padding-bottom: 8px; border-bottom: 3px solid var(--ink); }
  .ph-tbl .row { padding: 7px 0 6px; border-bottom: 1px solid color-mix(in oklab, var(--ink) 25%, transparent); }
  .ph-tbl .row:last-child { border-bottom: 0; }
  .ph-tbl .ind { line-height: 1.3; }
  .ph-tbl .vals { font: 800 17px/1.2 var(--display); margin-top: 3px; }
  .ph-tbl .vals span:last-child { color: #d4386f; }
  .ph-ch { display: grid; grid-template-columns: 120px 1fr; gap: 6px 14px; padding: 12px 0 14px; border-top: 3px solid var(--ink); align-items: start; }
  .ph-ch .ph-ch-img { grid-row: span 3; aspect-ratio: 1; overflow: hidden; background: var(--ink); margin: 0; border-radius: 0 0 40px 0; }
  .ph-ch .ph-ch-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .ph-ch .ph-ch-img[data-tiles] { display: grid; grid-template-columns: 1fr 1fr; }
  .ph-ch .ph-ch-img[data-tiles] .t { aspect-ratio: 1; }
  .ph-ch .n { font: 800 13px/1 var(--display); color: #5a5e80; }
  .ph-ch h3 { font: 900 22px/1 var(--display); text-transform: uppercase; }
  .ph-ch p { font-size: 15px; line-height: 1.45; grid-column: 2; }
  .ph-ch .lnk, .ph-ch .note { grid-column: 1 / -1; font: 800 15px/1 var(--display); }
  .ph-ch .note { font-weight: 700; font-size: 13px; color: #5a5e80; }
  .s-ink .ph-strong { color: var(--light); }
  .ph-statement { font: 800 22px/1.3 var(--display); }
  .ph-map { background: var(--light); border-radius: 0 60px 0 0; overflow: hidden; }
  .ph-map svg { display: block; width: 100%; height: auto; }
  .ph-cta { display: flex; flex-direction: column; align-items: flex-start; gap: 10px; }
  .pc-intro p { font-size: 17px; line-height: 1.45; }
  .s-cover .pc-fig.fig-b { aspect-ratio: 16 / 10; }
  .ph-photo.tall img { max-height: 470px; width: auto; max-width: 100%; }
  .ph-ch { grid-template-columns: 1fr auto; gap: 6px 12px; padding: 0 0 14px; border-top: 0; }
  .ph-ch .ph-ch-img { grid-row: auto; grid-column: 1 / -1; aspect-ratio: 16 / 6; border-radius: 0 0 60px 0; }
  .ph-ch .ph-ch-img[data-tiles] { grid-template-columns: repeat(4, 1fr); align-content: center; }
  .ph-ch .n { grid-column: 1; margin-top: 6px; } .ph-ch h3 { grid-column: 1 / -1; } .ph-ch p { grid-column: 1 / -1; font-size: 15px; }
  .ph-ch + .ph-ch { padding-top: 14px; border-top: 3px solid var(--ink); }
}
</style>"""


def svg_at(html, needle):
    i = html.index(needle)
    return html[i:html.index('</svg>', i) + 6]


def scr(name, body, cls='s-paper'):
    return f'\n    <section class="screen {cls}" data-name="{name}">\n{body}\n    </section>\n'


def cover(art, eyebrow, top, big, intro, extra=''):
    n = len(big)
    return scr('Cover', f"""      <div class="pc-grid">
        <div class="pc-fig fig-b" aria-hidden="true">{art}</div>
        <p class="pc-top"><span class="eyebrow">{eyebrow}</span><span>{top}</span></p>
        <p class="pc-big fill"><span class="fit" data-echo="10" data-echo-fill style="--len:{n}">{big}</span></p>
        <div class="pc-intro"><p>{intro}</p>{extra or '<button type="button" class="btn btn-sm" data-goto="1">Swipe to begin →</button>'}</div>
      </div>""", 's-cover')


def tile(spec):
    return f'<i class="t" data-tile="{spec}" aria-hidden="true"></i>'


def princ(items):
    return '      <ul class="ph-princ">' + ''.join(f'<li>{tile(t)}<strong>{a}</strong><span>{b}</span></li>' for t, a, b in items) + '</ul>'


def key(items):
    return '<ul class="ph-key">' + ''.join(f'<li>{a}<span>{b}</span></li>' for a, b in items) + '</ul>'


def sources(c, src_more=''):
    return scr('Sources', '      <p class="ph-k">Sources</p>\n      <ul class="ph-sources">' + ''.join(f'<li>{s}</li>' for s in c['sources']) + f'</ul>{src_more}')


def nxt(w1, w2, back, back_href, fwd, fwd_href, k='Next'):
    return scr('Next chapter', f"""      <p class="ph-k">{k}</p>
      <p class="ph-huge fill"><span class="fit" style="--len:{len(w1)}">{w1}</span><span class="fit" data-echo="2" style="--len:{len(w2)}">{w2}</span></p>
      <div class="ph-btns"><a class="btn btn-line" href="{back_href}">{back}</a><a class="btn" href="{fwd_href}">{fwd} <span aria-hidden="true">→</span></a></div>
      <div class="ph-tiles" aria-hidden="true" data-tiles="q:sky/light/3 lh:ink circ:amber/ink | waves:ink/sky h:pink/ink/2 q:amber/ink/1"></div>""", 's-ink')


def statement(word, text, sub):
    return scr('Statement', f"""      <p class="ph-huge fill"><span class="fit" data-echo="3" data-echo-inks style="--len:{len(word)}">{word}</span></p>
      <p class="ph-statement">{text}</p>
      <p class="ph-src">{sub}</p>""", 's-sky')


def img(c, k):
    src, w, h, alt, cap = c['img'][k]
    return src, w, h, alt, cap


def photo(c, k, cls=''):
    src, w, h, alt, cap = img(c, k)
    return f'      <figure class="ph-photo {cls}"><img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure>'


def ch1(c, page):
    art = svg_at(page, '<svg class="art"')
    m, st, f = c['made'], c['site'], c['facts']
    card = lambda title, txt, tb, tx='': f'<div class="ph-card" style="--tb:var(--{tb}){";--tx:var(--" + tx + ")" if tx else ""}"><strong>{title}</strong><p>{txt}</p></div>'
    rail = lambda items: '      <div class="ph-rail facts"><ol>' + ''.join(f'<li><span class="pr-when">{a}</span><strong>{b}</strong><span>{t}</span></li>' for a, b, t in items) + '</ol></div>'
    sb, sv, sl = img(c, 'survey'), img(c, 'plan'), img(c, 'lantern')
    s = [cover(art, 'Chapter 1 of 6', 'How the bluff', 'Formed.', c['q']),
         scr('Island', f"""      <p class="ph-k">How the island formed</p>
      <h2 class="ph-say">Built at the edge of the ice.</h2>
      <p class="ph-body">{c['island'][0]}</p>"""),
         scr('The island in numbers', f"""      <p class="ph-k">The island in numbers</p>
{princ([('circ:amber/ink', '26–28,000 years', 'since the island formed at the outer edge of the Laurentide ice sheet.'),
        ('h:pink/ink/0', '~20,000 years', 'since the last ice age left the glacial deposits the island is made of.'),
        ('stripes:sky/ink', '12 miles', '(19.3 km) off the coast of Rhode Island, alongside Nantucket and Martha’s Vineyard.')])}
      <p class="ph-src">{c['island_src']}</p>"""),
         scr('Archive', f"""      <p class="ph-k">From the archive</p>
{photo(c, 'bluffs')}"""),
         scr('Made of', f"""      <p class="ph-k">What the bluff is made of</p>
      <h2 class="ph-say">Loose sand over packed till.</h2>
      <p class="ph-body ph-strong">{c['made_quote']}</p>
      <p class="ph-src">{c['made_quote_src']}</p>""", 's-amber'),
         scr('Inside the bluff', f"""      <p class="ph-k">Inside the bluff</p>
      <figure class="ph-dia"><span class="tag">Illustrative cross-section</span>{strata_ph(P, 'v2p')}</figure>
      {key([(f'<span class="sw" style="background:{P["sand"]}"></span>', '<b>Upper layer</b> · loose sand and gravel, water passes through'),
            (f'<span class="sw" style="background:{P["till"]}"></span>', '<b>Lower layer</b> · packed glacial till'),
            (f'<span class="sw line" style="--sw:{P["water"]}"></span>', '<b>Water</b> runs sideways along the layers and out of the face as springs')])}"""),
         scr('Layers', '      <p class="ph-k">The layers</p>\n      <div class="ph-cards two">' + card('Upper layer', m[0], 'light') + card('Clay and storms', m[1], 'pink') + '</div>', 's-ink'),
         scr('Layers, cont.', '      <p class="ph-k">The layers</p>\n      <div class="ph-cards two">' + card('Where they meet', m[2], 'sky') + card('Already weakened', m[3], 'amber') + f'</div>\n      <p class="ph-src" style="color:var(--light)">{c["made_src"]}</p>', 's-ink'),
         statement('Layers', 'The layers themselves drive the erosion.', c['statement_sub'] + '.'),
         scr('Site and height', f"""      <p class="ph-k">The site and its height</p>
      <h2 class="ph-say md">An ideal spot, on a cliff that wears away.</h2>
      <p class="ph-body sm">{st[2]}</p>
      <figure class="ph-photo crop"><img src="{sl[0]}" width="{sl[1]}" height="{sl[2]}" alt="{sl[3]}" loading="lazy"><figcaption>2015 · from inside the lantern, looking over the Mohegan Bluffs and the Atlantic · HAER, LOC</figcaption></figure>""", 's-pink'),
         scr('Height', f"""      <p class="ph-k">Height above the sea · to scale</p>
      <figure class="ph-dia">{height_ph(P)}</figure>
      {key([(f'<span class="sw" style="background:{P["accent"]}"></span>', '<b>214 ft</b> · the light'),
            (f'<span class="sw" style="background:{P["ink"]}"></span>', '<b>157 ft</b> · the ground at the base of the lighthouse')])}
      <p class="ph-body sm">{st[1]}</p>"""),
         scr('Around the light', '      <p class="ph-k">Around the light</p>\n' + rail(f[:2]), 's-pink'),
         scr('Around the light, cont.', '      <p class="ph-k">Around the light</p>\n' + rail(f[2:]) + f'\n      <p class="ph-src">{c["site_src"]}</p>', 's-pink'),
         scr('On paper', f"""      <p class="ph-k">The site on paper</p>
      <div class="ph-grid site">
        <figure class="pg-a"><img src="{sb[0]}" width="{sb[1]}" height="{sb[2]}" alt="{sb[3]}" loading="lazy"><figcaption>1872 · preliminary survey of the site · HAER, LOC</figcaption></figure>
        <i class="t q pg-t" style="--tb:var(--amber);--tf:var(--ink);--r:1" data-turn="1" aria-hidden="true"><b></b></i>
        <figure class="pg-b"><img src="{sv[0]}" width="{sv[1]}" height="{sv[2]}" alt="{sv[3]}" loading="lazy"><figcaption>1988 and 2015 bluff lines</figcaption></figure>
      </div>
      <p class="ph-src">Site plan with the 1988 and 2015 bluff lines and the lighthouse’s former spot · HAER, Library of Congress</p>"""),
         sources(c),
         nxt('What wears', 'it down', '← Home', 'index.html', 'Chapter 02', 'chapter-2.html', 'Next · Chapter 02')]
    groups = [['0', 'Cover', 'Cover'], ['I', 'How the Island Formed', 'Island'], ['II', 'What It’s Made Of', 'Made of'],
              ['III', 'The Site and Its Height', 'Site and height'], ['§', 'Sources', 'Sources']]
    return s, groups


def ch2(c, page):
    art = svg_at(page, '<svg class="art"')
    cols = ['amber', 'pink', 'sky', 'light']
    def fc(i):
        a, h, t, fast, on = c['forces'][i]
        return (f'<div class="ph-card" style="--tb:var(--{cols[i]})"><strong>{i + 1} · {h}</strong><p>{t}</p>'
                f'<p class="ff"><b>How fast</b> · {fast}<br><b>On site</b> · {on}</p></div>')
    sm, r, sea = c['slow_more'], c['rain'], c['sea']
    stat = lambda a, b, cl='': f'<div class="ph-stat"><span class="ph-fig {cl}">{a}</span><span>{b}</span></div>'
    rows = ''.join(f'<div class="row"><p class="ind">{a}</p><div class="vals">' + ''.join(f'<span>{v}</span>' for v in vals) + '</div></div>' for a, vals in c['table'])
    sh = img(c, 'sheet')
    s = [cover(art, 'Chapter 2 of 6', 'What wears it', 'Down.', c['q']),
         scr('Four forces', f"""      <p class="ph-k">The four erosion forces</p>
      <h2 class="ph-say">Four forces, top to bottom.</h2>
      <p class="ph-body sm">{c['four_intro']}</p>
      <div class="ph-cards"><div class="ph-card" style="--tb:var(--ink);--tx:var(--light)"><strong>Stopping one is not enough</strong><p>Even if the runoff at the top is controlled, waves keep eating away at the bottom, so the resilience plan looks at combinations of solutions.</p></div></div>"""),
         scr('Where each force works', f"""      <p class="ph-k">Where each force works</p>
      <figure class="ph-dia"><span class="tag">Illustrative cross-section</span>{forces_ph(P)}</figure>
      {key([(f'<span class="n" style="background:{x}">{i}</span>', t) for i, (x, t) in enumerate([(P['accent'], '<b>Rain</b> hits the face'), (P['accent'], '<b>Runoff</b> pours over the edge'), (P['accent'], '<b>Seepage</b> · springs burst from the cliff'), (P['accent'], '<b>Waves</b> eat the base')], 1)])}"""),
         scr('Rain and runoff', '      <p class="ph-k">Force by force · 1 and 2</p>\n      <div class="ph-cards two">' + fc(0) + fc(1) + '</div>', 's-ink'),
         scr('Seepage and waves', '      <p class="ph-k">Force by force · 3 and 4</p>\n      <div class="ph-cards two">' + fc(2) + fc(3) + f'</div>\n      <p class="ph-src" style="color:var(--light)">{c["four_src"]}</p>', 's-ink'),
         statement('Sudden', 'Slow and steady, then all at once.', c['statement_sub'] + '.'),
         scr('Slow versus sudden', f"""      <p class="ph-k">Slow versus sudden</p>
      <h2 class="ph-say">Waves wear. Storms strike.</h2>
      <div class="ph-cards two">""" + ''.join(f'<div class="ph-card" style="--tb:var(--{tb}){tx}"><strong>{a} · {b}</strong><p>{t}</p></div>' for (a, b, t), tb, tx in zip(c['slow'], ('amber', 'ink'), ('', ';--tx:var(--light)'))) + '</div>'),
         scr('Waves, not sea level', f"""      <p class="ph-k">Waves, not sea level</p>
      <p class="ph-body ph-strong">{sm[0]}</p>
      <p class="ph-body sm">{sm[1]}</p>
      <p class="ph-body sm">{sm[2]}</p>""", 's-amber'),
         scr('The cliff edge', f"""      <p class="ph-k">From the archive</p>
      <figure class="ph-photo tall"><img src="{sh[0]}" width="{sh[1]}" height="{sh[2]}" alt="{sh[3]}" loading="lazy"><figcaption>HAER sheet 2 of 12, 1988 · the site and cliff edge, with a piece about 10–12 ft deep and 50–100 ft long lost since 1982 · LOC</figcaption></figure>
      <p class="ph-src">{c['slow_src']}</p>"""),
         scr('Rain and groundwater', f"""      <p class="ph-k">Rain and groundwater · the trends</p>
      <h2 class="ph-say md">Wetter, and in bigger bursts.</h2>
      {stat('16%', 'more rain and snow each year in Rhode Island than in 1950')}{stat('2×', 'as many storms that drop 2 inches of rain in a day as in the mid-1900s', 'pink')}{stat('60%', 'more extreme rain and snow storms in the Northeast since 1958', 'amber')}{stat('4–6 in', 'more rain and snow a year expected by the middle of this century')}""", 's-ink s-studies'),
         scr('Rain on the island', f"""      <p class="ph-k">Rain on the island</p>
      <p class="ph-body sm">{r[0]}</p>
      <p class="ph-body sm">{r[1]}</p>"""),
         scr('Groundwater', f"""      <p class="ph-k">Groundwater</p>
      <p class="ph-body ph-strong">{r[2]}</p>
{photo(c, 'lawn', 'crop')}""", 's-pink'),
         scr('Drainage', f"""      <p class="ph-k">Where the water starts</p>
      <p class="ph-body sm">{r[3]}</p>
{photo(c, 'land', 'crop')}
      <p class="ph-src">{c['rain_src']}</p>"""),
         scr('Waves and the sea', f"""      <p class="ph-k">Waves and the sea · the trends</p>
      <h2 class="ph-say md">Higher seas, stronger storms.</h2>
{princ([('waves:sky/ink', '10+ in', 'of sea-level rise along coastal Rhode Island since 1930'), ('h:amber/ink/1', '10–12 in', 'more expected by 2050'),
        ('q:pink/ink/0', '1–4 ft', 'more by 2100 if emissions stay high'), ('circ:ink/sky', '6–8 ft', 'storm surge possible as hurricanes get stronger')])}""", 's-sky'),
         scr('Rising seas', f"""      <p class="ph-k">Rising seas</p>
      <p class="ph-body sm">{sea[0]}</p>
      <p class="ph-body sm">{sea[1]}</p>"""),
         scr('Freeze and thaw', f"""      <p class="ph-k">Freeze and thaw</p>
      <p class="ph-body ph-strong">{sea[2]}</p>
      <p class="ph-src">{c['sea_src']}</p>""", 's-amber'),
         scr('Climate changes', f"""      <p class="ph-k">Projected climate changes</p>
      <p class="ph-body sm">{c['table_lead']}</p>
      <div class="ph-tbl"><div class="hd">{''.join(f'<span>{x}</span>' for x in c['table_cols'])}</div>{rows}</div>
      <p class="ph-src">{c['table_src']}</p>"""),
         sources(c),
         nxt('A century of', 'retreat', '← Chapter 01', 'chapter-1.html', 'Chapter 03', 'chapter-3.html', 'Next · Chapter 03')]
    groups = [['0', 'Cover', 'Cover'], ['I', 'Four Forces', 'Four forces'], ['II', 'Slow Versus Sudden', 'Slow versus sudden'],
              ['III', 'Rain and Groundwater', 'Rain and groundwater'], ['IV', 'Waves and the Sea', 'Waves and the sea'],
              ['V', 'Climate Changes', 'Climate changes'], ['§', 'Sources', 'Sources']]
    return s, groups


def home(page):
    art = svg_at(page, '<svg class="art"')
    mp = svg_at(page, '<svg viewBox="0 0 1200 520"')
    cards = re.findall(r'<li class="hc[^"]*">(.*?)</li>', page, re.S)
    def card(h):
        n = re.search(r'<span class="hc-n">(\d+)</span>', h).group(1)
        im = re.search(r'<img [^>]*>', h)
        fig = f'<figure class="ph-ch-img">{im.group(0)}</figure>' if im else f'<div class="ph-ch-img" aria-hidden="true" data-tiles="{re.search(r"data-tiles=\"([^\"]+)\"", h).group(1)} circ:amber/ink"></div>'
        t = re.search(r'<h3>(.*?)</h3>', h).group(1); p = re.search(r'<h3>.*?</h3><p>(.*?)</p>', h).group(1)
        a = re.search(r'<a class="lnk" href="([^"]+)">(.*?)</a>', h)
        tail = f'<a class="lnk" href="{a.group(1)}">{a.group(2)}</a>' if a else '<p class="note">Not in this prototype</p>'
        return f'<div class="ph-ch">{fig}<span class="n">Chapter {n}</span><h3>{t}</h3><p>{p}</p>{tail}</div>'
    cs = [card(h) for h in cards]
    s = [cover(art, 'Block Island · Southeast Lighthouse', 'Hundreds of feet. About a', 'Century',
               'The ground under the lighthouse is moving. For more than 100 years, people have measured where this cliff ends, and every time they check, the edge is closer to the lighthouse than it was before.',
               '<button type="button" class="btn btn-sm" data-goto="1">Swipe to begin →</button>'),
         scr('Six chapters', """      <p class="ph-k">Six chapters</p>
      <h2 class="ph-say">One bluff. Six chapters.</h2>
      <p class="ph-body">This is the story of one cliff and the lighthouse on top of it. It starts with how the cliff was made, then looks at what wears it away, how far it has moved, and what that means for the lighthouse. You can read the chapters in order or jump to the one that interests you most.</p>
      <p class="ph-k" style="margin-top:6px">About 10 minutes</p>
      <div class="ph-tiles" aria-hidden="true" data-tiles="circ:amber/ink h:pink/ink/1 q:sky/light/2 | waves:ink/sky lh:ink q:amber/ink/3"></div>""", 's-amber'),
         scr('The survey record', f"""      <p class="ph-k">The survey record</p>
      <h2 class="ph-say md">Every line is further inland.</h2>
      <p class="ph-body sm">Each dashed line on the map marks a place where surveyors once found the edge of the bluff. The pink line is where the edge is today. By 1993, the edge had come so close that the lighthouse itself was lifted and rolled inland to stay ahead of it.</p>
      <figure class="ph-map">{mp}</figure>
      {key([('<span class="sw line" style="--sw:#212445"></span>', 'Past bluff edges, surveyed'), ('<span class="sw" style="background:#ff73a5;height:5px;margin-top:6px"></span>', 'The bluff edge today')])}
      <p class="ph-src">Edge positions illustrative · Final art: NPS bluff-edge map and aerial surveys</p>"""),
         scr('Chapters 1–2', '      <p class="ph-k">The story in six chapters</p>\n      ' + ''.join(cs[0:2]), 's-paper'),
         scr('Chapters 3–4', '      <p class="ph-k">The story in six chapters</p>\n      ' + ''.join(cs[2:4]), 's-paper'),
         scr('Chapters 5–6', '      <p class="ph-k">The story in six chapters</p>\n      ' + ''.join(cs[4:6]), 's-paper'),
         scr('Start here', """      <p class="ph-k">Start here · Chapter 01</p>
      <p class="ph-huge fill"><span class="fit" style="--len:13">How the bluff</span><span class="fit" data-echo="2" style="--len:6">Formed</span></p>
      <p class="ph-body">What is this cliff made of, and why is it so easy to wear away?</p>
      <div class="ph-btns"><a class="btn" href="chapter-1.html">Chapter 01 <span aria-hidden="true">→</span></a><button type="button" class="btn btn-line" data-goto="2">See the survey lines</button></div>
      <div class="ph-tiles" aria-hidden="true" data-tiles="q:sky/light/3 circ:amber/ink h:pink/ink/2 | lh:ink waves:sky/ink q:amber/ink/1"></div>""", 's-ink')]
    groups = [['0', 'Cover', 'Cover'], ['—', 'Six Chapters', 'Six chapters'], ['—', 'The Survey Record', 'The survey record'],
              ['—', 'The Chapters', 'Chapters 1–2'], ['→', 'Start Here', 'Start here']]
    return s, groups


def write(fname, label, pill, fn, *args):
    path = f'{R}/{fname}'
    html = open(path).read()
    html = re.sub(r'\n?<!-- PHONE-V2 -->.*?<!-- /PHONE-V2 -->\n?', '\n', html, flags=re.S)
    html = re.sub(r'<style id="phone-v2">.*?</style>', '', html, flags=re.S)
    html = html.replace("<script>document.documentElement.classList.add('no-phone');</script>", '')
    screens, groups = fn(*args, html)
    n = len(screens)
    head = HEAD.replace('<span class="ph-pill">Chapter 3 of 6</span>', f'<span class="ph-pill">{pill}</span>')
    head = head.replace('<span class="brand">', '<a class="brand" href="index.html" aria-label="The Moving Bluff, home">').replace('the moving bluff</span>', 'the moving bluff</a>', 1)
    phone = (f'<!-- PHONE-V2 -->\n<div class="phone" aria-label="{label}, phone version">\n{head}'
             '  <div class="ph-menu" id="ph-menu" hidden><p class="ph-menu-k">Sections</p><nav class="ph-menu-list" aria-label="Sections"></nav></div>\n'
             '  <div class="ph-progress" aria-hidden="true"><span></span></div>\n'
             f'  <div class="ph-track" tabindex="0" aria-roledescription="carousel" aria-label="{label} sections" data-chapter="{label}" data-groups=\'{json.dumps(groups, ensure_ascii=False)}\'>'
             + ''.join(screens) +
             '  </div>\n  <nav class="ph-bar" aria-label="Sections">\n    <button type="button" class="ph-arrow" aria-label="Previous section">←</button>\n'
             f'    <button type="button" class="ph-where" aria-expanded="false" aria-controls="ph-menu" aria-haspopup="true"><span class="ph-name" aria-live="polite">{label} · Cover</span><span class="ph-count">Section 1 of {n}</span></button>\n'
             '    <button type="button" class="ph-arrow" aria-label="Next section">→</button>\n  </nav>\n</div>\n<!-- /PHONE-V2 -->\n')
    # the phone block goes after the desktop wrapper, before the first script at the end of the page
    i = html.rindex('</footer>') + len('</footer>')
    j = html.index('<script', i)
    mid = html[i:j]
    if '</div>' not in mid:  # chapters 1-2 never closed .desk
        mid = '\n</div><!-- /desk -->\n'
    html = html[:i] + mid + phone + html[j:]
    html = html.replace('</head>', CSS + '\n</head>', 1)
    open(path, 'w').write(html)
    print('wrote', path, n, 'screens')


write('chapter-1.html', 'Chapter 1', 'Chapter 1 of 6', ch1, C1)
write('chapter-2.html', 'Chapter 2', 'Chapter 2 of 6', ch2, C2)
write('index.html', 'Home', '6 chapters', home)
