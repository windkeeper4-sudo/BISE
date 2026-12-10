"""Var1: heroes for Home, Chapter 1 and Chapter 2, after the Figma Var1 Sunset frames
(Home 282:530, Ch1 282:545, Ch2 282:560).

Each hero is a still of Chapter 3's sunset scene (scene 1 of the SVG in chapter-3.html),
recoloured per page:
  Home = lilac dusk, the sun half sunk on the horizon, the foot of the scene going dark
  Ch1  = warm sunrise, a pale sun right, striped layers on the bluff face
  Ch2  = grey squall, no sun, rain, blue water, springs running down the face
The scene does not pin or scrub (that stays Chapter 3's), so the page scrolls straight on
into the hill bands and the paper sections.

Also fixes the phone layout of these three pages: styles.css hides .nav/.hero/.content
under 760 px because Chapter 3 has its own phone screens.

usage: python3 tools/ch12/hero_v1.py   (from the repo root; rerunnable, replaces its own blocks)"""
import random
import re

R = 'Var1'


def scene():
    s = open(f'{R}/chapter-3.html').read()
    svg = s[s.index('<!--SCENE-->') + 12:s.index('<!--/SCENE-->')]
    # keep scene 1 and the paper texture, drop dusk swells and night
    a, b = svg.index('<g id="scene2"'), svg.index('<image class="wc-paper"')
    svg = svg[:a] + svg[b:]
    svg = svg.replace('class="parallax"', 'class="hero-art"')
    svg = svg.replace('<rect id="bg" width="750" height="500" opacity="0.85"', '<rect id="bg" width="750" height="500"')
    svg = re.sub(r'(<g id="gulls1"[^>]*?)opacity="0"', r'\1opacity="1"', svg)
    return svg


def rain(w, h, n, seed, stroke):
    rnd = random.Random(seed)
    d = []
    for _ in range(n):
        x, y = rnd.uniform(-40, w + 40), rnd.uniform(-20, h)
        L = rnd.uniform(9, 17)
        d.append(f'M{x:.0f},{y:.0f}l{-L * .3:.1f},{L:.1f}')
    return f'<path class="rain" d="{" ".join(d)}" stroke="{stroke}" stroke-width=".7" stroke-linecap="round" fill="none"/>'


def sky(stops):
    return ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)


# per page: sky gradient (centre, radius, stops), sea, cliff filters, extras
V = {
    'home': dict(
        sun=(650, 302, 520), sky=[(0, '#fbe3cf'), (.048, '#fbe3cf'), (.05, '#f1d2c8'), (.16, '#e4c6cf'), (.42, '#c8b3cc'), (1, '#9f9bc8')],
        sea=('#cbbfd6', '#3a374c'),
        css='.hv-home .hero-art image:not(.wc-paper):not(.wc-lh){filter:saturate(.55) hue-rotate(-8deg) brightness(.92)}'
            '.hv-home #s1-b1 image{filter:saturate(.25) brightness(.82) hue-rotate(40deg)!important}'
            '.hv-home #lh1{transform:translateX(62px)}',
        extra='<rect x="-60" y="380" width="870" height="130" fill="url(#hv-foot)"/>',
        defs='<linearGradient id="hv-foot" x1="0" y1="380" x2="0" y2="500" gradientUnits="userSpaceOnUse">'
             '<stop offset="0" stop-color="#100d16" stop-opacity="0"/><stop offset="1" stop-color="#100d16" stop-opacity=".95"/></linearGradient>',
        eyebrow='Block Island · Southeast Lighthouse',
        h1='Hundreds of feet.<br>About a century.',
        lede='The ground under the lighthouse is moving. For more than 100 years, people have measured where this cliff ends, and every time they check, the edge is closer to the lighthouse than it was before.',
        ctas=[('btn--ink', 'chapter-1.html', 'Start the story'), ('btn--glass', '#record', 'See the survey lines')],
        cta_nav='6 chapters', skip='#chapters-intro'),
    'ch1': dict(
        sun=(700, 249, 560), sky=[(0, '#fdf2c8'), (.066, '#fbeabb'), (.07, '#f8d59a'), (.2, '#f8bd7a'), (.5, '#f3a479'), (1, '#f19a7a')],
        sea=('#f2cd9c', '#b07e7f'),
        css='.hv-ch1 .hero-art image:not(.wc-paper):not(.wc-lh){filter:saturate(.9) hue-rotate(10deg)}'
            '.hv-ch1 #lh1{transform:translateX(10px)}',
        extra='', defs='', strata=True,
        eyebrow='Chapter 1 of 6',
        h1='How the bluff formed.',
        lede='What is this cliff made of, and why is it so easy to wear away?',
        ctas=[('btn--ink', '#s1', 'Start reading'), ('btn--glass', 'index.html#chapters', 'All chapters')],
        cta_nav='Chapter 1 of 6', skip='#s1'),
    'ch2': dict(
        sun=(470, 200, 620), sky=[(0, '#ece4dc'), (.12, '#d9d4d0'), (.35, '#b2bcc6'), (1, '#8696a6')],
        sea=('#92a8b8', '#47637a'),
        css='.hv-ch2 .hero-art image:not(.wc-paper):not(.wc-lh){filter:saturate(.3) sepia(.15) brightness(.95)}'
            '.hv-ch2 #glint{opacity:1}.hv-ch2 #clouds{filter:brightness(.45) saturate(.4);opacity:.95}.hv-ch2 #lh1{transform:translateX(36px)}',
        extra='', defs='', rain=True, springs=True,
        eyebrow='Chapter 2 of 6',
        h1='What wears it&nbsp;down.',
        lede='What forces are taking the bluff apart, and how?',
        ctas=[('btn--ink', '#s1', 'Start reading'), ('btn--glass', 'index.html#chapters', 'All chapters')],
        cta_nav='Chapter 2 of 6', skip='#s1'),
}

