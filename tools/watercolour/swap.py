"""Swap painted layers into Var1's scene, keeping ids and any nested groups (lighthouses)."""
import json, re, sys
html_path, place_path = sys.argv[1], sys.argv[2]
s = open(html_path, encoding='utf-8').read(); P = json.load(open(place_path))
def img(l):
    q = P[l]; return f'<image href="art/{l}.webp" x="{q["x"]}" y="{q["y"]}" width="{q["w"]}" height="{q["h"]}" preserveAspectRatio="none"/>'
for lid in P:
    m = re.search(r'<path id="%s"[^>]*/>' % re.escape(lid), s)
    if m:
        tag = m.group(0); op = re.search(r'\bopacity="([^"]+)"', tag)
        s = s.replace(tag, f'<g id="{lid}"' + (f' opacity="{op.group(1)}"' if op else '') + f'>{img(lid)}</g>', 1); print(lid, 'path -> image'); continue
    i = s.index(f'<g id="{lid}"'); st = s.index('>', i) + 1
    depth = 0
    for mm in re.finditer(r'<g\b|</g>', s[i:]):
        depth += 1 if mm.group(0) == '<g' else -1
        if depth == 0: end = i + mm.start(); break
    inner = s[st:end]
    body = re.search(r'<path\b[^>]*/>', inner).group(0)          # the landform itself
    inner = inner.replace(body, img(lid), 1)
    n0 = len(inner)
    inner = re.sub(r'\s*<path\b[^>]*fill="none"[^>]*/>', '', inner)   # gullies, now painted
    inner = re.sub(r'\s*<path\b[^>]*fill="url\(#clay2\)"[^>]*/>', '', inner)  # pad under the house, now painted
    s = s[:st] + inner + s[end:]
    print(lid, 'group: body -> image, removed', n0 - len(inner), 'chars of painted extras')
open(html_path, 'w', encoding='utf-8').write(s)
