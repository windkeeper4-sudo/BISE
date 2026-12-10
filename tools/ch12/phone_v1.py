"""Var1 (paper carries the sunset): phone layout for Home, Chapter 1 and Chapter 2 — one screen per swipe, with
Chapter 3's phone header, bottom bar and sections list, in the paper-and-sunset look of these pages.
The page's own watercolour hero is moved into the cover screen on phones (no second copy of the art).
Re-runnable: replaces its own block.

usage: python3 phone_v1.py   (from tools/ch12)"""
import re
import json
from content import C1, C2
from phdia import strata_ph, forces_ph, height_ph

R = '/home/claude/bise/Var1'
PAPER, SAND = '#f8eee4', '#f2e0d1'
def pal(bg):  # build_v1_sunset.py's palette
    return dict(bg=bg, sand='#e8a28c', sandDot='#c97b8c', till='#8e5a7c', tillDot='#4a2a4e', sea='#2e1f38', water='#3a78a8',
                ink='#2a1a2c', onbg='#2a1a2c', lab='#ffffff', muted='#8a7480', accent='#d9507a', accent2='#7c9a62', bgOn='#ffffff',
                seaLab='#c9a3b5', font='Space Grotesk', mono='JetBrains Mono')
CH3 = open(f'{R}/chapter-3.html').read()
HEAD = re.search(r'  <header class="ph-head">.*?</header>\n', CH3, re.S).group(0)