NAV_LINKS = [('index.html#chapters', 'Chapters'), ('index.html#record', 'The survey record'), ('chapter-1.html#s3', 'About the lighthouse')]

CSS = """<style id="hero-v1">
/* Var1 heroes (tools/ch12/hero_v1.py) */
.hv{position:relative;height:100vh;height:100svh;min-height:640px;max-height:1000px;overflow:hidden;background:#fff}
.hv .hero-art{position:absolute;inset:0;width:100%;height:100%;display:block}
.hv .hero{position:relative;z-index:2;inset:auto;padding-top:clamp(120px,17vh,156px);pointer-events:auto}
.hv .hero h1{max-width:13ch}
.hv #s1-w1,.hv #s1-w2,.hv #s1-w3,.hv #s1-shore{display:none}
.hv-home .hero h1{max-width:none}
.hv::after{content:"";position:absolute;left:0;right:0;bottom:0;height:14%;z-index:1;pointer-events:none;background:linear-gradient(rgba(142,90,124,0),#8e5a7c)}
.hv-home::after{background:linear-gradient(rgba(16,13,22,0),#8e5a7c)}
.hv + main.content{margin-top:0}
.nav{background:transparent;color:var(--plum);border-bottom:1px solid transparent}
.nav.solid{background:rgba(248,238,228,.9);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);color:#2a1a2c;border-bottom-color:rgba(42,26,44,.12)}
.hv-ch2 .hero::before{background:radial-gradient(closest-side,rgba(236,228,220,.78),rgba(236,228,220,.45) 58%,rgba(236,228,220,0))}
.hv-home .hero::before{background:radial-gradient(closest-side,rgba(240,222,226,.75),rgba(240,222,226,.42) 58%,rgba(240,222,226,0))}
/* phones: styles.css hides these for Chapter 3's swipe screens; these pages scroll normally */
@media (max-width:760px){
  html,body{height:auto;overflow:visible}
  .nav,.content{display:block}.nav{display:flex}
  .hv .hero{display:block;padding-top:110px}
  .nav .nav-links,.nav .nav-cta{display:none!important}.nav .cm-btn{display:inline-grid!important;margin-left:auto}
  .sx-split,.sx-photos,.sx-photos.even,.sx-cards,.sx-rows,.sx-rows.two,.sx-figs{grid-template-columns:1fr!important;gap:32px!important}
  .sx-two{grid-template-columns:1fr!important}.sx-two::before{display:none}
  .sx-two>p,.sx-two>p:nth-child(even){grid-column:1!important;padding:0!important}.sx-two>p+p{margin-top:16px!important}
  .sx-table,.content table{display:block;overflow-x:auto}
  .content svg,.content img{max-width:100%;height:auto}
  .hv{min-height:600px;max-height:760px}
  .hv .hero-art{height:100%}
}
@@VCSS@@
</style>"""

NAV_JS = """<script id="hero-v1-js">
(()=>{const n=document.getElementById('nav');if(!n)return;const f=()=>n.classList.toggle('solid',scrollY>40);const a=document.querySelector('.hv .hero-art'),q=matchMedia('(max-width:760px)'),fr=()=>a&&a.setAttribute('preserveAspectRatio',q.matches?'xMinYMax slice':'xMidYMax slice');fr();q.addEventListener('change',fr);addEventListener('scroll',f,{passive:true});f();})();
</script>"""


