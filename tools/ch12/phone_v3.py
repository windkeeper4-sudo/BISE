"""Var3 unslop: add the phone layout (one screen per swipe, the Fdm pattern from Chapter 3) to u-chapter-1.html and
u-chapter-2.html. The wording is the same as the desktop pages; long sections are split across screens so each one
fits a 390 x 720 screen without scrolling.

usage: python3 phone_v3.py"""
import re
import json
from content import C1, C2
import diagrams as D
P = dict(bg='#fffdf6', sand='#f4e1a6', sandDot='#c9a65a', till='#7d7466', tillDot='#5d564b', sea='#c4dde9', water='#2f86b0',
         ink='#100f0f', onbg='#100f0f', lab='#fffcf0', muted='#6f6e69', accent='#b1392f', accent2='#5f7055', bgOn='#fffcf0',
         seaLab='#46443f', font='Source Serif 4', mono='JetBrains Mono')  # same palette as build_v3.py

R = '/home/claude/bise/Var3'
IDX = open(f'{R}/index.html').read()
HEAD = re.search(r'  <header class="ph-head">.*?</header>\n', IDX, re.S).group(0)
BLUFF = re.search(r'      <div class="ph-bluff" aria-hidden="true">.*?\n      </div>\n', IDX, re.S).group(0)
SEA = re.search(r'      <div class="sea sea--ph" aria-hidden="true">.*?\n      </div>\n', IDX, re.S).group(0)

CSS = """<style id="phone-ch">
@media (max-width: 760px) {
  .ph-key { display: grid; gap: 8px; margin-top: 12px; font-size: 13px; line-height: 1.45; }
  .ph-key li { display: grid; grid-template-columns: 22px 1fr; gap: 10px; align-items: start; }
  .ph-key .sw { width: 22px; height: 14px; margin-top: 2px; border-radius: 2px; }
  .ph-key .sw.line { height: 0; margin-top: 9px; border-top: 3px dashed var(--sw); border-radius: 0; }
  .ph-key .n { width: 22px; height: 22px; border-radius: 50%; background: #b1392f; color: var(--paper); display: grid; place-items: center; font: 700 12px/1 var(--mono); }
  .ph-key b { font-weight: 600; }
  .vitrine--ph svg { display: block; width: 100%; height: auto; }
  .vitrine--ph figcaption { margin-top: 10px; }
  .print--tall img { aspect-ratio: auto; max-height: 430px; width: 100%; object-fit: contain; background: #fff; }
  .print--plan .scrawl, .print--photo .scrawl { white-space: normal; font-size: 1.45rem; line-height: 1.1; }
  .s-plates .print img { aspect-ratio: 16 / 10; }
  .s-plates { gap: 10px; }
  .ph-cards.tight { gap: 9px; } .ph-cards.tight li { padding: 10px 14px 11px; gap: 2px; } .ph-cards.tight h3 { font-size: 21px; } .ph-cards.tight p { font-size: 13.5px; line-height: 1.45; }
  .print--plan img { aspect-ratio: 4 / 3; object-fit: contain; background: #fff; }
  .print--photo img { aspect-ratio: 4 / 3; object-fit: cover; }
  .ph-cards { display: grid; gap: 12px; }
  .ph-cards li { padding: 12px 16px 14px; rotate: var(--r, 0deg); display: grid; gap: 4px; }
  .ph-cards h3 { font-family: var(--display); font-weight: 400; font-size: 24px; line-height: 1.1; color: var(--sage); }
  .ph-cards p { font-size: 14px; line-height: 1.5; color: var(--soft); }
  .ph-cards .fh { display: flex; align-items: center; gap: 10px; }
  .ph-cards .fh .n { width: 26px; height: 26px; flex: none; border-radius: 50%; background: #b1392f; color: var(--paper); display: grid; place-items: center; font: 700 13px/1 var(--mono); }
  .ph-cards dl { display: grid; grid-template-columns: auto 1fr; gap: 2px 10px; margin-top: 4px; font-size: 12.5px; line-height: 1.4; }
  .ph-cards dt { font: 500 10px/1.6 var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); }
  .ph-notes { display: grid; gap: 14px; }
  .ph-notes .note { padding: 14px 16px; }
  .ph-notes h3 { font-family: var(--display); font-weight: 400; font-size: 26px; line-height: 1.1; margin: 2px 0 6px; }
  .ph-notes p { font-size: 14.5px; line-height: 1.55; }
  .ph-table { padding: 12px 14px; rotate: -.3deg; font-size: 13px; }
  .ph-table .hd, .ph-table .vals { display: grid; grid-template-columns: repeat(4, 1fr); text-align: right; font-family: var(--mono); }
  .ph-table .hd { font-size: 10px; letter-spacing: .1em; color: var(--ink-2); padding-bottom: 6px; border-bottom: 1px solid var(--rule); }
  .ph-table .row { padding: 6px 0 5px; border-bottom: 1px solid var(--rule); }
  .ph-table .row:last-child { border-bottom: 0; }
  .ph-table .ind { font-size: 13.5px; line-height: 1.35; }
  .ph-table .vals { font-size: 14px; margin-top: 3px; }
  .ph-table .vals span:last-child mark { padding: 0 .2em; }
  .ph-table .lv { display: flex; justify-content: space-between; margin-bottom: 8px; }
  .scrawl.ph-scrawl { font-size: 1.6rem; line-height: 1.1; align-self: center; text-align: center; }
}
</style>"""


