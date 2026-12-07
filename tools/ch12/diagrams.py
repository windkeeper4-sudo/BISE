"""Illustrative diagrams for Chapters 1 and 2, drawn as inline SVG in each variant's palette.

p = dict(bg, sand, sandDot, till, tillDot, sea, water, ink, muted, accent, accent2, font, mono, lab)
All labels are facts from the chapter text; the drawings are illustrative, not to scale unless they say so.
"""


def _txt(x, y, s, p, size=15, weight=600, fill=None, anchor='start', mono=False):
    fam = p['mono'] if mono else p['font']
    ls = ' letter-spacing="1.2"' if mono else ''
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{fill or p["ink"]}" text-anchor="{anchor}"{ls}>{s}</text>'


def _dots(x0, y0, x1, y1, step, r, col, clip):
    out = []
    import random
    rnd = random.Random(7)
    y = y0
    while y < y1:
        x = x0 + rnd.random() * step
        while x < x1:
            out.append(f'<circle cx="{x:.1f}" cy="{y + rnd.random() * 4:.1f}" r="{r * (0.6 + rnd.random() * 0.8):.1f}" fill="{col}"/>')
            x += step * (0.7 + rnd.random() * 0.6)
        y += step * 0.6
    return f'<g clip-path="url(#{clip})">' + ''.join(out) + '</g>'