CSS = """<style id="phone-v1">
/* phones: one screen per swipe (tools/ch12/phone_v1.py) — overrides the scrolling phone layout above */
@media (max-width: 760px) {
  html, body { height: 100% !important; overflow: hidden !important; }
  .nav, .content, .hv, .cm-scrim:not(.is-open) { display: none !important; }
  .phone { background: #f8eee4; color: #2a1a2c; }
  .phone .ph-head { background: rgba(248, 238, 228, .92); border-bottom: 1px solid rgba(42, 26, 44, .12); }
  .phone .ph-head .brand { color: #2a1a2c; text-decoration: none; }
  .phone .ph-head .pill--outline-light { border-color: rgba(42, 26, 44, .25); color: #2a1a2c; }
  .phone .ph-head .cm-btn { color: #2a1a2c; }
  .phone .ph-progress { background: rgba(42, 26, 44, .1); }
  .phone .ph-progress span { background: linear-gradient(90deg, #f2c14e, #d9507a); }
  .phone .ph-bar { background: rgba(248, 238, 228, .94); border-top: 1px solid rgba(42, 26, 44, .12); }
  .phone .ph-arrow { background: #2a1a2c; color: #f8eee4; border-color: #2a1a2c; }
  .phone .ph-arrow:disabled { background: transparent; color: #2a1a2c; }
  .phone .ph-name { color: #2a1a2c; } .phone .ph-count { color: #8a7480; }
  .phone .ph-where:active, .phone .ph-where[aria-expanded="true"] { background: rgba(42, 26, 44, .06); }
  .phone .ph-menu { background: #f8eee4; color: #2a1a2c; border: 1px solid rgba(42, 26, 44, .14); box-shadow: 0 24px 50px -20px rgba(42, 26, 44, .45); }
  .phone .ph-menu-list button { color: #2a1a2c; border-top-color: rgba(42, 26, 44, .14); }
  .phone .ph-menu-list button[aria-current="true"] .pm-t { color: #b8365f; }
  .phone .pm-src .pm-t { color: #4a2a4e; }

  .phone .screen { background: #f8eee4; color: #2a1a2c; padding: 26px 20px 28px; gap: 14px; }
  .phone .screen.p-sand { background: #f2e0d1; }
  .phone .screen.p-dusk { background: #2e1f38; color: #f8eee4; overflow: hidden; }
  .phone .more-below { background: linear-gradient(180deg, rgba(248, 238, 228, 0), #f8eee4 55%); color: #b8365f; }
  .phone .p-sand .more-below { background: linear-gradient(180deg, rgba(242, 224, 209, 0), #f2e0d1 55%); }
  .phone .screen h2 { font: 500 32px/1.08 var(--display); letter-spacing: -.02em; color: #2a1a2c; text-wrap: balance; }
  .phone .screen .k { font: 400 12px/1.3 var(--mono); letter-spacing: .02em; color: #b8365f; }
  .phone .screen p.t { font: 400 16px/1.6 var(--sans); color: #5a4654; }
  .phone .screen p.t.lg { font-size: 17.5px; }
  .phone .screen .src { font: 400 12px/1.5 var(--sans); color: #8a7480; }
  .phone .screen .quote { font: 500 24px/1.25 var(--display); letter-spacing: -.015em; color: #4a2a4e; text-wrap: pretty; }
  .phone .pv-photo { margin: 0; display: grid; gap: 8px; }
  .phone .pv-photo img { display: block; width: 100%; height: auto; }
  .phone .pv-photo.crop img { aspect-ratio: 16 / 10; object-fit: cover; }
  .phone .pv-photo.tall img { max-height: 440px; width: auto; max-width: 100%; }
  .phone .pv-photo figcaption { font: 400 11.5px/1.5 var(--mono); color: #8a7480; }
  .phone .pv-rows { border-top: 1px solid rgba(42, 26, 44, .3); }
  .phone .pv-rows > div { padding: 14px 0 15px; border-bottom: 1px solid rgba(42, 26, 44, .12); display: grid; gap: 5px; }
  .phone .pv-rows h3 { font: 500 21px/1.2 var(--display); letter-spacing: -.01em; color: #2a1a2c; }
  .phone .pv-rows p { font: 400 15px/1.55 var(--sans); color: #5a4654; }
  .phone .pv-rows .n { font: 500 26px/1 var(--display); color: #d9507a; }
  .phone .pv-rows dl { display: grid; grid-template-columns: 74px 1fr; gap: 3px 10px; margin-top: 4px; font-size: 13.5px; line-height: 1.4; }
  .phone .pv-rows dt { font: 400 11.5px/1.5 var(--mono); color: #8a7480; } .phone .pv-rows dd { color: #2a1a2c; font-weight: 500; }
  .phone .pv-figs { border-top: 1px solid rgba(42, 26, 44, .3); display: grid; grid-template-columns: 1fr 1fr; }
  .phone .pv-figs > div { padding: 14px 12px 16px 0; display: grid; gap: 6px; align-content: start; border-bottom: 1px solid rgba(42, 26, 44, .12); }
  .phone .pv-figs > div:nth-child(even) { padding-left: 14px; border-left: 1px solid rgba(42, 26, 44, .12); }
  .phone .pv-figs b { font: 500 38px/1 var(--display); letter-spacing: -.03em; color: #4a2a4e; }
  .phone .pv-figs > div:first-child b { color: #d9507a; }
  .phone .pv-figs span { font: 400 13.5px/1.45 var(--sans); color: #5a4654; }
  .phone .pv-dia { margin: 0; display: grid; gap: 10px; }
  .phone .pv-dia svg { display: block; width: 100%; height: auto; }
  .phone .pv-key { display: grid; gap: 7px; font: 400 13.5px/1.4 var(--sans); color: #5a4654; }
  .phone .pv-key li { display: grid; grid-template-columns: 24px 1fr; gap: 10px; align-items: start; }
  .phone .pv-key .sw { width: 24px; height: 14px; margin-top: 2px; border-radius: 2px; }
  .phone .pv-key .sw.line { height: 0; margin-top: 9px; border-top: 3px dashed var(--sw); border-radius: 0; }
  .phone .pv-key .n { width: 24px; height: 24px; border-radius: 50%; background: #d9507a; color: #fff; display: grid; place-items: center; font: 500 12px/1 var(--mono); }
  .phone .pv-key b { color: #2a1a2c; font-weight: 600; }
  .phone .pv-tbl { border-top: 1px solid rgba(42, 26, 44, .3); font-size: 13.5px; }
  .phone .pv-tbl .hd, .phone .pv-tbl .vals { display: grid; grid-template-columns: repeat(4, 1fr); text-align: right; }
  .phone .pv-tbl .hd { font: 400 11.5px/1 var(--mono); color: #8a7480; padding: 10px 0 8px; border-bottom: 1px solid rgba(42, 26, 44, .3); }
  .phone .pv-tbl .row { padding: 8px 0 7px; border-bottom: 1px solid rgba(42, 26, 44, .12); }
  .phone .pv-tbl .ind { color: #5a4654; line-height: 1.3; }
  .phone .pv-tbl .vals { font: 500 17px/1.2 var(--display); color: #2a1a2c; margin-top: 3px; }
  .phone .pv-src-list { display: grid; gap: 12px; border-top: 1px solid rgba(42, 26, 44, .3); padding-top: 12px; font: 400 14px/1.5 var(--sans); color: #5a4654; }
  .phone .pv-src-list li + li { padding-top: 12px; border-top: 1px solid rgba(42, 26, 44, .12); }
  .phone .btns { display: flex; flex-wrap: wrap; gap: 10px; }
  .phone .p-dusk h2, .phone .p-dusk .pv-big { color: #f8eee4; }
  .phone .p-dusk .k { color: #f2a3bd; }
  .phone .p-dusk p.t, .phone .p-dusk .src { color: #d9c7d4; }
  .phone .pv-big { font: 500 40px/1.05 var(--display); letter-spacing: -.03em; text-wrap: balance; }
  .phone .pv-sun { position: absolute; left: 50%; bottom: 0; width: 220px; height: 110px; margin-left: -110px; border-radius: 110px 110px 0 0; background: #f2c14e; pointer-events: none; }
  .phone .btn--sun { background: #f2c14e; color: #2a1a2c; border: 1px solid #f2c14e; }
  .phone .pv-photo.crop2 img { aspect-ratio: 16 / 9.5; object-fit: cover; object-position: 50% 40%; }
  .phone .p-dusk > :not(.pv-sun):not(.more-below) { position: relative; z-index: 1; }
  .phone .p-dusk.center { justify-content: center; padding-bottom: 140px; }
  .phone .p-dusk .btn--line { background: transparent; color: #f8eee4; border: 1px solid rgba(248, 238, 228, .5); }
  .phone .pv-ch { display: grid; gap: 6px; padding: 12px 0 14px; border-top: 1px solid rgba(42, 26, 44, .3); }
  .phone .pv-ch .art { aspect-ratio: 16 / 6.5; overflow: hidden; background: #e8a28c; position: relative; }
  .phone .pv-ch .art img, .phone .pv-ch .art svg { width: 100%; height: 100%; object-fit: cover; display: block; }
  .phone .pv-ch .art .tag { position: absolute; left: 10px; bottom: 10px; font: 400 11px/1 var(--mono); padding: 5px 8px; background: #f8eee4; color: #2a1a2c; }
  .phone .pv-ch .meta { font: 400 12px/1.3 var(--mono); color: #b8365f; margin-top: 4px; }
  .phone .pv-ch h3 { font: 500 22px/1.15 var(--display); letter-spacing: -.01em; }
  .phone .pv-ch p { font: 400 14.5px/1.5 var(--sans); color: #5a4654; }
  .phone .pv-ch a { font: 500 14.5px/1 var(--sans); color: #2a1a2c; text-underline-offset: 3px; }
  .phone .pv-ch .off { font: 400 12px/1.3 var(--mono); color: #8a7480; }
  .phone .pv-map { margin: 0; display: grid; gap: 8px; } .phone .pv-map svg { display: block; width: 100%; height: auto; }

  /* cover: the page's own watercolour hero, moved in by the script below */
  .phone .s-pcover { padding: 0; background: #fff; overflow: hidden; }
  .phone .s-pcover .more-below { display: none !important; }
  .phone .pv-art { position: absolute; inset: 0; }
  .phone .pv-art .hero-art { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
  .phone .pv-art::after { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 62%; background: linear-gradient(rgba(46, 31, 56, 0), rgba(46, 31, 56, .55) 38%, rgba(46, 31, 56, .94) 78%); }
  .phone .pv-cover-top { position: relative; z-index: 1; margin: auto 0 0; padding: 0 20px 26px; display: grid; gap: 12px; justify-items: start; text-align: left; }
  .phone .pv-cover-top .eyebrow { margin: 0; font-size: 10.5px; }
  .phone .pv-cover-top h1 { font: 500 42px/1.04 var(--display); letter-spacing: -.03em; color: #f8eee4; text-wrap: balance; }
  .phone .pv-cover-top .lede { font: 400 16px/1.5 var(--sans); color: #ecd9e2; max-width: 340px; }
  .phone .pv-cover-top .btn { margin-top: 4px; }
  .phone .pv-split { display: grid; gap: 12px; margin-top: 10px; padding-top: 16px; border-top: 1px solid rgba(42, 26, 44, .3); }
}
</style>"""

