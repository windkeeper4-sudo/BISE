"""Var3 watercolour: the ridgeline strata (desktop + phone), the dark ground under them, and the lighthouse.
usage: python3 -I v3paint.py <Var3 dir>   -> writes <Var3>/art/*.webp"""
import colorsys, os, re, sys
import numpy as np
from PIL import Image
SK = '/root/.claude/skills/synced/15381724-1bc1-4133-b639-1c699616b808_cde9daea-d78e-4481-84f4-0e732159a2e8/code-drawing'
sys.path.insert(0, os.path.join(SK, 'lib')); sys.path.insert(0, os.path.join(SK, 'scripts'))
from watercolor import Watercolor, hexc            # noqa: E402
from core import noise2d, blur                     # noqa: E402
from match_palette import srgb_to_lab, lab_to_srgb, hex_to_rgb, rgb_to_hex   # noqa: E402

V3 = sys.argv[1]; ART = os.path.join(V3, 'art'); os.makedirs(ART, exist_ok=True)


def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h / 360, l / 100, s / 100)
    return '#%02x%02x%02x' % tuple(round(c * 255) for c in (r, g, b))


def deeper(hexcol, dl=9, dc=1.15):
    lab = srgb_to_lab(hex_to_rgb(hexcol)); lab[0] -= dl; lab[1:] *= dc
    return rgb_to_hex(lab_to_srgb(lab))


def path_pts(d, step=6.0):
    """absolute M / L / C / Z path -> list of polygons (one per subpath)"""
    toks = re.findall(r'[MLCZ]|-?[\d.]+', d.replace(',', ' '))
    polys, cur, i, cmd = [], [], 0, None
    while i < len(toks):
        t = toks[i]
        if t in 'MLCZ':
            cmd = t; i += 1
            if t == 'Z':
                if cur: polys.append(cur); cur = []
            continue
        if cmd == 'M':
            if cur: polys.append(cur)
            cur = [(float(toks[i]), float(toks[i + 1]))]; i += 2; cmd = 'L'
        elif cmd == 'L':
            cur.append((float(toks[i]), float(toks[i + 1]))); i += 2
        elif cmd == 'C':
            p0 = np.array(cur[-1]); c = [np.array((float(toks[i + 2 * k]), float(toks[i + 2 * k + 1]))) for k in range(3)]
            n = max(2, int(np.hypot(*(c[2] - p0)) / step))
            for t_ in np.linspace(0, 1, n + 1)[1:]:
                q = (1 - t_) ** 3 * p0 + 3 * (1 - t_) ** 2 * t_ * c[0] + 3 * (1 - t_) * t_ ** 2 * c[1] + t_ ** 3 * c[2]
                cur.append((float(q[0]), float(q[1])))
            i += 6
    if cur: polys.append(cur)
    return polys


def ridge_d(base, amp, s0):
    """the same path app.js draws for data-ridge="base,amp,s0" """
    seed = s0 * 7919 % 2147483647 or 1
    def rnd():
        nonlocal seed; seed = seed * 16807 % 2147483647; return seed / 2147483647
    d = f'M0 400 L0 {base}'; px, py = 0.0, float(base); x = 55.4
    while x <= 1441:
        y = base + (rnd() - .5) * amp; mx = px + 27.7
        d += f' C{mx:.1f} {py:.1f} {mx:.1f} {y:.1f} {x:.1f} {y:.1f}'; px, py = x, y; x += 55.4
    return d + ' L1440 400 Z'


