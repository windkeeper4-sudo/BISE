"""Var3 (Footnote): Chapter 1 and 2 desktop pages. NOTE: since Dec 6 the live Var3 chapter pages are the unslop versions with phone screens and real links; re-running this overwrites them with the plain desktop build (then rerun phone_v3.py and re-add unslop.css/js and the links).
Originally: on Var3/styles.css + app.js (marks, sea). Hero comes from Figma.
usage: python3 build_v3.py"""
import re
from content import C1, C2
import diagrams as D

R = '/home/claude/BISE'
src = open(f'{R}/Var3/index.html').read()
head = src[:src.index('<main>')]
close_sea = re.search(r'<div class="sea" aria-hidden="true">.*?\n  </div>\n', src, re.S).group(0)

P = dict(bg='#fffdf6', sand='#f4e1a6', sandDot='#c9a65a', till='#7d7466', tillDot='#5d564b', sea='#c4dde9', water='#2f86b0',
         ink='#100f0f', onbg='#100f0f', lab='#fffcf0', muted='#6f6e69', accent='#b1392f', accent2='#5f7055', bgOn='#fffcf0',
         seaLab='#46443f', font='Source Serif 4', mono='JetBrains Mono')

CSS = """<style>
html{scrollbar-gutter:auto!important}
header.top,.cmenu,.cm-scrim{display:none!important}
.vitrine svg{display:block}
.vitrine .label{margin-top:1rem}
.plate1--tall .plate1__sheet img{aspect-ratio:auto;object-fit:contain;max-height:none}
.plate1--tall{width:min(760px,100% - 3rem)}
.split3{display:grid;grid-template-columns:1.1fr .9fr;gap:3rem;align-items:start}
.split3 .stack{display:grid;gap:1.3rem;font-size:1.12rem;line-height:1.75}
.steps.four{grid-template-columns:repeat(4,1fr)}
.steps.five{grid-template-columns:repeat(5,1fr)}
.step h3.txt{font-size:1.9rem;line-height:1.1}
.chrono__prints.two .print--sm{width:min(620px,60%)}
.chrono__prints.two .print--sm img{aspect-ratio:16/9}
.ledger.wide td{white-space:normal;vertical-align:top}
.ledger.wide td:last-child{width:auto}
.ledger.wide td:first-child{width:12rem}
.ledger.nums td,.ledger.nums th{text-align:right}
.ledger.nums td:first-child,.ledger.nums th:first-child{text-align:left;white-space:normal;font-family:var(--serif);font-size:1.05rem}
.ledger.nums td:last-child{width:auto}
.notes2{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem}
.notes2 .note h3{font-family:var(--display);font-weight:400;font-size:2rem;line-height:1.1}
.print img.contain{object-fit:contain;background:#fff}
</style>"""


def shell(c):
    return head.replace('<title>A century of retreat', f'<title>{c["title"]}').replace('</head>', CSS + '</head>')


def mk(s, col='green'):
    return f'<mark data-split class="hl-{col}">{s}</mark>'


def room(n, title, body, id_=''):
    return f'<section class="room" id="{id_}"><div class="room-head"><p class="label gold">Section {n}</p><h2>{title}</h2><span class="ornament" aria-hidden="true"></span></div>{body}</section>'


def plate(im, n, title, credit, r='-1.2deg', scrawl='', contain=False):
    s, w, h, alt, cap = im
    return (f'<figure class="plate"><div class="print paper" style="--r:{r}"><img {"class=contain " if contain else ""}src="{s}" alt="{alt}" width="{w}" height="{h}">'
            f'{f"<span class=scrawl>{scrawl}</span>" if scrawl else ""}</div><figcaption class="museum-label"><p class="label gold">Plate {n}</p>'
            f'<p class="ml-title">{title}</p><p class="ml-credit">{credit}</p></figcaption></figure>')


def opener(im, title, credit, scrawl):
    s, w, h, alt, cap = im
    return (f'<section class="plate1 plate1--tall" aria-label="Plate I"><div class="sheet paper plate1__sheet"><img src="{s}" alt="{alt}" width="{w}" height="{h}"></div>'
            f'<span class="scrawl plate1__scrawl" aria-hidden="true">{scrawl}</span><div class="museum-label"><p class="label gold">Plate I</p><p class="ml-title">{title}</p><p class="ml-credit">{credit}</p></div></section>')