from hero_v3 import RAIN_PH


def mk(s, col='green'):
    # one-word marks are drawn whole; app.js only draws the per-word pieces of a split mark
    split = ' data-split' if len(s.split()) > 1 else ''
    return f'<mark{split} class="hl-{col}">{s}</mark>'


def strip_text(svg):
    return re.sub(r'<text [^>]*>.*?</text>', '', svg)


def crop(svg, vb):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{vb}"', svg, count=1)


def strata_ph():
    s = strip_text(D.strata(P, cid='phs'))
    s = re.sub(r'<rect x="14" y="110" width="330" height="90"[^>]*/>', '', s)
    s = re.sub(r'<path d="M790,[^"]*"[^>]*/>', '', s)
    return crop(s, '360 60 740 360')


def forces_ph():
    s = strip_text(D.forces(P))
    pts = re.findall(r'<circle cx="(\d+)" cy="(\d+)" r="17" fill="([^"]+)"/>', s)
    s = re.sub(r'<circle cx="\d+" cy="\d+" r="17"[^>]*/>', '', s)
    badges = ''.join(f'<circle cx="{x}" cy="{y}" r="34" fill="{c}"/><text x="{x}" y="{int(y) + 12}" font-family="{P["mono"]}" font-size="34" font-weight="700" fill="{P["bgOn"]}" text-anchor="middle">{i}</text>'
                     for i, (x, y, c) in enumerate(pts, 1))
    s = s.replace('</svg>', badges + '</svg>')
    return crop(s, '280 10 820 430')


def height_ph():
    s = D.height(P)
    s = re.sub(r'<text [^>]*>(the light|ground at the base|FEET ABOVE MEAN SEA LEVEL|SEA LEVEL)</text>', '', s)
    s = re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{round(int(m.group(1)) * 1.45)}"', s)
    return crop(s, '30 20 570 420')


def head_block(n, title, body, cls=''):
    return f'<div class="room-head room-head--ph"><p class="label gold">{n}</p><h2>{title}</h2><span class="ornament" aria-hidden="true"></span></div>'


def scr(name, body, cls=''):
    return f'\n    <section class="screen{(" " + cls) if cls else ""}" data-name="{name}">\n{body}\n    </section>\n'


def cover(n, t1, t2, q, col='green'):
    bluff = BLUFF.rstrip()
    if n == 2:  # midday squall: rain over the strata (see hero_v3.py)
        bluff = bluff.replace('<div class="ph-bluff" aria-hidden="true">', '<div class="ph-bluff" aria-hidden="true">' + RAIN_PH, 1)
    return scr('cover', f"""      <p class="label">Chapter {n} of 6</p>
      <h1 class="ph-title">{t1} {mk(t2, col)}</h1>
      <p class="ph-body">{q}</p>
      <button type="button" class="btn btn--fill ph-begin" data-goto="1">Swipe to begin →</button>
{bluff}""", f's-cover cover--ch{n}')


def plate(src, w, h, alt, scrawl, cap, cls, r='-.8deg'):
    return (f'      <div class="print paper {cls}" style="--r:{r}"><img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"><span class="scrawl">{scrawl}</span></div>\n'
            f'      <p class="label gold sm">{cap}</p>')