MOVE = """<script id="phone-v1-js">
/* phones: the hero's watercolour scene sits in the cover screen; it goes back to the hero on wider screens */
(()=>{const q=matchMedia('(max-width:760px)'),a=document.querySelector('.hv .hero-art'),slot=document.querySelector('.pv-art');if(!a||!slot)return;
const home=document.querySelector('.hv'),f=()=>{if(q.matches){a.setAttribute('preserveAspectRatio','xMinYMax slice');slot.append(a);}else{a.setAttribute('preserveAspectRatio','xMidYMax slice');home.prepend(a);}};f();q.addEventListener('change',f);})();
</script>"""


def svg_at(html, needle):
    i = html.index(needle)
    return html[i:html.index('</svg>', i) + 6]


def scr(name, body, cls=''):
    return f'\n    <section class="screen{(" " + cls) if cls else ""}" data-name="{name}">\n{body}\n    </section>\n'


def cover(eyebrow, title, lede):
    return scr('Cover', f"""      <div class="pv-art" aria-hidden="true"></div>
      <div class="pv-cover-top"><p class="eyebrow mono"><span class="dot"></span>{eyebrow}</p><h1>{title}</h1><p class="lede">{lede}</p>
        <button type="button" class="btn btn--sun" data-goto="1">Swipe to begin →</button></div>""", 's-pcover')


def photo(c, k, cls=''):
    src, w, h, alt, cap = c['img'][k]
    return f'      <figure class="pv-photo {cls}"><img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure>'


def key(items):
    return '<ul class="pv-key">' + ''.join(f'<li>{a}<span>{b}</span></li>' for a, b in items) + '</ul>'


def rows(items):
    return '      <div class="pv-rows">' + ''.join(x if x.startswith('<div') else f'<div>{x}</div>' for x in items) + '</div>'


def figs(items):
    return '      <div class="pv-figs">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in items) + '</div>'


def dusk(name, k, text, sub):
    return scr(name, f"""      <p class="k">{k}</p>
      <p class="pv-big">{text}</p>
      <p class="t">{sub}</p>
      <span class="pv-sun" aria-hidden="true"></span>""", 'p-dusk center')


def sources(c, cls='p-sand'):
    return scr('Sources', '      <p class="k">Sources</p>\n      <ol class="pv-src-list">' + ''.join(f'<li>{s}</li>' for s in c['sources']) + '</ol>', cls)


