"""Paint layers of an inline SVG scene (e.g. a GSAP parallax hero) in watercolour, each cut to its own
vector outline, as transparent WebPs that drop back into the same <g id> so the animation keeps working.

usage: python3 -I paint_svg_layers.py <page.html|scene.svg> <out dir> --ids s1-b1,s1-b2,s1-b3
                                      [--palette palette.json] [--layers layers.json]
  colours: read from each layer's own fill (gradient stops or solid colour) unless --layers gives them;
           --palette (from match_palette.py extract) snaps every colour to the nearest palette colour
  layers.json: {"<id>": ["#top", "#bottom", gradient_y0, gradient_y1, seed], ...} (viewBox units)
Writes <id>.webp per layer plus placement.json (x, y, w, h in viewBox units) for swap_svg_layers.py.
Stroked, unfilled paths inside a layer group are redrawn as fine wet lines (gullies, cracks);
filled paths in #3d2440 / #2a1631 (silhouettes) are left for the vector and kept by swap_svg_layers.py.
"""
import json, os, re, sys
import numpy as np
from PIL import Image

import argparse
ap = argparse.ArgumentParser(); ap.add_argument('html'); ap.add_argument('out')
ap.add_argument('--ids', required=True); ap.add_argument('--palette'); ap.add_argument('--layers')
ARGS = ap.parse_args(); HTML, OUT = ARGS.html, ARGS.out
SK = '/root/.claude/skills/synced/15381724-1bc1-4133-b639-1c699616b808_cde9daea-d78e-4481-84f4-0e732159a2e8/code-drawing'
LIB = os.path.join(SK, 'lib'); sys.path.insert(0, os.path.join(SK, 'scripts'))
sys.path.insert(0, LIB)
from watercolor import Watercolor, hexc          # noqa: E402
from core import noise2d, blur                   # noqa: E402

S = 2.4                        # px per viewBox unit (750 wide -> 1800 px at full width)
os.makedirs(OUT, exist_ok=True)
html = open(HTML, encoding='utf-8').read()


def pts_of(d):
    return [(float(a), float(b)) for a, b in re.findall(r'[ML]\s*(-?[\d.]+),(-?[\d.]+)', d)]


def layer_paths(id_):
    i = html.find(f'id="{id_}"')
    start = html.rfind('<', 0, i)
    if html.startswith('<path', start):
        return [re.search(r'\bd="([^"]+)"', html[start:html.find('>', start)]).group(1)], []
    end = html.find('</g>', start)
    blk = html[start:end]
    ds = re.findall(r'<path[^>]*\bd="([^"]+)"[^>]*>', blk)
    return ds, blk


def colour_glaze(p, mask, ctop, cbot, y0, y1, strength=1.0, edge=0.55, gran=0.4, variation=0.22, bloom=0):
    """Watercolor.glaze, but the pigment colour drifts from ctop to cbot down the layer."""
    t = np.clip((p.YY - y0) / max(1.0, y1 - y0), 0, 1)
    t = np.clip(t + (p.noise(200, 4) - 0.5) * 0.18, 0, 1)[..., None]
    col = ctop[None, None, :] * (1 - t) + cbot[None, None, :] * t
    seed = p._seed()
    d = mask * (1 - variation + variation * noise2d(p.H, p.W, 90, 4, seed))
    ring = np.clip(mask - blur(mask, 5), 0, None)
    d = d + edge * 2.2 * ring * (mask > 0.2)
    d = d * (1 + gran * (p.tooth - 0.5) * 2.2)
    for _ in range(bloom):
        ys, xs = np.nonzero(mask > 0.7)
        k = int(p.rng.integers(len(xs))); cx, cy = xs[k], ys[k]
        r0 = p.rng.uniform(30, 80)
        dist = np.hypot(p.XX - cx, p.YY - cy) / (r0 * (0.8 + 0.4 * noise2d(p.H, p.W, 20, 3, seed + 7)))
        inner = np.clip(1 - dist, 0, 1); rim = np.exp(-((dist - 1) / 0.08) ** 2)
        d = d * (1 - 0.45 * inner * mask) + 0.3 * rim * mask
    d = np.clip(d * strength, 0, 1.3)
    p.img *= (1 - d[..., None] * (1 - col))