def build(page, key):
    v = V[key]
    svg = scene()
    cx, cy, r = v['sun']
    grad = (f'<radialGradient id="bg_grad" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="userSpaceOnUse">'
            f'{sky(v["sky"])}</radialGradient>')
    svg = re.sub(r'<radialGradient id="bg_grad".*?</radialGradient>', grad, svg, count=1, flags=re.S)
    s1, s2 = v['sea']
    svg = re.sub(r'(<stop offset="0" stop-color=")[^"]*(" id="sea1"/>)', rf'\g<1>{s1}\2', svg)
    svg = re.sub(r'(<stop offset="1" stop-color=")[^"]*(" id="sea2"/>)', rf'\g<1>{s2}\2', svg)
    defs = v['defs']
    over = ''
    if v.get('strata'):
        # bands across the bluff face, cut to the shape of the main cliff layer
        img = re.search(r'<g id="s1-b2">\s*(<image [^>]*/>)', svg).group(1)
        defs += ('<filter id="hv-white"><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 0"/></filter>'
                 f'<mask id="hv-cliff" maskUnits="userSpaceOnUse" x="-200" y="0" width="1100" height="600">'
                 f'{img.replace("<image ", "<image filter=\"url(#hv-white)\" ")}</mask>')
        bands = ''.join(f'<rect x="-120" y="{y}" width="580" height="{h}" fill="{c}"/>' for y, h, c in
                        [(286, 7, '#5b2f3f'), (302, 4, '#7a4250'), (330, 9, '#5b2f3f'), (352, 5, '#7a4250'),
                         (378, 10, '#57303f'), (404, 6, '#7a4250'), (430, 11, '#50293a'), (458, 6, '#6d3a49')])
        over = f'<g mask="url(#hv-cliff)" opacity=".55" style="mix-blend-mode:multiply">{bands}</g>'
        svg = svg.replace(img, img + over, 1)
    if v.get('springs'):
        springs = ''.join(f'<path d="M{x},{y} q-3,{h * .35:.0f} 1,{h * .6:.0f} t-1,{h * .4:.0f}" stroke="#f4efe9" stroke-width="1.6" '
                          f'stroke-linecap="round" fill="none" opacity=".85"/>' for x, y, h in [(318, 300, 92), (342, 318, 100), (366, 334, 84)])
        svg = svg.replace('<g id="s1-w2">', springs + '<g id="s1-w2">', 1)
    if v.get('rain'):
        v['extra'] += rain(750, 500, 360, 7, 'hsl(215 12% 34% / .55)')
    if key == 'home':
        svg = svg.replace('<rect id="lamp1"', '<circle cx="140" cy="199" r="16" fill="url(#lamp)"/><rect id="lamp1"', 1)
    if defs:
        svg = svg.replace('</defs>', defs + '</defs>', 1)
    svg = svg.replace('<image class="wc-paper"', v['extra'] + '<image class="wc-paper"', 1)

    ctas = ''.join(f'<a class="btn {c}" href="{h}">{t}</a>' for c, h, t in v['ctas'])
    hero = (f'<!--HERO--><section class="hv hv-{key}" id="top" aria-label="Introduction">{svg}'
            f'<header class="hero"><p class="eyebrow mono"><span class="dot"></span>{v["eyebrow"]}</p>'
            f'<h1>{v["h1"]}</h1><p class="lede">{v["lede"]}</p><div class="hero-ctas">{ctas}</div></header></section><!--/HERO-->')

    h = open(page).read()
    # remove earlier versions of this block and the temporary dusk band
    h = re.sub(r'<!--HERO-->.*?<!--/HERO-->', '', h, flags=re.S)
    h = re.sub(r'<header class="sx-hero".*?</header>\n?', '', h, flags=re.S)
    h = re.sub(r'\.nav,\.nav\.solid\{[^\n]*\n', '', h)
    h = re.sub(r'\.sx-hero[^\n]*\n', '', h)
    h = re.sub(r'<style id="hero-v1">.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<script id="hero-v1-js">.*?</script>\n?', '', h, flags=re.S)
    h = h.replace('</head>', CSS.replace('@@VCSS@@', v['css']) + '\n</head>', 1)
    h = h.replace('<main class="content">', hero + '\n<main class="content">', 1)
    # header: same links as the Figma heroes
    h = re.sub(r'<ul class="nav-links">.*?</ul>',
               '<ul class="nav-links">' + ''.join(f'<li><a href="{a}">{t}</a></li>' for a, t in NAV_LINKS) + '</ul>', h, count=1, flags=re.S)
    h = re.sub(r'<span class="nav-cta">[^<]*</span>', f'<span class="nav-cta">{v["cta_nav"]}</span>', h, count=1)
    h = h.replace('<script src="app.js"></script>', NAV_JS + '\n<script src="app.js"></script>', 1)
    open(page, 'w').write(h)


if __name__ == '__main__':
    build(f'{R}/index.html', 'home')
    build(f'{R}/chapter-1.html', 'ch1')
    build(f'{R}/chapter-2.html', 'ch2')
    print('ok')