def nxt(k, title, back, back_href, fwd, fwd_href):
    return scr('Next chapter', f"""      <p class="k">{k}</p>
      <p class="pv-big">{title}</p>
      <div class="btns"><a class="btn btn--line" href="{back_href}">{back}</a><a class="btn btn--sun" href="{fwd_href}">{fwd} <span aria-hidden="true">→</span></a></div>
      <span class="pv-sun" aria-hidden="true"></span>""", 'p-dusk center')


def ch1(c, page):
    P, S = pal(PAPER), pal(SAND)
    m, st, f = c['made'], c['site'], c['facts']
    s = [cover('Chapter 1 of 6', 'How the bluff formed.', c['q']),
         scr('Island', f"""      <p class="k">How the island formed</p>
      <h2>Built at the edge of the ice.</h2>
      <p class="t lg">{c['island'][0]}</p>
      <p class="t">{c['island'][1]}</p>
      <p class="src">{c['island_src']}</p>"""),
         scr('Archive', '      <p class="k">From the archive</p>\n' + photo(c, 'bluffs', 'tall')),
         scr('Made of', f"""      <p class="k">What the bluff is made of</p>
      <h2>Loose sand over packed till.</h2>
      <p class="quote">{c['made_quote']}</p>
      <p class="src">{c['made_quote_src']}</p>""", 'p-sand'),
         scr('Inside the bluff', f"""      <p class="k">Inside the bluff · a cross-section, illustrative</p>
      <figure class="pv-dia">{strata_ph(S, 'v1p')}</figure>
      {key([(f'<span class="sw" style="background:{S["sand"]}"></span>', '<b>Upper layer</b> · loose sand and gravel, water passes through'),
            (f'<span class="sw" style="background:{S["till"]}"></span>', '<b>Lower layer</b> · packed glacial till'),
            (f'<span class="sw line" style="--sw:{S["water"]}"></span>', '<b>Water</b> runs sideways along the layers and out of the face as springs')])}""", 'p-sand'),
         scr('Layers', f"""      <p class="k">The layers</p>
      <p class="t">{m[0]}</p>
      <p class="t">{m[1]}</p>""", 'p-sand'),
         scr('Layers, cont.', f"""      <p class="k">The layers</p>
      <p class="t">{m[2]}</p>
      <p class="t">{m[3]}</p>
      <p class="src">{c['made_src']}</p>""", 'p-sand'),
         dusk('Statement', 'The layers', 'The layers themselves drive the erosion.', c['statement_sub'] + '.'),
         scr('Site and height', f"""      <p class="k">The site and its height</p>
      <h2>An ideal spot, on a cliff that wears away.</h2>
      <p class="t">{st[0]}</p>
      <p class="t">{st[2]}</p>"""),
         scr('Height', f"""      <p class="k">Height above the sea · drawn to scale</p>
      <figure class="pv-dia">{height_ph(P)}</figure>
      {key([(f'<span class="sw" style="background:{P["accent"]}"></span>', '<b>214 ft</b> · the light'),
            (f'<span class="sw" style="background:{P["ink"]}"></span>', '<b>157 ft</b> · the ground at the base of the lighthouse')])}
      <p class="t">{st[1]}</p>"""),
         scr('The view', '      <p class="k">From the top</p>\n' + photo(c, 'lantern')),
         scr('Around the light', '      <p class="k">Around the light</p>\n' + rows(f'<p class="k">{a}</p><h3>{b}</h3><p>{t}</p>' for a, b, t in f[:2])),
         scr('Around the light, cont.', '      <p class="k">Around the light</p>\n' + rows(f'<p class="k">{a}</p><h3>{b}</h3><p>{t}</p>' for a, b, t in f[2:]) + f'\n      <p class="src">{c["site_src"]}</p>'),
         scr('On paper', '      <p class="k">The site on paper</p>\n' + photo(c, 'survey', 'crop2') + '\n' + photo(c, 'plan', 'crop2')),
         sources(c),
         nxt('Next · Chapter 02', 'What wears it down.', '← Home', 'index.html', 'Chapter 02', 'chapter-2.html')]
    groups = [['0', 'Cover', 'Cover'], ['I', 'How the Island Formed', 'Island'], ['II', 'What It’s Made Of', 'Made of'],
              ['III', 'The Site and Its Height', 'Site and height'], ['§', 'Sources', 'Sources']]
    return s, groups