def save(p, alpha, name, q=84):
    a = np.clip(alpha * 1.15, 0, 1); rgb = np.clip(p.img, 0, 1)
    rgb = np.where(a[..., None] > 0.02, np.clip(1 - (1 - rgb) / np.maximum(a, 0.05)[..., None], 0, 1), rgb)
    Image.fromarray((np.dstack([rgb, a]) * 255).astype(np.uint8), 'RGBA').save(f'{ART}/{name}.webp', quality=q, method=6)
    print(name, p.W, p.H, os.path.getsize(f'{ART}/{name}.webp') // 1024, 'KB')


def stratum(name, d, col, seed, dark=False, S=1.25, SY=None):
    SY = SY or S
    """one ridge layer over the full 1440 x 400 box, so the image drops straight into its viewBox"""
    W, H = int(1440 * S), int(400 * SY)
    p = Watercolor(W, H, seed=seed, paper_tone='#ffffff'); p.paper()
    polys = [[(x, 460.0 if y >= 399.5 else y) for x, y in path_pts(d)[0]]]   # run off the bottom: no soft edge there
    polys = [[(-30.0 if x <= 0.5 else 1470.0 if x >= 1439.5 else x, y) for x, y in polys[0]]]
    m = p.shape([(x * S, y * SY) for x, y in polys[0]], soft=1.6, ragged=0.14)
    top = min(y for _, y in polys[0]) * SY
    ct, cb = hexc(col), hexc(deeper(col, 6 if dark else 10))
    # first wash, drifting a shade deeper toward the bottom, pigment pooled along the ridge line
    t = np.clip((p.YY - top) / max(1, H - top), 0, 1)
    t = np.clip(t + (p.noise(220, 4) - .5) * .2, 0, 1)[..., None]
    colr = ct[None, None] * (1 - t) + cb[None, None] * t
    dd = m * (1 - .2 + .2 * noise2d(H, W, 110, 4, seed))
    ring = np.clip(m - blur(m, 6), 0, None)
    dd = dd + (.35 if dark else .9) * 2.2 * ring * (m > .2)
    dd = dd * (1 + (.12 if dark else .32) * (p.tooth - .5) * 2.2)
    p.img *= (1 - np.clip(dd, 0, 1.3)[..., None] * (1 - colr))
    # a second, thinner glaze just under the ridge: the next band of sediment, soft below
    edge_y = np.argmax(m > .5, axis=0).astype(float)[None, :]
    band = m * np.clip(1 - np.abs(p.YY - edge_y - 22 * SY) / (16 * SY), 0, 1)
    p.glaze(p.soften(band, soft=10, ragged=.4), cb, strength=.28 if dark else .4, edge=.25, gran=.3)
    save(p, m, name, 80 if dark else 84)


html = open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(V3, 'index.html'), encoding='utf-8').read()
FILLS = [hsl(46, 83, 86), hsl(27, 98, 84), hsl(6, 82, 79), hsl(345, 88, 90), hsl(274, 27, 88), hsl(199, 34, 62)]
seen = {}
GROUND = sys.argv[2] if len(sys.argv) > 2 else '#0e0716'
for k, (b, a, s) in enumerate(re.findall(r'data-ridge="(\d+),(\d+),(\d+)"', html)):
    i = k % 6
    ph = k >= 6                       # the phone cover's strata sit in a ~426 x 270 box, not a wide strip
    stratum(f'ridge-{b}-{a}-{s}', ridge_d(int(b), int(a), int(s)), FILLS[i], 40 + k, S=.7 if ph else 1.25, SY=1.6 if ph else None)
# the dark ground: hero layer 6 and the phone cover's ground
g6 = re.search(r'parallax__layer__6">\s*<svg[^>]*><path d="([^"]+)"', html).group(1)
gp = re.search(r'class="ph-ground"[^>]*><path d="([^"]+)"', html).group(1)
stratum('ground-hero', g6, GROUND, 61, dark=True)
stratum('ground-ph', gp, GROUND, 62, dark=True, S=.7, SY=1.6)

# the lighthouse symbol (viewBox 0 0 100 300): warm rim, dark body, red bands; the lamp glass stays vector
tower = re.search(r'<path id="tower" d="([^"]+)"', html).group(1)
bands = re.search(r'class="lh__band" d="([^"]+)"', html).group(1)
S = 5.0; W, H = int(100 * S), int(300 * S)
p = Watercolor(W, H, seed=71, paper_tone='#ffffff'); p.paper()
def mask(polys, dx=0, dy=0):
    m = np.zeros((H, W))
    for P in polys: m = np.maximum(m, p.shape([((x + dx) * S, (y + dy) * S) for x, y in P], soft=1.3, ragged=.05))
    return m