def statement(text, sub):
    return scr('statement', f"""      <span class="ornament ornament--light" aria-hidden="true"></span>
      <p class="inscription__text ph-ins">{text}</p>
      <span class="ornament ornament--light" aria-hidden="true"></span>
      <p class="label gold2 center">{sub}</p>""", 's-dark')


def bib(c):
    return scr('bibliography', head_block('Sources', 'Bibliography', '') + '\n      <ol class="bib bib--ph">' + ''.join(f'<li>{s}</li>' for s in c['sources']) + '</ol>')


def nxt(roman, t1, t2, prev, back, fwd, fwd_n, back_href='#prev', fwd_href=None):
    return scr('next chapter', SEA.rstrip() + f"""
      <div class="close__copy close__copy--ph">
        <p class="label">Next chapter</p>
        <h2>{roman}. {t1} {mk(t2, 'yellow')}</h2>
        <p>{prev}</p>
        <div class="cta center"><a class="btn btn--line" href="{back_href}">{back}</a><a class="btn btn--glow" href="{fwd_href or f'#chapter-{fwd_n}'}">{fwd} <span aria-hidden="true">→</span></a></div>
      </div>""", 's-sea')


def key(items):
    return '<ul class="ph-key">' + ''.join(f'<li>{a}<span>{b}</span></li>' for a, b in items) + '</ul>'