def ch2(c, page):
    P = pal(PAPER)
    sm, r, sea = c['slow_more'], c['rain'], c['sea']
    fr = lambda i: (f'<p class="n">{i + 1}</p><h3>{c["forces"][i][1]}</h3><p>{c["forces"][i][2]}</p>'
                    f'<dl><dt>How fast</dt><dd>{c["forces"][i][3]}</dd><dt>On site</dt><dd>{c["forces"][i][4]}</dd></dl>')
    trows = ''.join(f'<div class="row"><p class="ind">{a}</p><div class="vals">' + ''.join(f'<span>{v}</span>' for v in vals) + '</div></div>' for a, vals in c['table'])
    s = [cover('Chapter 2 of 6', 'What wears it down.', c['q']),
         scr('Four forces', f"""      <p class="k">The four erosion forces</p>
      <h2>Four forces, top to bottom.</h2>
      <p class="t lg">{c['four_intro']}</p>
      <p class="quote">{c['four_note']}</p>"""),
         scr('Where each force works', f"""      <p class="k">Where each force works · illustrative</p>
      <figure class="pv-dia">{forces_ph(P)}</figure>
      {key([(f'<span class="n">{i}</span>', t) for i, t in enumerate(['<b>Rain</b> hits the face', '<b>Runoff</b> pours over the edge', '<b>Seepage</b> · springs burst from the cliff', '<b>Waves</b> eat the base'], 1)])}"""),
         scr('Rain and runoff', '      <p class="k">Force by force</p>\n' + rows([fr(0), fr(1)]), 'p-sand'),
         scr('Seepage and waves', '      <p class="k">Force by force</p>\n' + rows([fr(2), fr(3)]) + f'\n      <p class="src">{c["four_src"]}</p>', 'p-sand'),
         dusk('Statement', 'Slow versus sudden', 'Slow and steady, then all at once.', c['statement_sub'] + '.'),
         scr('Slow versus sudden', f"""      <p class="k">Slow versus sudden</p>
      <h2>Waves wear. Storms strike.</h2>
""" + rows(f'<p class="k">{a}</p><h3>{b}</h3><p>{t}</p>' for a, b, t in c['slow']), 'p-sand'),
         scr('Waves, not sea level', f"""      <p class="k">Waves, not sea level</p>
      <p class="quote">{sm[0]}</p>
      <p class="t">{sm[1]}</p>
      <p class="t">{sm[2]}</p>""", 'p-sand'),
         scr('The cliff edge', '      <p class="k">From the archive</p>\n' + photo(c, 'sheet', 'tall') + f'\n      <p class="src">{c["slow_src"]}</p>', 'p-sand'),
         scr('Rain and groundwater', f"""      <p class="k">Rain and groundwater · the trends</p>
      <h2>Wetter, and in bigger bursts.</h2>
{figs(c['rain_figs'])}"""),
         scr('Rain on the island', f"""      <p class="k">Rain on the island</p>
      <p class="t">{r[0]}</p>
      <p class="t">{r[1]}</p>"""),
         scr('Groundwater', f"""      <p class="k">Groundwater</p>
      <p class="t">{r[2]}</p>
{photo(c, 'lawn', 'crop')}"""),
         scr('Drainage', f"""      <p class="k">Where the water starts</p>
      <p class="t">{r[3]}</p>
{photo(c, 'land', 'crop')}
      <p class="src">{c['rain_src']}</p>"""),
         scr('Waves and the sea', f"""      <p class="k">Waves and the sea · the trends</p>
      <h2>Higher seas, stronger storms.</h2>
{figs(c['sea_figs'])}""", 'p-sand'),
         scr('Rising seas', f"""      <p class="k">Rising seas</p>
      <p class="t">{sea[0]}</p>
      <p class="t">{sea[1]}</p>""", 'p-sand'),
         scr('Freeze and thaw', f"""      <p class="k">Freeze and thaw</p>
      <p class="quote">{sea[2]}</p>
      <p class="src">{c['sea_src']}</p>""", 'p-sand'),
         scr('Climate changes', f"""      <p class="k">Projected climate changes · Washington County</p>
      <p class="t">{c['table_lead']}</p>
      <div class="pv-tbl"><div class="hd">{''.join(f'<span>{x}</span>' for x in c['table_cols'])}</div>{trows}</div>
      <p class="src">{c['table_src']}</p>"""),
         sources(c),
         nxt('Next · Chapter 03', 'A century of retreat.', '← Chapter 01', 'chapter-1.html', 'Chapter 03', 'chapter-3.html')]
    groups = [['0', 'Cover', 'Cover'], ['I', 'Four Forces', 'Four forces'], ['II', 'Slow Versus Sudden', 'Slow versus sudden'],
              ['III', 'Rain and Groundwater', 'Rain and groundwater'], ['IV', 'Waves and the Sea', 'Waves and the sea'],
              ['V', 'Climate Changes', 'Climate changes'], ['§', 'Sources', 'Sources']]
    return s, groups


