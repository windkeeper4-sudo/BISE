"""Builds the inline SVG scroll scene for index.html (sunset -> dusk -> night over the
Mohegan Bluffs, the ocean and the Southeast Light). Original artwork; the scroll choreography
follows the Solstice / Dusk Valley pattern (layers moved by GSAP ScrollTrigger in app.js).

Run:  python3 tools/build_scene.py   (rewrites the block between <!--SCENE--> markers in Var1/chapter-3.html)
"""
import math, random, re, pathlib

W, H, SEA = 750, 500, 300  # viewBox and horizon line


def fmt(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def walk(x0, x1, y, amp, step, rnd, smooth=0.6):
    """Smoothed random walk along x, returns list of (x, y)."""
    pts, v, yy = [], 0.0, 0.0
    x = x0
    while x <= x1 + 0.01:
        v = v * smooth + rnd.uniform(-1, 1) * amp
        yy = yy * 0.85 + v
        pts.append((x, y + yy))
        x += step
    return pts


def bluff(seed, x_left, x_edge, top, x_toe, toe_y, jag=6, bottom=H + 40):
    """Clay bluff seen from the beach: flat top from x_left to x_edge, a steep gullied face
    down to the toe. Returns path d."""
    r = random.Random(seed)
    topline = walk(x_left, x_edge, top, 0.5, 6, r)
    face = []
    n = 14
    for i in range(1, n + 1):
        t = i / n
        x = x_edge + (x_toe - x_edge) * (t ** 1.35) + r.uniform(-jag, jag) * (1 - t * 0.5)
        y = top + (toe_y - top) * t + r.uniform(-jag * 0.4, jag * 0.4)
        face.append((x, y))
    pts = [(x_left - 60, bottom)] + [(x_left - 60, top + 2)] + topline + face + [(x_toe + (bottom - toe_y) * 0.55, bottom)]
    return fmt(pts)


def gullies(seed, x_edge, top, x_toe, toe_y, n, color, opacity):
    r = random.Random(seed)
    out = []
    for i in range(n):
        t0 = r.uniform(0.05, 0.6)
        x = x_edge + (x_toe - x_edge) * t0 * 0.6 - r.uniform(10, 120)
        y0 = top + r.uniform(4, 18)
        pts = [(x, y0)]
        y = y0
        while y < toe_y + 10:
            y += r.uniform(8, 16)
            x += r.uniform(-3, 4) + 1.2
            pts.append((x, y))
        d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{opacity}" stroke-width="{r.uniform(0.8, 2.2):.1f}" stroke-linecap="round"/>')
    return "".join(out)


def band(seed, y, amp, freq, fill, x0=-60, x1=W + 60, bottom=H + 300, phase=0.0):
    r = random.Random(seed)
    pts = []
    x = x0
    while x <= x1:
        yy = y + math.sin(x / freq + phase) * amp + r.uniform(-amp * 0.3, amp * 0.3)
        pts.append((x, yy))
        x += 10
    pts = [(x0, bottom)] + pts + [(x1, bottom)]
    return f'<path d="{fmt(pts)}" fill="{fill}"/>'


def lighthouse(x, y, s, body, roof, glow=None, lid="", ground=None):
    """Keeper's house + octagonal tower, standing on (x, y), scale s."""
    def P(px, py):
        return f"{x + px * s:.1f},{y + py * s:.1f}"
    house = (f'<path d="M{P(-44,0)} L{P(-44,-22)} L{P(-30,-38)} L{P(-16,-22)} L{P(-4,-22)} L{P(-4,0)} Z" fill="{body}"/>'
             f'<rect x="{x - 40 * s:.1f}" y="{y - 44 * s:.1f}" width="{3 * s:.1f}" height="{19 * s:.1f}" fill="{body}"/>'  # runs down into the roof so it does not float
             f'<rect x="{x - 21 * s:.1f}" y="{y - 32 * s:.1f}" width="{3 * s:.1f}" height="{10 * s:.1f}" fill="{body}"/>')
    tower = (f'<path d="M{P(-6,0)} L{P(-4.2,-46)} L{P(4.2,-46)} L{P(6,0)} Z" fill="{body}"/>'
             f'<rect x="{x - 6 * s:.1f}" y="{y - 48 * s:.1f}" width="{12 * s:.1f}" height="{2.4 * s:.1f}" fill="{roof}"/>')
    lantern_fill = glow or roof
    lantern = (f'<rect id="{lid}" x="{x - 3.6 * s:.1f}" y="{y - 55 * s:.1f}" width="{7.2 * s:.1f}" height="{7 * s:.1f}" fill="{lantern_fill}"/>'
               f'<path d="M{P(-4.6,-55)} L{P(0,-60)} L{P(4.6,-55)} Z" fill="{roof}"/>')
    pad = (f'<path d="M{x - 58 * s:.1f},{y + 14 * s:.1f} L{x - 54 * s:.1f},{y - 1.5 * s:.1f} L{x + 14 * s:.1f},{y - 1.5 * s:.1f} L{x + 20 * s:.1f},{y + 14 * s:.1f} Z" fill="{ground}"/>' if ground else "")
    return pad + house + tower + lantern


def gulls(seed, n, x0, x1, y0, y1, color, size=1.0):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, s = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0.6, 1.2) * size
        out.append(f'<path d="M{x - 6 * s:.1f},{y - 2 * s:.1f} Q{x - 3 * s:.1f},{y - 4 * s:.1f} {x:.1f},{y:.1f} Q{x + 3 * s:.1f},{y - 4 * s:.1f} {x + 6 * s:.1f},{y - 2 * s:.1f}" fill="none" stroke="{color}" stroke-width="{1.3 * s:.1f}" stroke-linecap="round"/>')
    return "".join(out)