def bib(c):
    return ('<section class="room room--bib" id="sources"><div class="room-head"><p class="label gold">Sources</p><h2>Bibliography</h2><span class="ornament" aria-hidden="true"></span></div><ol class="bib">' +
            ''.join(f'<li>{s}</li>' for s in c['sources']) + '</ol></section>')


def close(c, roman, t1, t2, prev):
    return f"""<section class="close" id="next">{close_sea}  <div class="close__copy">
    <p class="label">Next chapter</p>
    <h2>{roman}. {t1} <mark data-split class="hl-yellow">{t2}</mark></h2>
    <p>{prev}</p>
    <div class="cta center"><a class="btn btn--line" href="#prev">{c['prev']}</a><a class="btn btn--glow" href="#chapter-{c['next_n']}">{c['nxt']} <span aria-hidden="true">→</span></a></div>
  </div></section>
</main>
<footer class="foot"><span>The Moving Bluff · A coastal erosion story<br>for the Block Island Southeast Lighthouse.</span>
<span class="r">Sources: BISE Long-term Resilience Plan v3 &amp; Cyclical Maintenance Plan (AECOM, 2026)<br>HAER RI,5-NESH,1-, Library of Congress</span></footer>
<script src="app.js" defer></script></body></html>"""


def ch1(c):
    im = c['img']
    figs = ''.join(f'<div class="fig"><b>{mk(a)}</b><span>{re.sub("<br>", " ", b)}</span></div>' for a, b in c['stats'])
    s1 = room('I', 'How the Island Formed', f"""
  <div class="sheet paper marked"><div class="sheet-head"><span class="label">Block Island · the last ice age</span></div>
    <p class="marked__p">Block Island, along with Nantucket and Martha’s Vineyard, formed at the outer edge of the Laurentide ice sheet, {mk('26,000–28,000 years')} before present.</p>
    <p class="marked__aside">The island is made of glacial deposits from the last ice age (~20,000 years ago). It is a small island located {mk('12 miles (19.3 km)', 'yellow')} off the coast of Rhode Island.</p>
    <div class="note"><span class="who">Note · two dates</span><q>You may see two dates for the island. 26,000 to 28,000 years ago is when the edge of the ice sheet reached this spot. About 20,000 years ago is the date the resilience plan gives for the last ice age, when the ice was melting back.</q><cite>Long-term Resilience Plan (AECOM, 2026), pp. 6, 14, citing Oakley 2023</cite></div>
  </div>
  <div class="figures">{figs}</div>""", 's1')
    insc = f'<section class="inscription" aria-label="Statement"><span class="ornament ornament--light" aria-hidden="true"></span><p class="inscription__text">The {mk("layers", "yellow")} themselves drive the erosion.</p><span class="ornament ornament--light" aria-hidden="true"></span><p class="label gold2">Water runs along them and breaks out of the face as springs</p></section>'
    m = c['made']
    s2 = room('II', 'What the Bluff Is Made Of', f"""
  <p class="intro">The bluffs are unconsolidated glacial sediments, “making them {mk('highly susceptible to erosion and slump events', 'orange')}.”</p>
  <figure class="sheet paper vitrine">{D.strata(P, cid='v3s')}<figcaption class="label">Figure 1 · inside the bluff, an illustrative cross-section</figcaption></figure>
  <span class="scrawl center-scrawl">↑ water runs along the layers, then out of the face</span>
  <div class="cols"><p>{m[0].replace('a lower layer of compacted basal till', mk('a lower layer of compacted basal till', 'cyan')).replace('an upper layer of coarser-grained, more permeable sediment', mk('an upper layer of coarser-grained, more permeable sediment', 'yellow'))} {m[3]}</p>
  <p>{m[1]} {m[2].replace('where it emerges as springs', mk('where it emerges as springs', 'cyan'))}</p></div>
  <p class="src center">{c['made_src']}</p>""", 's2')
    st = c['site']
    s3 = room('III', 'The Site and Its Height', f"""
  <div class="split3"><div class="stack"><p>{st[0]}</p><p>{st[1].replace('about 157 feet (47.9 m)', mk('about 157 feet (47.9 m)')).replace('about 214 feet (65 m)', mk('about 214 feet (65 m)', 'yellow'))}</p><p>{st[2]}</p></div>
  <figure class="sheet paper vitrine" style="--r:.4deg">{D.height(P)}<figcaption class="label">Figure 2 · height above the sea, drawn to scale</figcaption></figure></div>
  <div class="plates">{plate(im['plan'], 'II', 'Site plan of Southeast Light, with the 1988 and 2015 bluff lines', 'Topographic plan, U.S. Coast Guard, 1983, amended 2015 · HAER, Library of Congress', '-1deg', 'the old spot, by the edge', True)}
  {plate(im['lantern'], 'III', 'From inside the lantern, looking over the bluffs and the Atlantic, 2015', 'HAER photograph · Library of Congress', '.9deg', 'the view from the top')}</div>""", 's3')
    steps = ''.join(f'<li class="step paper" style="--r:{r}"><h3 class="txt">{b}</h3><p>{t}</p></li>' for (a, b, t), r in zip(c['facts'], ('-.6deg', '.5deg', '-.35deg', '.6deg')))
    chrono = f"""<section class="chrono"><div class="chrono__in"><p class="label">On the ground</p><h2>The Lie of the Land</h2>
  <p class="chrono__p">What surrounds the lighthouse, and why it was built here.</p>
  <div class="chrono__prints two"><div class="print paper print--sm" style="--r:-1deg"><img class="contain" src="{im['survey'][0]}" alt="{im['survey'][3]}" width="978" height="735"><span class="scrawl">1872 · the first survey of the site</span></div>
</div>
  <ol class="steps four">{steps}</ol><p class="src">{c['site_src']}</p></div></section>"""
    return shell(c) + '<main>' + opener(im['bluffs'], 'Mohegan Bluffs and the new light-house, from a tourist guide, 1882', 'Livermore 1881 · HAER RI,5-NESH,1- · Library of Congress', 'the bluffs, 1882 ↓') + s1 + insc + s2 + s3 + chrono + bib(c) + close(c, 'II', 'What Wears', 'It Down', 'Previous: Home.')