def home(page):
    mp = svg_at(page, '<svg', ) if False else svg_at(page[page.index('class="sx-map'):], '<svg')
    arts = re.findall(r'<article class="sx-card">(.*?)</article>', page, re.S)
    def card(h):
        art = re.search(r'<div class="art">(.*?)</div>', h, re.S).group(1)
        meta = re.search(r'<p class="meta"><b>(\d+)</b><span>(.*?)</span></p>', h)
        t = re.search(r'<h3>(.*?)</h3>', h).group(1); p = re.search(r'</h3><p>(.*?)</p>', h).group(1)
        a = re.search(r'<a href="([^"]+)">(.*?)</a>', h)
        tail = f'<a href="{a.group(1)}">{a.group(2)}</a>' if a else '<p class="off">Not in this prototype</p>'
        return f'<article class="pv-ch"><div class="art">{art}</div><p class="meta">{meta.group(1)} · {meta.group(2)}</p><h3>{t}</h3><p>{p}</p>{tail}</article>'
    cs = [card(h) for h in arts]
    s = [cover('Block Island · Southeast Lighthouse', 'Hundreds of feet. About a century.',
               'The ground under the lighthouse is moving. For more than 100 years, people have measured where this cliff ends, and every time they check, the edge is closer to the lighthouse than it was before.'),
         scr('Six chapters', f"""      <p class="k">Six chapters · about 10 minutes</p>
      <h2>One bluff. Six chapters.</h2>
      <p class="t">This is the story of one cliff and the lighthouse on top of it. It starts with how the cliff was made, then looks at what wears it away, how far it has moved, and what that means for the lighthouse. You can read the chapters in order or jump to the one that interests you most.</p>
      <div class="pv-split"><p class="k">The survey record</p>
      <h2>Every line is further inland.</h2>
      <p class="t">Each dashed line on the map marks a place where surveyors once found the edge of the bluff. The pink line is where the edge is today. By 1993, the edge had come so close that the lighthouse itself was lifted and rolled inland to stay ahead of it.</p>
      <figure class="pv-map">{mp}<figcaption class="src">Edge positions illustrative · Final art: NPS bluff-edge map and aerial surveys</figcaption></figure></div>"""),
         scr('Chapters 1–2', '      <p class="k">The story in six chapters</p>\n      ' + ''.join(cs[0:2])),
         scr('Chapters 3–4', '      <p class="k">The story in six chapters</p>\n      ' + ''.join(cs[2:4])),
         scr('Chapters 5–6', '      <p class="k">The story in six chapters</p>\n      ' + ''.join(cs[4:6])),
         scr('Start here', """      <p class="k">Start here · Chapter 01</p>
      <p class="pv-big">How the bluff formed.</p>
      <p class="t">What is this cliff made of, and why is it so easy to wear away?</p>
      <div class="btns"><a class="btn btn--sun" href="chapter-1.html">Chapter 01 <span aria-hidden="true">→</span></a><button type="button" class="btn btn--line" data-goto="1">See the survey lines</button></div>
      <span class="pv-sun" aria-hidden="true"></span>""", 'p-dusk center')]
    groups = [['0', 'Cover', 'Cover'], ['—', 'Six Chapters', 'Six chapters'],
              ['—', 'The Chapters', 'Chapters 1–2'], ['→', 'Start Here', 'Start here']]
    return s, groups


def write(fname, label, pill, fn, *args):
    path = f'{R}/{fname}'
    html = open(path).read()
    html = re.sub(r'\n?<!-- PHONE-V1 -->.*?<!-- /PHONE-V1 -->\n?', '\n', html, flags=re.S)
    html = re.sub(r'<style id="phone-v1">.*?</style>\n?', '', html, flags=re.S)
    screens, groups = fn(*args, html)
    n = len(screens)
    head = HEAD.replace('Chapter 3 of 6</span>', f'{pill}</span>').replace('v1-hz-ph', 'v1-hz-ph2')
    head = head.replace('<span class="brand">The Moving Bluff</span>', '<a class="brand" href="index.html" aria-label="The Moving Bluff, home">The Moving Bluff</a>')
    phone = (f'<!-- PHONE-V1 -->\n<div class="phone" aria-label="{label}, phone version">\n{head}'
             '  <div class="ph-menu" id="ph-menu" hidden><p class="ph-menu-k">Sections</p><nav class="ph-menu-list" aria-label="Sections"></nav></div>\n'
             '  <div class="ph-progress" aria-hidden="true"><span></span></div>\n'
             f'  <div class="ph-track" tabindex="0" aria-roledescription="carousel" aria-label="{label} sections" data-chapter="{label}" data-groups=\'{json.dumps(groups, ensure_ascii=False)}\'>'
             + ''.join(screens) +
             '  </div>\n  <nav class="ph-bar" aria-label="Sections">\n    <button type="button" class="ph-arrow" data-dir="-1" aria-label="Previous section">←</button>\n'
             f'    <button type="button" class="ph-where" aria-expanded="false" aria-controls="ph-menu" aria-haspopup="true"><span class="ph-name" aria-live="polite">{label} · Cover</span><span class="ph-count mono">Section 1 of {n}</span></button>\n'
             '    <button type="button" class="ph-arrow" data-dir="1" aria-label="Next section">→</button>\n  </nav>\n</div>\n'
             + MOVE + '\n<!-- /PHONE-V1 -->\n')
    j = html.index('<script id="hero-v1-js">')
    html = html[:j] + phone + html[j:]
    html = html.replace('</head>', CSS + '\n</head>', 1)
    open(path, 'w').write(html)
    print('wrote', path, n, 'screens')


write('chapter-1.html', 'Chapter 1', 'Chapter 1 of 6', ch1, C1)
write('chapter-2.html', 'Chapter 2', 'Chapter 2 of 6', ch2, C2)
write('index.html', 'Home', 'Home', home)


