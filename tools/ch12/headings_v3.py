"""Var3 section headings (Dec 7, 2026): hanging numeral + eroding edge.

- Numbered heads ("Section I" ...): the line-diamond-line ornament goes; a hanging Caslon numeral
  with SECTION under it is added (aria-hidden), the original label stays for screen readers (.sr-only).
- Unnumbered heads (Sources, The chapters, The survey record): ornament removed; CSS left-aligns them.
- Eroding edge under the title in Ch2 Section II and Ch3 Section II (desktop and phone).
- Statement-band ornaments (.ornament--light) are untouched.

Run from the repo root: python3 tools/ch12/headings_v3.py   (idempotent)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "Var3"
PAGES = ["index.html", "chapter-1.html", "chapter-2.html", "chapter-3.html"]
EDGE = {("chapter-2.html", "II"), ("chapter-3.html", "II")}


def edge_svg():
    ink = "#100f0f"
    parts = [f'<line class="ed-s" x1="0" y1="6" x2="600" y2="6" stroke="{ink}" stroke-width="1.2" opacity=".7" vector-effect="non-scaling-stroke"/>']
    x = 608
    for i, g in enumerate([56, 40, 30, 22, 15, 10, 6, 4]):
        y = 6 + ((1 if i % 2 else -1) if i > 3 else 0)
        op = round(0.7 - i * 0.05, 2)
        parts.append(f'<line class="ed-p" style="--i:{i}" x1="{x}" y1="{y}" x2="{x + g}" y2="{y}" stroke="{ink}" stroke-width="1.2" stroke-opacity="{op}" vector-effect="non-scaling-stroke"/>')
        x += g + 6 + i * 2
    for j, (dx, cy, r) in enumerate([(4, 8, 1.6), (20, 5, 1.3), (38, 9, 1.1), (60, 6, .9), (86, 10, .8)]):
        parts.append(f'<circle class="ed-p" style="--i:{8 + j}" cx="{x + dx}" cy="{cy}" r="{r}" fill="{ink}" fill-opacity=".5"/>')
    return ('<span class="edge-line" aria-hidden="true"><svg viewBox="0 0 1000 14" width="100%" '
            'preserveAspectRatio="xMinYMid meet" focusable="false">' + "".join(parts) + "</svg></span>")


HEAD = re.compile(r'<div class="room-head( room-head--ph)?"><p class="label gold">([^<]+)</p>(\s*<h2[^>]*>.*?</h2>)\s*<span class="ornament" aria-hidden="true"></span></div>', re.S)


def transform(name, html):
    count = {"num": 0, "plain": 0, "edge": 0}

    def rep(m):
        ph, label, h2 = m.group(1) or "", m.group(2), m.group(3).strip()
        num = re.fullmatch(r"Section ([IVX]+)", label)
        if not num:
            count["plain"] += 1
            return f'<div class="room-head{ph}"><p class="label gold">{label}</p>{h2}</div>'
        n = num.group(1)
        count["num"] += 1
        edge = ""
        if (name, n) in EDGE:
            edge = edge_svg()
            count["edge"] += 1
        return (f'<div class="room-head{ph} room-head--num">'
                f'<p class="sec-num" aria-hidden="true"><span class="sec-num__n">{n}</span><span class="sec-num__l">Section</span></p>'
                f'<p class="label gold sr-only">{label}</p>{h2}{edge}</div>')

    html = HEAD.sub(rep, html)
    # plate labels drop from gold to the secondary grey so they never compete with the big numerals
    html, k = re.subn(r'<p class="label gold( sm)?">(Plate|Preliminary survey)', r'<p class="label\1">\2', html)
    count["plates"] = k
    return html, count


if __name__ == "__main__":
    for p in PAGES:
        f = ROOT / p
        out, c = transform(p, f.read_text(encoding="utf-8"))
        f.write_text(out, encoding="utf-8")
        print(p, c)