from match_palette import srgb_to_lab, lab_to_srgb, hex_to_rgb, rgb_to_hex   # noqa: E402


def layer_colours(lid):
    """(top, bottom, y0, y1) from the layer's own fill: a gradient's first/last stop, or a solid colour
    shaded darker toward the bottom."""
    i = html.find(f'id="{lid}"'); start = html.rfind('<', 0, i)
    tag = html[start:html.find('>', start)]
    if not tag.startswith('<path'):
        tag = re.search(r'<path[^>]*>', html[start:]).group(0)
    fill = re.search(r'\bfill="([^"]+)"', tag); fill = fill.group(1) if fill else '#888888'
    g = re.match(r'url\(#([\w-]+)\)', fill)
    if g:
        gi = html.find(f'id="{g.group(1)}"'); gs = html.rfind('<', 0, gi); ge = html.find('Gradient>', gs)
        gb = html[gs:ge]
        stops = re.findall(r'stop-color="([^"]+)"', gb)
        y1a = re.search(r'\by1="([-\d.]+)"', gb); y2a = re.search(r'\by2="([-\d.]+)"', gb)
        ys = [q[1] for q in pts_of(re.search(r'\bd="([^"]+)"', tag).group(1))]
        y0 = float(y1a.group(1)) if y1a and float(y1a.group(1)) > 1 else min(ys)
        y1 = float(y2a.group(1)) if y2a and float(y2a.group(1)) > 1 else max(ys)
        return stops[0], stops[-1], y0, y1
    ys = [q[1] for q in pts_of(re.search(r'\bd="([^"]+)"', tag).group(1))]
    lab = srgb_to_lab(hex_to_rgb(fill)); lab[0] -= 14
    return fill, rgb_to_hex(lab_to_srgb(lab)), min(ys), max(ys)


def snap(hexcol, pal):
    if not pal: return hexcol
    P = srgb_to_lab(np.array([hex_to_rgb(c['hex']) for c in pal['colours']]))
    j = int(np.argmin(((P - srgb_to_lab(hex_to_rgb(hexcol))) ** 2).sum(1)))
    return pal['colours'][j]['hex']


PAL = json.load(open(ARGS.palette)) if ARGS.palette else None
GIVEN = json.load(open(ARGS.layers)) if ARGS.layers else {}
LAYERS = {}
for n, lid in enumerate(i.strip() for i in ARGS.ids.split(',')):
    if lid in GIVEN: ct, cb, y0_, y1_, sd = GIVEN[lid]
    else: (ct, cb, y0_, y1_), sd = layer_colours(lid), 3 + n * 2
    LAYERS[lid] = (snap(ct, PAL), snap(cb, PAL), y0_, y1_, sd)
    print(lid, 'colours', LAYERS[lid][0], '->', LAYERS[lid][1])