# ---------------- Chapter 3: content screens move to paper (the first five screens keep the sunset-to-night scene) ----------------
def ch3_css():
    css = open(f'{R}/styles.css').read()
    lines = [l for l in css.splitlines() if re.match(r'^\.content \.(century|cv-|st-|plans)', l) or l.startswith('@media (hover: hover) and (pointer: fine) { .content .st-tab')]
    lines = [l.replace('.content .', '.phone .ph-paper .') for l in lines]
    return ('<style id="phone-v1-ch3">\n@media (max-width: 760px) {\n'
            '  .phone .ph-paper { --paper: #f8eee4; --p-ink: #2a1a2c; --p-body: #5a4654; --p-faint: #8a7480; --p-label: #b8365f; --p-plum: #4a2a4e; --p-hot: #d9507a; --p-rule: rgba(42, 26, 44, .9); --p-hair: rgba(42, 26, 44, .16); }\n'
            '  .phone { background: transparent; }\n'
            '  .phone .screen.screen--scene { background: transparent; color: var(--text); }\n'
            '  .phone .screen.screen--scene.screen--cover { color: var(--plum); }\n'
            '  .phone .screen--scene:not(.screen--cover) h2 { color: #fff; }\n'
            '  .phone .screen--scene .more-below { background: linear-gradient(180deg, rgba(14, 9, 28, 0), rgba(14, 9, 28, .85) 55%); color: var(--sun); }\n'
            '  .phone .screen--scene .kicker { text-transform: none; letter-spacing: .02em; }\n'
            '  .phone .pv-rows .yr { font: 500 30px/1 var(--display); letter-spacing: -.02em; color: #2a1a2c; }\n'
            '  .phone .pv-rows .rate { font: 500 38px/1 var(--display); letter-spacing: -.03em; color: #4a2a4e; }\n'
            '  .phone .pv-rows .hot .rate, .phone .pv-rows .hot .yr { color: #d9507a; }\n'
            '  .phone .pv-rows .spec { font: 400 12px/1.4 var(--mono); color: #8a7480; }\n'
            '  .phone .pv-rows.tl > div { grid-template-columns: 84px 1fr; column-gap: 12px; row-gap: 2px; align-items: baseline; padding: 10px 0 11px; }\n'
            '  .phone .pv-rows.tl .yr { font-size: 24px; grid-row: span 2; } .phone .pv-rows.tl h3 { font-size: 17px; grid-column: 2; } .phone .pv-rows.tl p:not(.yr) { font-size: 14px; grid-column: 2; }\n'
            '  .phone .pv-rows.tl figure { grid-column: 1 / -1; margin: 8px 0 0; display: grid; gap: 6px; }\n'
            '  .phone .pv-rows.tl figure img { width: 100%; aspect-ratio: 16 / 6; object-fit: cover; display: block; }\n'
            '  .phone .pv-rows.tl figcaption { font: 400 11.5px/1.4 var(--mono); color: #8a7480; }\n'
            '  .phone .ph-paper .century--phone { margin: 2px 0; }\n'
            '  .phone .ph-paper .stepper--phone .st-tab { font-size: 17px; padding: 8px 0 10px; }\n'
            '  .phone .ph-paper .stepper--phone .st-year { font-size: 44px; }\n  .phone .ph-paper .stepper--phone .st-desc { font-size: 15.5px; }\n'
            + '\n'.join('  ' + l for l in lines) + '\n}\n</style>')