def ch2(c):
    im = c['img']
    rows = ''.join(f'<tr><td><b>{i}.</b> {a}</td><td>{h}. {t}</td><td>{f}</td><td>{o}</td></tr>' for i, (a, h, t, f, o) in enumerate(c['forces'], 1))
    s1 = room('I', 'The Four Erosion Forces', f"""
  <p class="intro">{c['four_intro'].replace('four forces', mk('four forces', 'yellow'))}</p>
  <figure class="sheet paper vitrine">{D.forces(P)}<figcaption class="label">Figure 1 · where each force works, an illustrative cross-section</figcaption></figure>
  <div class="listing paper"><div class="listing-head"><span class="label">LeMessurier Associates, 1985 → LTR p. 31</span><span class="label">Top of the bluff to the sea</span></div>
  <table class="ledger wide"><thead><tr><th>Force</th><th>What happens</th><th>How fast</th><th>On site</th></tr></thead><tbody>{rows}</tbody></table></div>
  <div class="note"><span class="who">Note · one at a time</span><q>{c['four_note']}</q><cite>Long-term Resilience Plan (AECOM, 2026), p. 31</cite></div>
  <p class="src center">{c['four_src']}</p>""", 's1')
    insc = f'<section class="inscription" aria-label="Statement"><span class="ornament ornament--light" aria-hidden="true"></span><p class="inscription__text">Slow and steady, then {mk("all at once", "yellow")}.</p><span class="ornament ornament--light" aria-hidden="true"></span><p class="label gold2">Waves wear the base every day · storm surge strikes in bursts</p></section>'
    sm = c['slow_more']
    s2 = room('II', 'Slow Versus Sudden', f"""
  <div class="notes2">{''.join(f'<div class="note"><span class="who">{a}</span><h3>{b}</h3><p>{t}</p></div>' for a, b, t in c['slow'])}</div>
  <div class="cols"><p>{sm[0].replace('wave height matters significantly more than sea level rise', mk('wave height matters significantly more than sea level rise', 'cyan'))} {sm[1]}</p>
  <p>{sm[2].replace('approximately 157 feet above sea level', mk('approximately 157 feet above sea level'))}</p></div>
  <div class="plates">{plate(im['sheet'], 'II', 'The site and the cliff edge in 1988, showing a piece of the bluff about 10 to 12 feet deep and 50 to 100 feet long that had broken off since 1982', 'HAER sheet 2 of 12, 1988 · Library of Congress', '-.8deg', 'the island, the site, the edge', True)}</div>
  <p class="src center">{c['slow_src']}</p>""", 's2')
    figs = ''.join(f'<div class="fig"><b>{mk(a, "cyan")}</b><span>{b}</span></div>' for a, b in c['rain_figs'])
    rates = f"""<section class="rates"><div class="rates__in"><p class="label">The trends</p><h2>Rain &amp; Groundwater</h2>
  <p class="rates__p">{c['rain'][0]}</p><div class="figures" style="margin-top:1.5rem">{figs}</div></div></section>"""
    r = c['rain']
    s3 = room('III', 'Wetter, in Bigger Bursts', f"""
  <div class="cols"><p>{r[1]} {r[2].replace('block slump events', mk('block slump events', 'orange'))}</p><p>{r[3]}</p></div>
  <div class="plates">{plate(im['land'], 'III', 'The land above the bluff, where runoff starts, looking southeast, 2015', 'HAER photograph · Library of Congress', '-1.2deg', 'where the water starts')}</div>
  <p class="src center">{c['rain_src']}</p>""", 's3')
    sea_steps = [('10+ in', 'of sea-level rise along coastal Rhode Island since 1930, faster than the global average.'),
                 ('+10–12 in', 'projected by 2050.'), ('+1–4 ft', 'expected by 2100 if emissions stay high, with more slumps along the bluffs.'),
                 ('6–8 ft', 'of storm surge possible as hurricanes get stronger. Nor’easters regularly bring winds of 20–30 mph, with gusts over 50.'),
                 ('Ice', 'Less snow but more freezing rain and ice storms, as winters hover around freezing. Water that freezes in cracks pushes the soil apart, and when it thaws the loosened soil can fall away.')]
    steps = ''.join(f'<li class="step paper" style="--r:{rr}"><h3 class="txt">{a}</h3><p>{t}</p></li>' for (a, t), rr in zip(sea_steps, ('-.6deg', '.5deg', '-.35deg', '.6deg', '-.4deg')))
    chrono = f"""<section class="chrono"><div class="chrono__in"><p class="label">The trends</p><h2>Waves &amp; the Sea</h2>
  <p class="chrono__p">{c['sea'][0].split('. ')[1]}</p><ol class="steps five">{steps}</ol><p class="src">{c['sea_src']}</p></div></section>"""
    trows = ''.join(f'<tr><td>{a}</td>' + ''.join(f'<td>{mk(v, "orange") if i == 3 else v}</td>' for i, v in enumerate(vals)) + '</tr>' for a, vals in c['table'])
    s4 = room('IV', 'Projected Climate Changes', f"""
  <p class="intro">{c['table_lead']}</p>
  <div class="listing paper"><div class="listing-head"><span class="label">Washington County, includes Block Island</span><span class="label">Global warming levels</span></div>
  <table class="ledger nums"><thead><tr><th>Indicator</th>{''.join(f'<th>{x}</th>' for x in c['table_cols'])}</tr></thead><tbody>{trows}</tbody></table></div>
  <p class="src center">{c['table_src']}</p>""", 's4')
    return shell(c) + '<main>' + opener(im['lawn'], 'The lighthouse, the Mohegan Bluffs and the Atlantic, looking east, 2015', 'HAER photograph · Library of Congress', 'the lawn runs to the edge ↓') + s1 + insc + s2 + rates + s3 + chrono + s4 + bib(c) + close(c, 'III', 'A Century of', 'Retreat', 'Previous: I. How the Bluff Formed.')


for c, fn in ((C1, ch1), (C2, ch2)):
    open(f'{R}/Var3/chapter-{c["n"]}.html', 'w').write(fn(c))
    print('wrote', c['n'])