def ch1(c):
    im = c['img']
    figs = ''.join(f'<div class="fig"><b>{mk(a)}</b><span>{b.replace("<br>", " ")}</span></div>' for a, b in c['stats'])
    m, st = c['made'], c['site']
    steps = ''.join(f'<li class="paper" style="--r:{r}"><span class="label sm">{a}</span><h3>{b}</h3><p>{t}</p></li>' for (a, b, t), r in zip(c['facts'], ('-.6deg', '.5deg', '-.35deg', '.6deg')))
    s = [cover(1, 'How the Bluff', 'Formed', c['q'], 'yellow'),
         scr('from the archive', '      <p class="label">From the archive</p>\n' + plate(im['bluffs'][0], 511, 736, im['bluffs'][3], 'the bluffs, 1882', 'Plate I · Mohegan Bluffs and the new light-house, 1882 · Livermore 1881 · HAER, LOC', 'print--tall')),
         scr('how the island formed', head_block('Section I', 'How the Island Formed', '') + f"""
      <div class="sheet paper ph-sheet" style="--r:-.4deg">
        <p class="label sm">Block Island · the last ice age</p>
        <p class="ph-body">Block Island, along with Nantucket and Martha’s Vineyard, formed at the outer edge of the Laurentide ice sheet, {mk('26,000–28,000 years')} before present.</p>
        <div class="note"><span class="who">Note · two dates</span><q>You may see two dates for the island. 26,000 to 28,000 years ago is when the edge of the ice sheet reached this spot. About 20,000 years ago is the date the resilience plan gives for the last ice age, when the ice was melting back.</q><cite>Long-term Resilience Plan (AECOM, 2026), pp. 6, 14, citing Oakley 2023</cite></div>
      </div>"""),
         scr('the numbers', f"""      <p class="label">The island in numbers</p>
      <div class="figures figures--ph">{figs}</div>
      <p class="ph-body sm soft">The island is made of glacial deposits from the last ice age (~20,000 years ago). It is a small island located {mk('12 miles (19.3 km)', 'yellow')} off the coast of Rhode Island.</p>""", 's-paper2'),
         statement(f'The {mk("layers", "yellow")} themselves drive the erosion.', c['statement_sub']),
         scr('what it is made of', head_block('Section II', 'What the Bluff Is Made Of', '') + f"""
      <p class="ph-body sm">The bluffs are unconsolidated glacial sediments, “making them {mk('highly susceptible to erosion and slump events', 'orange')}.”</p>
      <figure class="sheet paper vitrine vitrine--ph" style="--r:-.3deg">{strata_ph()}
        {key([(f'<span class="sw" style="background:{P["sand"]}"></span>', '<b>Upper layer</b> · loose sand and gravel, water passes through'),
              (f'<span class="sw" style="background:{P["till"]}"></span>', '<b>Lower layer</b> · packed glacial till'),
              (f'<span class="sw line" style="--sw:{P["water"]}"></span>', '<b>Water</b> runs sideways along the layers and out of the face as springs')])}
        <figcaption class="label sm">Figure 1 · inside the bluff, an illustrative cross-section</figcaption></figure>"""),
         scr('inside the bluff', f"""      <p class="label">Inside the bluff</p>
      <p class="ph-body sm">{m[0].replace('a lower layer of compacted basal till', mk('a lower layer of compacted basal till', 'cyan'))} {m[3]}</p>
      <p class="ph-body sm">{m[1]} {m[2].replace('where it emerges as springs', mk('where it emerges as springs', 'cyan'))}</p>
      <p class="src">{c['made_src']}</p>""", 's-paper2'),
         scr('site and height', head_block('Section III', 'The Site and Its Height', '') + f"""
      <p class="ph-body sm">{st[0]}</p>
      <p class="ph-body sm">{st[1].replace('about 157 feet (47.9 m)', mk('about 157 feet (47.9 m)')).replace('about 214 feet (65 m)', mk('about 214 feet (65 m)', 'yellow'))}</p>
      <p class="ph-body sm">{st[2]}</p>"""),
         scr('drawn to scale', f"""      <p class="label">Height above the sea</p>
      <figure class="sheet paper vitrine vitrine--ph" style="--r:.4deg">{height_ph()}
        {key([('<span class="sw" style="background:#b1392f"></span>', '<b>214 ft</b> · the light'),
              ('<span class="sw" style="background:#100f0f"></span>', '<b>157 ft</b> · the ground at the base of the lighthouse')])}
        <figcaption class="label sm">Figure 2 · feet above mean sea level, drawn to scale</figcaption></figure>"""),
         scr('the plates', plate(im['plan'][0], 589, 759, im['plan'][3], 'the old spot, by the edge', 'Plate II · site plan, 1988 and 2015 bluff lines · USCG 1983, amended 2015 · HAER, LOC', 'print--plan', '-1deg') + '\n' +
             plate(im['lantern'][0], 969, 766, im['lantern'][3], 'the view from the top', 'Plate III · from inside the lantern, 2015 · HAER, LOC', 'print--photo', '.9deg'), 's-plates'),
         scr('lie of the land', f"""      <p class="label">On the ground</p>
      <h2 class="ph-h">The Lie of the Land</h2>
      <p class="ph-body sm soft">What surrounds the lighthouse, and why it was built here.</p>
{plate(im['survey'][0], 978, 735, im['survey'][3], '1872 · the first survey of the site', 'Preliminary survey of the site, 1872 · HAER, LOC', 'print--plan', '-1deg')}""", 's-paper2'),
         scr('around the light', f'      <ol class="ph-cards tight">{steps}</ol>\n      <p class="src">{c["site_src"]}</p>', 's-paper2'),
         bib(c),
         nxt('II', 'What Wears', 'It Down', 'Previous: Home.', '← Home', 'Chapter 02', 2, fwd_href='chapter-2.html')]
    groups = [['0', 'Cover', 'cover'], ['I', 'The Island', 'how the island formed'], ['II', 'What It’s Made Of', 'what it is made of'],
              ['III', 'Site and Height', 'site and height'], ['—', 'The Lie of the Land', 'lie of the land'], ['§', 'Sources', 'bibliography']]
    return s, groups