def ch3():
    path = f'{R}/chapter-3.html'
    html = open(path).read()
    i = re.search(r'    <section class="screen[^"]*" data-name="Measured retreat">', html).start()  # re-runnable
    j = html.index('  </div>\n\n  <nav class="ph-bar"', html.index('data-name="Next chapter"'))
    iv = lambda n, yr, rate, spec, cls='': f'<div class="{cls}"><p class="k">{n} · interval</p><p class="yr">{yr}</p><p class="rate">{rate}</p><p class="spec">{spec}</p></div>'
    tl = lambda yr, h, t, extra='', cls='': f'<div class="{cls}"><p class="yr">{yr}</p><h3>{h}</h3><p>{t}</p>{extra}</div>'
    photo51 = '<figure><img src="../images/aerial-1951.jpg" width="900" height="662" loading="lazy" decoding="async" alt="U.S. Coast Guard aerial photograph, 1951, of the lighthouse and keeper’s house."><figcaption>1951 · Coast Guard aerial</figcaption></figure>'
    s = [scr('Measured retreat', """      <p class="k">Measured retreat</p>
      <h2>Fastest between 1909 and&nbsp;1950.</h2>
      <p class="t">In 1988, the National Park Service made a map comparing four surveys of the bluff edge, from 1875, 1909, 1950 and 1988.</p>
""" + rows([iv('01', '1875–1909', '1.9 ft/yr', '34 yrs · 66 ft · 20 m'), iv('02', '1909–1950', '3.2 ft/yr', '41 yrs · 131 ft · 40 m', 'hot')]), 'ph-paper'),
         scr('Measured retreat, cont.', """      <p class="k">Measured retreat</p>
""" + rows([iv('03', '1950–1988', '1.7 ft/yr', '38 yrs · 66 ft · 20 m'), iv('04', '1875–1988 · whole', '2.3 ft/yr', '113 yrs · 262 ft · 80 m')]) + """
      <p class="src">Measured at the southwest corner of the lighthouse property, not at the lighthouse itself. Source: National Park Service, 1988, in the BISE Long-term Resilience Plan (AECOM, 2026), Table 3, p. 17.</p>""", 'ph-paper'),
         scr('Episodic', """      <p class="k">Episodic</p>
      <h2>Erosion is episodic, not&nbsp;steady.</h2>
      <div class="century century--phone" data-century role="group" aria-label="Animated illustration: the bluff edge retreats in slumps from 1875 to 1988, then the lighthouse is rolled back in 1993."></div>
      <p class="t">From 1909 to 1950, the edge moved back about 3.2 feet a year. In the periods before and after, it moved 1.9 and 1.7 feet a year, and over all 113 years the average works out to 2.3 feet a year.</p>""", 'ph-paper p-sand'),
         scr('Timeline', '      <p class="k">Timeline</p>\n' + rows([
             tl('1875', 'Built', '300+ ft from the edge'),
             tl('1950s', 'Watched', 'Coast Guard begins monitoring', photo51),
             tl('1983', 'Closing in', '75 to 80 ft remain'),
             tl('1990s', 'At the edge', 'Buildings 55 ft from the edge', cls='hot'),
             tl('1993', 'Moved', 'Rolled 360 ft in three legs, about 250 ft inland')]).replace('class="pv-rows"', 'class="pv-rows tl"'), 'ph-paper'),
         scr('Survey by survey', """      <p class="k">Survey by survey · interactive</p>
      <div class="stepper stepper--phone" data-stepper></div>""", 'ph-paper p-sand'),
         scr('Later studies', """      <p class="k">Later studies</p>
      <h2>What later studies found.</h2>
      <p class="t">Much of what we know about recent erosion here comes from Dr. Bryan A. Oakley, Professor and Chair of Environmental Earth Science at Eastern Connecticut State University.</p>
""" + figs([('0.75 ft', 'a year on average, 1886–2018'), ('1.6 ft', 'a year between 2011 and 2018: the rate more than doubled')]), 'ph-paper'),
         scr('Near the lighthouse', """      <p class="k">Near the lighthouse</p>
      <p class="quote">Along the southeast coast, the edge moved back more than 90 feet on average over that time, and more than 300 feet in some places.</p>
      <p class="t">Studies of the island’s southeast corner found rates from 0.1 to 1.4 feet a year, and some of the highest were close to the lighthouse. Erosion is often slow, about 0.6 feet (0.18 meters) a year on average, but catastrophic slope failures have also occurred.</p>
      <p class="src">Sources: LTR (AECOM, 2026), pp. 6, 15, 22, citing Oakley et al. 2017, 2022, 2023.</p>""", 'ph-paper'),
         scr('Why rates differ', """      <p class="k">A caveat</p>
      <h2>Why the rates don’t agree.</h2>
      <p class="t">You’ll find rates from 0.1 to 3.2 feet a year in the reports, from different years, stretches of the bluff and methods.</p>
      <p class="quote">Long-term averages smooth out the big collapses, and a single collapse can take far more than the average in a moment.</p>
      <p class="t">So the answer depends on where and when you measure.</p>
      <p class="src">Source: LTR (AECOM, 2026), p. 22.</p>""", 'ph-paper p-sand'),
         scr('Sources', """      <p class="k">Sources</p>
      <ol class="pv-src-list"><li><i>BISE Long-term Resilience Plan</i>, Version 3. AECOM for South Fork Wind, July 21, 2026.</li><li><i>BISE Cyclical Maintenance Plan</i> (draft). AECOM for South Fork Wind, June 4, 2026.</li><li><i>Block Island Southeast Light</i>, HAER RI,5-NESH,1-. Historic American Engineering Record, Library of Congress.</li><li>National Park Service bluff-retreat map, 1988 (<i>LTR</i> Figure 9, Table 3).</li><li>Oakley et al. 2017; Oakley 2022; Oakley 2023, as cited in the <i>LTR</i>.</li></ol>""", 'ph-paper p-sand'),
         nxt('Next · Chapter 04', 'When the cliff lets go.', '← Chapter 02', 'chapter-2.html', 'Chapter 04', '#chapter-4')]
    html = html[:i] + ''.join(x.lstrip('\n') + '\n' for x in s).rstrip('\n') + '\n' + html[j:]
    # the scene screens: sentence-case labels, no "//"
    html = re.sub(r'(<p class="kicker mono">)// (?:\d\d|Next) — ([^<]+)</p>', lambda m: m.group(1) + m.group(2)[0].upper() + m.group(2)[1:] + '</p>', html)
    html = html.replace('<p class="kicker mono">// In this chapter</p>', '<p class="kicker mono">In this chapter</p>')
    html = re.sub(r'<style id="phone-v1">.*?</style>\n?', '', html, flags=re.S)
    html = re.sub(r'<style id="phone-v1-ch3">.*?</style>\n?', '', html, flags=re.S)
    html = html.replace('</head>', CSS + '\n' + ch3_css() + '\n</head>', 1)
    open(path, 'w').write(html)
    print('wrote', path)


ch3()