placement = {}
for lid, (ct, cb, gy0, gy1, seed) in LAYERS.items():
    ds, blk = layer_paths(lid)
    body = pts_of(ds[0])
    extra_fill = []           # s1-b2: the little mound under the house is part of the ground
    gullies = []
    if blk:
        for d, tag in zip(ds, re.findall(r'<path[^>]*>', blk)):
            if d == ds[0]: continue
            if 'stroke=' in tag and 'fill="none"' in tag: gullies.append(pts_of(d))
            elif 'url(#' in tag: extra_fill.append(pts_of(d))
    allp = body + [q for e in extra_fill for q in e]
    xs, ys = [q[0] for q in allp], [q[1] for q in allp]
    pad = 6
    x0, y0, x1, y1 = min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad
    W, H = int(round((x1 - x0) * S)), int(round((y1 - y0) * S))
    to_px = lambda P: [((x - x0) * S, (y - y0) * S) for x, y in P]

    dark = float(np.mean(hexc(ct))) < 0.3          # dusk / night hills: quieter paint
    bluff = lid.startswith('s1-')
    p = Watercolor(W, H, seed=seed, paper_tone='#ffffff')
    p.paper()
    m = p.shape(to_px(body), soft=1.6, ragged=0.16)
    for e in extra_fill: m = np.maximum(m, p.shape(to_px(e), soft=1.6, ragged=0.16))
    gy0p, gy1p = (gy0 - y0) * S, (gy1 - y0) * S
    # 1 first wash in the layer's own colours, with one soft back-run on the bigger faces
    colour_glaze(p, m, hexc(ct), hexc(cb), gy0p, gy1p, strength=1.0, gran=0.12 if dark else 0.3, edge=0.3 if dark else 0.5,
                 variation=0.12 if dark else 0.2, bloom=0)
    # 2 a second, darker glaze pooled low in the face (wet-in-wet, soft top edge)
    low = m * np.clip((p.YY - (gy0p + 0.45 * (gy1p - gy0p))) / (0.4 * (gy1p - gy0p)), 0, 1)
    p.glaze(p.soften(low, soft=18, ragged=0.3), hexc(cb), strength=0.45, edge=0.2, gran=0.15 if dark else 0.35)
    # 3 sunset light: lift a little paint along the top of the face
    top = m * np.clip(1 - (p.YY - (min(ys) - y0) * S) / (40 * S), 0, 1)
    if not dark: p.lift(p.soften(top, soft=10, ragged=0.4), 0.22)
    # 4 strata: a few loose dry-brush bands across the face
    rng = np.random.default_rng(seed)
    face_top, face_bot = (min(ys) - y0) * S + 18 * S, (max(ys) - y0) * S - 30 * S
    for k in range(4 if bluff and (max(ys) - min(ys)) > 80 else 0):
        yy = face_top + (face_bot - face_top) * (k + 0.5) / 4 + rng.uniform(-6, 6) * S
        xa, xb = 0.05 * W, W * rng.uniform(0.55, 0.85)
        xsb = np.linspace(xa, xb, 30)
        pts = [(x, yy + 3 * S * np.sin(x / (60 * S) + k)) for x in xsb]
        p.stroke(pts, 3.2 * S, hexc(cb), strength=0.22, dry=0.6)
    # 5 gullies (s1-b2): the vector rills, redrawn as fine wet lines
    for g in gullies:
        p.stroke(to_px(g), 0.8 * S, hexc(cb) * 0.85, strength=0.16, dry=0.55, taper=(0.2, 0.4))
    # alpha = the painted shape; outside it stays clear so the sky and sea show through
    a = np.clip(m * 1.15, 0, 1)
    rgb = np.clip(p.img, 0, 1)
    # the paint was laid on white paper: take the paper out at the soft edges, so the edge is pigment
    # over the sky, not a pale halo
    rgb = np.clip(1 - (1 - rgb) / np.maximum(a, 0.05)[..., None], 0, 1) * (a[..., None] > 0.02) + rgb * (a[..., None] <= 0.02)
    rgba = np.dstack([rgb, a]) * 255
    Image.fromarray(rgba.astype(np.uint8), 'RGBA').save(f'{OUT}/{lid}.webp', quality=80 if dark else 86, method=6)
    placement[lid] = {'x': round(x0, 2), 'y': round(y0, 2), 'w': round(x1 - x0, 2), 'h': round(y1 - y0, 2), 'px': [W, H]}
    print(lid, W, H, os.path.getsize(f'{OUT}/{lid}.webp') // 1024, 'KB')
json.dump(placement, open(f'{OUT}/placement.json', 'w'), indent=1)