mt = mask(path_pts(tower)); mr = mask(path_pts(tower), 1.6, -.6); mb = mask(path_pts(bands))
rim = mr * (1 - mt)
p.glaze(rim, hexc(hsl(27, 78, 66)), strength=1.0, edge=.3, gran=.25, variation=.2)
p.glaze(mt * (1 - mb), hexc('#3a3440'), strength=.95, edge=.35, gran=.3, variation=.2)
p.glaze(mb, hexc(hsl(6, 70, 72)), strength=1.0, edge=.4, gran=.3, variation=.2)
low = mt * np.clip((p.YY - .5 * H) / (.5 * H), 0, 1)
p.glaze(p.soften(low, soft=14, ragged=.3), hexc('#2f2b33') * .8, strength=.3, edge=.1, gran=.3)
side = mt * np.clip((p.XX / W - .45) / .3, 0, 1)
p.lift(p.soften(side, soft=8, ragged=.4), .14)
save(p, np.maximum(mt, mr), 'lighthouse', 88)

# the cover strip under the hero ridges: a slice of the painted ground, so the two read as one wash
g = Image.open(f'{ART}/ground-hero.webp').convert('RGBA')
bg = Image.new('RGBA', g.size, (47, 43, 51, 255)); bg.alpha_composite(g)
# mirrored, so its top row is the painting's bottom row and the two meet without a seam; the ground is only
# ~30 units tall, so take its bottom 24 rows (below the pooled top edge) and mirror them back and forth to fill the strip
base = bg.crop((0, g.height - 24, g.width, g.height))
# past the cliff tip the ground thins out: carry the painted texture on from just left of it, so the strip
# runs straight under the blue like the original dark band instead of mirroring the tip into a notch
solid = (np.array(g)[-24:, :, 3] > 250).all(0); x0 = int(np.argmin(solid)) if not solid.all() else g.width
if x0 < g.width:
    fill = base.crop((x0 - (g.width - x0), 0, x0, 24)); base.paste(fill, (x0, 0))
flip = base.transpose(Image.FLIP_TOP_BOTTOM)
strip = Image.new('RGBA', (g.width, 24 * 3)); strip.paste(flip, (0, 0)); strip.paste(base, (0, 24)); strip.paste(flip, (0, 48))
strip.convert('RGB').save(f'{ART}/ground-cover.webp', quality=82)

# the headland rock at the close (viewBox 0 0 600 200): a warm rim offset up-right, the dark rock over it
rock = re.search(r'<path id="rock" d="([^"]+)"', html).group(1)
S = 3.0; W, H = int(600 * S), int(200 * S)
p = Watercolor(W, H, seed=81, paper_tone='#ffffff'); p.paper()
def run_off(P, dx=0, dy=0):     # the rock's left and bottom edges run off the box: no soft edge there
    return [((-20.0 if x <= 0.5 else 620.0 if x >= 599.5 else x + dx) * S, (240.0 if y >= 199.5 else y + dy) * S) for x, y in P]
rp = path_pts(rock)[0]
mk = p.shape(run_off(rp), soft=1.6, ragged=.12); mr = p.shape(run_off(rp, 3, -1.5), soft=1.6, ragged=.12)
p.glaze(mr * (1 - mk), hexc(hsl(27, 78, 66)), strength=1.0, edge=.4, gran=.3, variation=.2)
p.glaze(mk, hexc(GROUND), strength=.95, edge=.3, gran=.14, variation=.14)
edge_y = np.argmax(mk > .5, axis=0).astype(float)[None, :]
band = mk * np.clip(1 - np.abs(p.YY - edge_y - 14 * S) / (10 * S), 0, 1)
p.glaze(p.soften(band, soft=8, ragged=.4), hexc('#3a3346'), strength=.25, edge=.2, gran=.3)
save(p, np.maximum(mk, mr), 'rock', 82)