def strata(p, w=1100, h=420, cid='s'):
    """Cross-section of the bluff: loose sand and gravel over packed till; water runs along the contact and breaks out as springs."""
    face = f'M0,90 L640,90 C680,92 700,120 712,170 L742,250 C752,290 770,330 800,350 L{w},350 L{w},{h} L0,{h} Z'
    contact = 228
    s = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Illustrative cross-section of the bluff: an upper layer of coarser, more permeable sand and gravel over a lower layer of compacted basal till. Water seeps sideways along the layers and breaks out of the bluff face as springs." xmlns="http://www.w3.org/2000/svg">',
         f'<defs><clipPath id="{cid}u"><path d="{face}"/><rect x="0" y="0" width="{w}" height="{contact}"/></clipPath>'
         f'<clipPath id="{cid}up"><path d="{face}"/></clipPath>'
         f'<clipPath id="{cid}lo"><rect x="0" y="{contact}" width="{w}" height="{h}"/></clipPath></defs>',
         f'<rect width="{w}" height="{h}" fill="{p["bg"]}"/>',
         # sea and beach
         f'<rect x="700" y="372" width="{w - 700}" height="{h - 372}" fill="{p["sea"]}"/>',
         f'<path d="M760,350 L{w},350 L{w},372 L700,372 Z" fill="{p["sand"]}" opacity=".7"/>',
         # layers
         f'<g clip-path="url(#{cid}up)"><rect x="0" y="0" width="{w}" height="{contact}" fill="{p["sand"]}"/><rect x="0" y="{contact}" width="{w}" height="{h}" fill="{p["till"]}"/></g>',
         f'<g clip-path="url(#{cid}up)">' + _dots(0, 96, 760, contact - 4, 15, 2.2, p['sandDot'], cid + 'u').replace(f'clip-path="url(#{cid}u)"', '') + '</g>',
         f'<g clip-path="url(#{cid}up)"><g clip-path="url(#{cid}lo)">' + ''.join(
             f'<path d="M0,{y} C200,{y - 4} 420,{y + 5} 760,{y}" stroke="{p["tillDot"]}" stroke-width="1.4" fill="none" opacity=".55"/>' for y in range(contact + 22, h, 26)) + '</g></g>',
         f'<path d="M0,{contact} C220,{contact - 3} 480,{contact + 4} 730,{contact}" stroke="{p["ink"]}" stroke-width="1.6" stroke-dasharray="5 5" fill="none" opacity=".55"/>',
         f'<path d="{face}" fill="none" stroke="{p["ink"]}" stroke-width="2"/>',
         # grass line on top
         f'<path d="M0,90 L640,90" stroke="{p["accent2"]}" stroke-width="6"/>',
         ]
    # water: rain soaking down, then sideways along the contact, out as springs
    for x in (430, 530, 620):
        s.append(f'<path d="M{x},104 L{x},{contact - 16}" stroke="{p["water"]}" stroke-width="2.4" stroke-dasharray="3 7" stroke-linecap="round" fill="none"/>')
    for i, y in enumerate((contact - 12, contact - 26)):
        s.append(f'<path d="M{70 + i * 40},{y} L708,{y}" stroke="{p["water"]}" stroke-width="3" stroke-dasharray="14 9" stroke-linecap="round" fill="none"/>')
    s.append(f'<path d="M700,{contact - 34} l16,14 l-16,14" stroke="{p["water"]}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    # springs at the face
    for k, (x, y) in enumerate(((728, contact - 18), (736, contact + 2), (744, contact + 22))):
        s.append(f'<path d="M{x},{y} q14,4 18,22" stroke="{p["water"]}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    # labels
    s.append(_txt(24, 58, 'TOP OF THE BLUFF', p, 13, 500, p['muted'], mono=True))
    s.append(f'<rect x="14" y="110" width="330" height="90" rx="6" fill="{p["sand"]}" opacity=".9"/>')
    s.append(_txt(24, 132, 'Upper layer', p, 20, 700))
    s.append(_txt(24, 154, 'coarser sand and gravel, more permeable', p, 15, 400))
    s.append(_txt(24, 300, 'Lower layer', p, 20, 700, p['lab']))
    s.append(_txt(24, 322, 'compacted basal till or fine-grained deposits', p, 15, 400, p['lab']))
    s.append(f'<path d="M790,{contact - 4} L860,{contact - 40}" stroke="{p["onbg"]}" stroke-width="1.2"/>')
    s.append(_txt(868, contact - 52, 'Springs break out', p, 17, 700, p['onbg']))
    s.append(_txt(868, contact - 32, 'where the layers meet the face', p, 14, 400, p['onbg']))
    s.append(_txt(24, contact - 42, 'water seeps sideways along the layers →', p, 14, 700, p['water']))
    s.append(_txt(w - 24, 400, 'ATLANTIC', p, 12, 500, p.get('seaLab', p['bg']), 'end', mono=True))
    s.append('</svg>')
    return ''.join(s)


def height(p, w=600, h=440):
    """Heights above mean sea level, drawn to scale: ground 157 ft, light 214 ft."""
    top, base = 40, h - 50
    k = (base - top) / 220.0
    yg, yl = base - 157 * k, base - 214 * k
    s = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Drawn to scale: the ground at the base of the lighthouse is about 157 feet above mean sea level, and the light about 214 feet." xmlns="http://www.w3.org/2000/svg">',
         f'<rect width="{w}" height="{h}" fill="{p["bg"]}"/>',
         f'<path d="M150,{yg} L330,{yg} C350,{yg + 30} 372,{base - 60} 400,{base} L150,{base} Z" fill="{p["sand"]}"/>',
         f'<path d="M150,{yg} L330,{yg} C350,{yg + 30} 372,{base - 60} 400,{base}" fill="none" stroke="{p["ink"]}" stroke-width="2"/>',
         f'<rect x="400" y="{base}" width="{w - 400}" height="{h - base}" fill="{p["sea"]}"/>',
         f'<rect x="150" y="{base}" width="250" height="{h - base}" fill="{p["till"]}"/>',
         # lighthouse
         f'<path d="M222,{yg} L228,{yl + 16} L246,{yl + 16} L252,{yg} Z" fill="{p["onbg"]}"/>',
         f'<rect x="226" y="{yl + 4}" width="22" height="12" fill="{p["accent"]}"/>',
         f'<path d="M224,{yl + 4} L237,{yl - 8} L250,{yl + 4} Z" fill="{p["onbg"]}"/>',
         ]
    for v in (0, 50, 100, 150, 200):
        y = base - v * k
        s.append(f'<path d="M86,{y} L100,{y}" stroke="{p["muted"]}" stroke-width="1.4"/>')
        s.append(_txt(80, y + 5, f'{v}', p, 13, 500, p['muted'], 'end', mono=True))
    s.append(f'<path d="M100,{base} L100,{top - 10}" stroke="{p["muted"]}" stroke-width="1.4"/>')
    s.append(_txt(24, top - 18, 'FEET ABOVE MEAN SEA LEVEL', p, 11, 500, p['muted'], mono=True))
    for y, a, b, col in ((yl + 10, '214 ft', 'the light', p['accent']), (yg, '157 ft', 'ground at the base', p['onbg'])):
        s.append(f'<path d="M262,{y} L{w - 112},{y}" stroke="{col}" stroke-width="1.4" stroke-dasharray="4 4"/>')
        s.append(_txt(w - 104, y - 2, a, p, 22, 700, col))
        s.append(_txt(w - 104, y + 18, b, p, 13, 400, p['onbg']))
    s.append(_txt(w - 20, h - 18, 'SEA LEVEL', p, 11, 500, p.get('seaLab', p['bg']), 'end', mono=True))
    s.append('</svg>')
    return ''.join(s)


def forces(p, w=1100, h=440):
    """Where each of the four forces works: 1 rain on the face, 2 runoff over the edge, 3 seepage from the layers, 4 waves at the base."""
    face = 'M0,110 L560,110 C600,112 624,150 640,200 L676,290 C690,330 716,356 760,368 L800,372 L800,440 L0,440 Z'
    contact = 248
    s = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Illustrative cross-section showing where the four erosion forces work: rain on the bare face, runoff spilling over the top edge, seepage breaking out where the layers meet the face, and waves at the base." xmlns="http://www.w3.org/2000/svg">',
         f'<defs><clipPath id="fc"><path d="{face}"/></clipPath></defs>',
         f'<rect width="{w}" height="{h}" fill="{p["bg"]}"/>',
         f'<rect x="690" y="384" width="{w - 690}" height="{h - 384}" fill="{p["sea"]}"/>',
         f'<g clip-path="url(#fc)"><rect width="{w}" height="{contact}" fill="{p["sand"]}"/><rect y="{contact}" width="{w}" height="{h}" fill="{p["till"]}"/></g>',
         f'<path d="{face}" fill="none" stroke="{p["ink"]}" stroke-width="2"/>',
         f'<path d="M0,110 L560,110" stroke="{p["accent2"]}" stroke-width="6"/>',
         ]
    # 1 rain on the face
    for i in range(9):
        x = 610 + i * 22
        s.append(f'<path d="M{x},{20 + (i % 3) * 14} l-12,40" stroke="{p["water"]}" stroke-width="2.4" stroke-linecap="round"/>')
    # 2 runoff across the top and over the edge
    s.append(f'<path d="M300,104 C420,100 520,102 566,112 C592,118 606,140 612,168" stroke="{p["water"]}" stroke-width="3.4" fill="none" stroke-dasharray="16 8" stroke-linecap="round"/>')
    # 3 seepage along the contact
    s.append(f'<path d="M120,{contact - 12} L652,{contact - 12}" stroke="{p["water"]}" stroke-width="3" stroke-dasharray="12 9" stroke-linecap="round"/>')
    s.append(f'<path d="M662,{contact - 10} q14,6 16,24" stroke="{p["water"]}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    # 4 waves at the base
    for i in range(3):
        y = 392 + i * 14
        s.append(f'<path d="M{1060 - i * 20},{y} C1000,{y - 8} 940,{y + 8} 880,{y} C840,{y - 6} 800,{y + 6} 770,{y - 2}" stroke="{p["bg"]}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity="{.9 - i * .2}"/>')
    def badge(x, y, n, lx, ly, title, sub, anchor='start', col=None):
        col = col or p['onbg']
        o = [f'<circle cx="{x}" cy="{y}" r="17" fill="{p["accent"]}"/>', _txt(x, y + 6, str(n), p, 17, 800, p['bgOn'], 'middle'),
             _txt(lx, ly, title, p, 18, 700, col, anchor=anchor), _txt(lx, ly + 20, sub, p, 14, 400, col, anchor=anchor)]
        return ''.join(o)
    s.append(badge(700, 150, 1, 730, 146, 'Rain', 'hits the bare face'))
    s.append(badge(500, 76, 2, 300, 50, 'Runoff', 'pours over the edge'))
    s.append(badge(360, contact - 12, 3, 120, contact + 40, 'Seepage', 'springs burst from the cliff', col=p['lab']))
    s.append(badge(860, 362, 4, 890, 330, 'Waves', 'eat the base'))
    s.append(_txt(24, 70, 'TOP OF THE BLUFF', p, 12, 500, p['muted'], mono=True))
    s.append('</svg>')
    return ''.join(s)
