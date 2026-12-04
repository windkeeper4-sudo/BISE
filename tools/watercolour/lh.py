"""Paint Var1's two lighthouse silhouettes in watercolour (same recipe as the landforms) and swap them
into the scene, keeping the lamp windows, glow and beam as vector on top.
usage: python3 -I lh.py <index.html> <art dir>"""
import os, re, sys
import numpy as np
from PIL import Image
SK = '/root/.claude/skills/synced/15381724-1bc1-4133-b639-1c699616b808_cde9daea-d78e-4481-84f4-0e732159a2e8/code-drawing'
sys.path.insert(0, os.path.join(SK, 'lib'))
from watercolor import Watercolor, hexc   # noqa: E402

HTML, ART = sys.argv[1], sys.argv[2]
WASH = {'#3d2440': '#52284e', '#2a1631': '#331b3a', '#0e0a1a': '#16122a', '#1a1733': '#221e40'}
S = 7.0                                   # px per viewBox unit: small subject, so paint it finer
html = open(HTML, encoding='utf-8').read()

def group(gid):
    i = html.index(f'<g id="{gid}"'); depth = 0
    for m in re.finditer(r'<g\b|</g>', html[i:]):
        depth += 1 if m.group(0) == '<g' else -1
        if depth == 0: return i, i + m.end()

def shapes(blk, keep):
    """filled silhouette pieces as (tag, polygon, colour); anything in keep stays vector"""
    out = []
    for m in re.finditer(r'<(path|rect)\b[^>]*/>', blk):
        tag = m.group(0)
        if any(f'id="{k}"' in tag for k in keep): continue
        fill = re.search(r'fill="(#[0-9a-fA-F]{6})"', tag)
        if not fill: continue
        if tag.startswith('<path'):
            pts = [(float(a), float(b)) for a, b in re.findall(r'[ML]\s*(-?[\d.]+),(-?[\d.]+)', tag)]
        else:
            g = lambda k: float(re.search(rf'\b{k}="([-\d.]+)"', tag).group(1))
            x, y, w, h = g('x'), g('y'), g('width'), g('height')
            pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        out.append((tag, pts, fill.group(1)))
    return out

def paint(name, parts, lit, seed):
    allp = [q for _, P, _ in parts for q in P]
    pad = 4
    x0, y0 = min(q[0] for q in allp) - pad, min(q[1] for q in allp) - pad
    x1, y1 = max(q[0] for q in allp) + pad, max(q[1] for q in allp) + pad
    W, H = int(round((x1 - x0) * S)), int(round((y1 - y0) * S))
    px = lambda P: [((x - x0) * S, (y - y0) * S) for x, y in P]
    p = Watercolor(W, H, seed=seed, paper_tone='#ffffff'); p.paper()
    alpha = np.zeros((H, W))
    # one wash per colour over the union of its pieces, so walls that touch don't get an inked seam
    cols = []
    for _, _, c in parts:
        if c not in cols: cols.append(c)
    masks = []
    for col in cols:
        m = np.zeros((H, W))
        for _, P, c in parts:
            if c == col: m = np.maximum(m, p.shape(px(P), soft=1.4, ragged=0.06))
        masks.append(m)
    for k, (col, m) in enumerate(zip(cols, masks)):
        later = np.max(masks[k + 1:], axis=0) if k + 1 < len(masks) else 0
        p.glaze(m * (1 - later), hexc(WASH.get(col, col)), strength=0.95, edge=0.22, gran=0.22, variation=0.22)
        alpha = np.maximum(alpha, m)
    # a second wash pooled low on the walls, soft at the top
    low = alpha * np.clip((p.YY - 0.45 * H) / (0.5 * H), 0, 1)
    p.glaze(p.soften(low, soft=10, ragged=0.3), hexc(WASH.get(parts[0][2], parts[0][2])) * 0.8, strength=0.3, edge=0.15, gran=0.3)
    # light from the sun (or the moon) catches the right-hand side of each wall
    if lit:
        side = alpha * np.clip((p.XX / W - 0.35) / 0.65, 0, 1) * np.clip(1 - p.YY / H, 0.3, 1)
        p.lift(p.soften(side, soft=8, ragged=0.4), lit)
    a = np.clip(alpha * 1.15, 0, 1)
    rgb = np.clip(p.img, 0, 1)
    rgb = np.where(a[..., None] > 0.02, np.clip(1 - (1 - rgb) / np.maximum(a, 0.05)[..., None], 0, 1), rgb)
    Image.fromarray((np.dstack([rgb, a]) * 255).astype(np.uint8), 'RGBA').save(f'{ART}/{name}.webp', quality=88, method=6)
    print(name, W, H, os.path.getsize(f'{ART}/{name}.webp') // 1024, 'KB')
    return f'<image class="wc-lh" href="art/{name}.webp" x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" preserveAspectRatio="none"/>'

for gid, name, keep, lit, seed in [('lh1', 'lh-dusk', ['lamp1'], 0.18, 21),
                                   ('lighthouse-night', 'lh-night', ['lamp3'], 0.10, 23)]:
    a, b = group(gid); blk = html[a:b]
    parts = shapes(blk, keep)
    img = paint(name, parts, lit, seed)
    new = blk
    for i, (tag, _, _) in enumerate(parts):
        new = new.replace(tag, img if i == 0 else '', 1)
    html = html[:a] + new + html[b:]
open(HTML, 'w', encoding='utf-8').write(html)