def stars(seed, n):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.uniform(5, W - 5), r.uniform(5, 270)
        rad = r.choice([0.9, 1.1, 1.4, 1.4, 1.6])
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}"/>')
    return "".join(out)


def clouds():
    shapes = [
        ("cloud1", 60, 120, 230, -120), ("cloud2", 420, 80, 180, 80),
        ("cloud3", 250, 190, 260, -60), ("cloud4", 560, 160, 200, 40),
    ]
    out = []
    for cid, x, y, w, _ in shapes:
        out.append(
            f'<g id="{cid}" opacity="0.75">'
            f'<path d="M{x},{y} h{w}" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
            f'<path d="M{x + w * 0.18:.0f},{y - 9} h{w * 0.55:.0f}" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".45"/>'
            f'<path d="M{x + w * 0.35:.0f},{y + 9} h{w * 0.5:.0f}" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".35"/></g>')
    return "".join(out)


def build():
    defs = f"""
<defs>
  <radialGradient id="bg_grad" cx="505" cy="-30" r="320" gradientUnits="userSpaceOnUse">
    <stop offset="0.1" stop-color="#F5C54E" id="sun"/>
    <stop offset="0.1" stop-color="#FFDBA6"/>
    <stop offset="0" stop-color="#F7BB93"/>
    <stop offset="0" stop-color="#F2995E"/>
    <stop offset="0" stop-color="#f07560"/>
    <stop offset="0.8" stop-color="#FFAB93"/>
  </radialGradient>
  <linearGradient id="sea" x1="0" y1="{SEA}" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#f6b59c" id="sea1"/><stop offset="1" stop-color="#8c5a86" id="sea2"/>
  </linearGradient>
  <linearGradient id="clay" x1="0" y1="180" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#d98981"/><stop offset="1" stop-color="#9c536b"/>
  </linearGradient>
  <linearGradient id="clay2" x1="0" y1="200" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#b86f80"/><stop offset="1" stop-color="#70375a"/>
  </linearGradient>
  <linearGradient id="clay3" x1="0" y1="260" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#6a4672"/><stop offset="1" stop-color="#2b2850"/>
  </linearGradient>
  <linearGradient id="dusk" x1="0" y1="300" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#2c2c50" id="dusk1"/><stop offset="1" stop-color="#434375" id="dusk2"/>
  </linearGradient>
  <radialGradient id="bg2-grad" cx="365" cy="500" r="632" gradientTransform="translate(750 552.6) rotate(180) scale(1 1.11)" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="hsla(349,94%,75%,1)"/><stop offset="0.12" stop-color="hsla(342,49%,62%,1)"/>
    <stop offset="0.18" stop-color="hsla(328,37%,56%,1)"/><stop offset="0.33" stop-color="hsla(281,33%,48%,1)"/>
    <stop offset="0.45" stop-color="hsla(266,38%,43%,1)"/><stop offset="0.55" stop-color="hsla(261,37%,32%,1)"/>
    <stop offset="0.64" stop-color="hsla(253,36%,24%,1)"/><stop offset="0.72" stop-color="hsla(244,33%,19%,1)"/>
    <stop offset="0.78" stop-color="hsla(240,33%,17%,1)"/>
  </radialGradient>
  <linearGradient id="nsea" x1="0" y1="{SEA}" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#3a2f63"/><stop offset="1" stop-color="#120e22"/>
  </linearGradient>
  <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff3c4" stop-opacity=".85"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="lamp"><stop offset="0" stop-color="#fff6cf"/><stop offset=".35" stop-color="#f5c54e" stop-opacity=".7"/><stop offset="1" stop-color="#f5c54e" stop-opacity="0"/></radialGradient>
  <linearGradient id="fstar-tail" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>"""

    # ---------- SCENE 1: sunset ----------
    glint = "".join(
        f'<rect x="{500 + random.Random(i).uniform(-40, 40) - w / 2:.1f}" y="{306 + i * 7}" width="{w:.0f}" height="1.6" rx=".8" fill="#fff" opacity="{0.55 - i * 0.04:.2f}"/>'
        for i, w in enumerate([60, 44, 70, 38, 52, 30, 46, 24]))
    s1 = f"""
<g id="scene1">
  <g id="clouds">{clouds()}</g>
  <path id="s1-shore" d="M560,{SEA} C600,{SEA - 12} 640,{SEA - 16} 690,{SEA - 10} C720,{SEA - 7} 740,{SEA - 8} 760,{SEA - 6} L760,{SEA} Z" fill="#c98a9a"/>
  <rect id="s1-sea" x="-60" y="{SEA}" width="{W + 120}" height="{H - SEA + 300}" fill="url(#sea)"/>
  <g id="glint">{glint}</g>
  <g id="s1-w1">{band(11, 340, 3, 38, '#cf8890')}</g>
  <path id="s1-b3" d="{bluff(3, -40, 250, 228, 372, SEA + 6)}" fill="url(#clay)" opacity=".9"/>
  <g id="s1-b2">
    <path d="{bluff(5, -40, 225, 252, 330, 362)}" fill="url(#clay2)"/>
    {gullies(7, 225, 252, 330, 362, 16, '#5a2f4f', .45)}
    <g id="lh1">{lighthouse(140, 253, 1.05, '#3d2440', '#2a1631', '#f2c28a', 'lamp1', 'url(#clay2)')}</g>
  </g>
  <path id="slump1" d="M212,251 L232,252 L246,276 L240,298 L226,292 L214,270 Z" fill="#b86f80"/>
  <g id="s1-w2">{band(13, 392, 5, 30, '#a85f7c')}</g>
  <path id="s1-b1" d="{bluff(9, -60, 120, 322, 230, 450)}" fill="url(#clay3)"/>
  <g id="s1-w3">{band(17, 446, 6, 26, '#5e3a62')}</g>
  <g id="gulls1" opacity="0">{gulls(21, 7, 300, 460, 205, 245, '#2a1631')}</g>
</g>"""

    # ---------- SCENE 2: dusk range rises ----------
    s2 = f"""
<g id="scene2">
  <g id="gulls2" opacity="0">{gulls(31, 16, 430, 600, 160, 260, '#112129', 1.2)}</g>
  <path id="s2-5" d="{bluff(41, -60, 70, 270, 160, 380)}" fill="url(#dusk)"/>
  <g id="s2-4">{band(43, 360, 8, 44, 'url(#dusk)')}</g>
  <g id="s2-3">{band(45, 398, 10, 36, 'url(#dusk)', phase=1.3)}</g>
  <g id="s2-2">{band(47, 432, 9, 30, '#2b2850', phase=2.1)}</g>
  <g id="s2-1">{band(49, 466, 7, 24, '#1d1d3a', phase=0.4)}</g>
</g>"""

    # ---------- SCENE 3: night ----------
    s3 = f"""
<g id="scene3" style="visibility:hidden">
  <g id="bg2"><rect y="-59.8" width="750" height="612.4" transform="translate(750 492.8) rotate(180)" fill="url(#bg2-grad)"/></g>
  <g id="fstar"><line x1="0" y1="0" x2="130" y2="-66" stroke="url(#fstar-tail)" stroke-width="2.2" stroke-linecap="round"/><circle r="3" fill="#fff"/></g>
  <g id="stars" fill="#fff" opacity="0">{stars(57, 90)}</g>
  <g id="night" transform="translate(0,-110)">
    <rect id="n-sea" x="-60" y="{SEA + 110}" width="{W + 120}" height="400" fill="url(#nsea)"/>
    <g id="n-moon" opacity=".55">{''.join(f'<rect x="{520 + random.Random(90 + i).uniform(-30, 30):.0f}" y="{SEA + 118 + i * 8}" width="{34 - i * 3}" height="1.4" fill="#ece8f5"/>' for i in range(7))}</g>
    <g id="n-3">{band(61, SEA + 150, 6, 40, '#2b2850')}</g>
    <g id="n-2">
      <path d="{bluff(63, -60, 215, SEA + 40, 320, SEA + 170, jag=5, bottom=H + 500)}" fill="#1a1733"/>
      <g id="lighthouse-night">
        <polygon id="beamL" points="170,{SEA + 41 - 57} 630,{SEA + 41 - 100} 630,{SEA + 41 - 14}" fill="url(#beam)" opacity="0"/>
        <circle cx="170" cy="{SEA + 41 - 57.5}" r="22" fill="url(#lamp)" id="lampGlow"/>
        {lighthouse(170, SEA + 41, 1.05, '#0e0a1a', '#0e0a1a', '#ffe9a8', 'lamp3', '#1a1733')}
      </g>
    </g>
    <g id="n-1">{band(65, SEA + 200, 8, 28, '#120e22', phase=1.0)}</g>
  </g>
</g>"""

    sky = '<rect id="bg" width="750" height="500" opacity="0.85" fill="url(#bg_grad)"/>'
    svg = (f'<svg class="parallax" aria-hidden="true" focusable="false" viewBox="0 0 {W} {H}" '
           f'preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg">{defs}{sky}{s1}{s2}{s3}</svg>')
    return svg


if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parent.parent
    html = (root / "Var1" / "index.html").read_text()
    svg = build()
    new = re.sub(r"<!--SCENE-->.*?<!--/SCENE-->", lambda m: f"<!--SCENE-->{svg}<!--/SCENE-->", html, flags=re.S)
    (root / "Var1" / "index.html").write_text(new)
    print("scene bytes:", len(svg))