def ch2(c):
    im = c['img']
    cards = []
    for i, (a, h, t, f, o) in enumerate(c['forces'], 1):
        cards.append(f'<li class="paper" style="--r:{("-.5deg", ".4deg", "-.3deg", ".5deg")[i - 1]}"><div class="fh"><span class="n">{i}</span><h3>{h}</h3></div><p>{t}</p>'
                     f'<dl><dt>How fast</dt><dd>{f}</dd><dt>On site</dt><dd>{o}</dd></dl></li>')
    sm, r, sea = c['slow_more'], c['rain'], c['sea']
    figs = ''.join(f'<div class="fig"><b>{mk(a, "cyan")}</b><span>{b}</span></div>' for a, b in c['rain_figs'])
    sea_steps = [('10+ in', 'of sea-level rise along coastal Rhode Island since 1930, faster than the global average.'),
                 ('+10–12 in', 'projected by 2050.'), ('+1–4 ft', 'expected by 2100 if emissions stay high, with more slumps along the bluffs.'),
                 ('6–8 ft', 'of storm surge possible as hurricanes get stronger. Nor’easters regularly bring winds of 20–30 mph, with gusts over 50.'),
                 ('Ice', 'Less snow but more freezing rain and ice storms, as winters hover around freezing. Water that freezes in cracks pushes the soil apart, and when it thaws the loosened soil can fall away.')]
    rr = ('-.5deg', '.4deg', '-.3deg', '.5deg', '-.4deg')
    sc = lambda a, b: ''.join(f'<li class="paper" style="--r:{rr[k]}"><h3>{x}</h3><p>{t}</p></li>' for k, (x, t) in enumerate(sea_steps[a:b], a))
    rows = ''.join(f'<div class="row"><p class="ind">{a}</p><div class="vals">' + ''.join(f'<span>{mk(v, "orange") if k == 3 else v}</span>' for k, v in enumerate(vals)) + '</div></div>' for a, vals in c['table'])
    s = [cover(2, 'What Wears It', 'Down', c['q'], 'orange'),
         scr('from the archive', '      <p class="label">From the archive</p>\n' + plate(im['lawn'][0], 964, 766, im['lawn'][3], 'the lawn runs to the edge', 'Plate I · the lighthouse, the Mohegan Bluffs and the Atlantic, looking east, 2015 · HAER, LOC', 'print--photo')),
         scr('four forces', head_block('Section I', 'The Four Erosion Forces', '') + f"""
      <p class="ph-body sm">{c['four_intro'].replace('four forces', mk('four forces', 'yellow'))}</p>
      <figure class="sheet paper vitrine vitrine--ph" style="--r:-.3deg">{forces_ph()}
        <figcaption class="label sm">Figure 1 · where each force works, an illustrative cross-section</figcaption></figure>"""),
         scr('rain and runoff', f'      <p class="label">Force by force · 1 and 2</p>\n      <ol class="ph-cards">{"".join(cards[:2])}</ol>', 's-paper2'),
         scr('seepage and waves', f'      <p class="label">Force by force · 3 and 4</p>\n      <ol class="ph-cards">{"".join(cards[2:])}</ol>', 's-paper2'),
         scr('one at a time', f"""      <div class="sheet paper ph-sheet" style="--r:.4deg"><div class="note"><span class="who">Note · one at a time</span><q>{c['four_note']}</q><cite>Long-term Resilience Plan (AECOM, 2026), p. 31</cite></div></div>
      <p class="src">{c['four_src']}</p>""", 's-paper2'),
         statement(f'Slow and steady, then {mk("all at once", "yellow")}.', c['statement_sub']),
         scr('slow versus sudden', head_block('Section II', 'Slow Versus Sudden', '') + '\n      <div class="ph-notes">' +
             ''.join(f'<div class="note paper" style="--r:{q}"><span class="who">{a}</span><h3>{b}</h3><p>{t}</p></div>' for (a, b, t), q in zip(c['slow'], ('-.4deg', '.4deg'))) + '</div>'),
         scr('wave height', f"""      <p class="label">Waves, not sea level</p>
      <p class="ph-body sm">{sm[0].replace('wave height matters significantly more than sea level rise', mk('wave height matters significantly more than sea level rise', 'cyan'))} {sm[1]}</p>
      <p class="ph-body sm">{sm[2].replace('approximately 157 feet above sea level', mk('approximately 157 feet above sea level'))}</p>"""),
         scr('the cliff edge', plate(im['sheet'][0], 682, 1024, im['sheet'][3], 'the island, the site, the edge', 'Plate II · site and cliff edge, showing erosion · HAER sheet 2 of 12, 1988 · LOC', 'print--tall') + f'\n      <p class="src">{c["slow_src"]}</p>'),
         scr('rain and groundwater', f"""      <p class="label">The trends</p>
      <h2 class="ph-h">Rain &amp; Groundwater</h2>
      <p class="ph-body sm soft">{r[0]}</p>
      <div class="figures figures--ph">{figs}</div>""", 's-paper2'),
         scr('bigger bursts', head_block('Section III', 'Wetter, in Bigger Bursts', '') + f"""
      <p class="ph-body sm">{r[1]}</p>
      <p class="ph-body sm">{r[2].replace('block slump events', mk('block slump events', 'orange'))}</p>"""),
         scr('drainage', f"""      <p class="label">Where the water starts</p>
      <p class="ph-body sm">{r[3]}</p>
{plate(im['land'][0], 966, 774, im['land'][3], 'where the water starts', 'Plate III · the land above the bluff, looking southeast, 2015 · HAER, LOC', 'print--photo')}
      <p class="src">{c['rain_src']}</p>"""),
         scr('waves and the sea', f"""      <p class="label">The trends</p>
      <h2 class="ph-h">Waves &amp; the Sea</h2>
      <p class="ph-body sm soft">{sea[0].split('. ')[1]}</p>
      <ol class="ph-cards">{sc(0, 2)}</ol>""", 's-paper2'),
         scr('by 2100', f'      <p class="label">Higher seas, stronger storms</p>\n      <ol class="ph-cards">{sc(2, 5)}</ol>\n      <p class="src">{c["sea_src"]}</p>', 's-paper2'),
         scr('projected changes', head_block('Section IV', 'Projected Climate Changes', '') + f"""
      <p class="ph-body sm">{c['table_lead']}</p>
      <div class="sheet paper ph-table"><div class="lv"><span class="label sm">Washington County</span><span class="label sm">Global warming</span></div>
        <div class="hd">{''.join(f'<span>{x}</span>' for x in c['table_cols'])}</div>{rows}</div>
      <p class="src">{c['table_src']}</p>"""),
         bib(c),
         nxt('III', 'A Century of', 'Retreat', 'Previous: I. How the Bluff Formed.', '← Chapter 01', 'Chapter 03', 3, back_href='chapter-1.html', fwd_href='index.html')]
    groups = [['0', 'Cover', 'cover'], ['I', 'Four Forces', 'four forces'], ['II', 'Slow Versus Sudden', 'slow versus sudden'],
              ['—', 'Rain & Groundwater', 'rain and groundwater'], ['III', 'Bigger Bursts', 'bigger bursts'], ['—', 'Waves & the Sea', 'waves and the sea'],
              ['IV', 'Climate Changes', 'projected changes'], ['§', 'Sources', 'bibliography']]
    return s, groups


