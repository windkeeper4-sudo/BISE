"""Phone crops of the Chapter 1-2 diagrams, for any variant's palette (same crops as phone_v3.py).
Labels are dropped from the drawing (they'd be ~5 px on a phone); the screens carry them as a key instead."""
import re
import diagrams as D


def strip_text(svg):
    return re.sub(r'<text [^>]*>.*?</text>', '', svg)


def crop(svg, vb):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{vb}"', svg, count=1)


def strata_ph(P, cid='phs'):
    s = strip_text(D.strata(P, cid=cid))
    s = re.sub(r'<rect x="14" y="110" width="330" height="90"[^>]*/>', '', s)
    s = re.sub(r'<path d="M790,[^"]*"[^>]*/>', '', s)
    return crop(s, '360 60 740 360')


def forces_ph(P):
    s = strip_text(D.forces(P))
    pts = re.findall(r'<circle cx="(\d+)" cy="(\d+)" r="17" fill="([^"]+)"/>', s)
    s = re.sub(r'<circle cx="\d+" cy="\d+" r="17"[^>]*/>', '', s)
    badges = ''.join(f'<circle cx="{x}" cy="{y}" r="34" fill="{c}"/><text x="{x}" y="{int(y) + 12}" font-family="{P["mono"]}" font-size="34" font-weight="700" fill="{P["bgOn"]}" text-anchor="middle">{i}</text>'
                     for i, (x, y, c) in enumerate(pts, 1))
    s = s.replace('</svg>', badges + '</svg>')
    return crop(s, '280 10 820 430')


def height_ph(P):
    s = D.height(P)
    s = re.sub(r'<text [^>]*>(the light|ground at the base|FEET ABOVE MEAN SEA LEVEL|SEA LEVEL)</text>', '', s)
    s = re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{round(int(m.group(1)) * 1.45)}"', s)
    return crop(s, '30 20 570 420')