for c, fn in ((C1, ch1), (C2, ch2)):
    path = f'{R}/chapter-{c["n"]}.html'
    html = open(path).read()
    html = re.sub(r'\n?<!-- PHONE-CH -->.*?<!-- /PHONE-CH -->\n?', '\n', html, flags=re.S)
    html = re.sub(r'<style id="phone-ch">.*?</style>', '', html, flags=re.S)
    screens, groups = fn(c)
    n = len(screens)
    head = HEAD.replace('aria-label="Chapter 3 sections"', '')
    phone = (f'<!-- PHONE-CH -->\n</div><!-- /desk -->\n<div class="phone" aria-label="Chapter {c["n"]}, phone version">\n{head}'
             '  <div class="ph-progress" aria-hidden="true"><span></span></div>\n'
             '  <div class="ph-menu paper" id="ph-menu" hidden><p class="label">Sections</p><nav class="ph-menu-list" aria-label="Sections"></nav></div>\n'
             f'  <div class="ph-track" tabindex="0" aria-roledescription="carousel" aria-label="Chapter {c["n"]} sections" data-chapter="Chapter {c["n"]}" data-groups=\'{json.dumps(groups, ensure_ascii=False)}\'>'
             + ''.join(screens) +
             '  </div>\n  <nav class="ph-bar" aria-label="Sections">\n    <button type="button" class="ph-arrow" aria-label="Previous section">←</button>\n'
             f'    <button type="button" class="ph-where" aria-expanded="false" aria-controls="ph-menu" aria-haspopup="true"><span class="ph-name" aria-live="polite">Chapter {c["n"]} · cover</span><span class="ph-count">section 1 of {n}</span></button>\n'
             '    <button type="button" class="ph-arrow next" aria-label="Next section">→</button>\n  </nav>\n</div>\n<!-- /PHONE-CH -->\n')
    html = html.replace('<script src="unslop.js"></script>', phone + '<script src="unslop.js"></script>', 1)
    html = html.replace('</head>', CSS + '</head>', 1)
    open(path, 'w').write(html)
    print('wrote', path, n, 'screens')
