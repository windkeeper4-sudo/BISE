"""Capture Var1-3 for the Figma sync: for each desktop section and each phone screen, a background render with the
text hidden (art, photos, boxes, highlights) plus every visible text block with its position and styles, so Figma
can rebuild the words as editable text over the render.

usage: python3 cap.py Var1 [desktop|phone|both]
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
from PIL import Image

V = sys.argv[1]; PAGE = sys.argv[2]; MODE = sys.argv[3] if len(sys.argv) > 3 else 'desktop'
OUT = f'/home/claude/shots/out/{V}-{PAGE.split(".")[0]}'; os.makedirs(OUT + '/desktop', exist_ok=True); os.makedirs(OUT + '/phone', exist_ok=True)
BASE = 'http://127.0.0.1:8765'
FONTS = '/home/claude/fonts'
NEXT = {'Var1': '.ph-arrow[data-dir="1"]', 'Var2': '.ph-arrow[aria-label="Next section"]', 'Var3': '.ph-arrow.next'}

WRAP = r"""() => {
  // wrap every visible text node in <x-t> so the text can be hidden without touching currentColor icons or borders
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const list = [];
  let t; while ((t = w.nextNode())) { if (t.nodeValue.trim() && t.parentElement && !t.parentElement.closest('script,style,noscript,title,x-t')) list.push(t); }
  for (const t of list) { const x = document.createElement('x-t'); t.parentNode.insertBefore(x, t); x.appendChild(t); }
  return list.length;
}"""
UNWRAP = r"""() => { document.documentElement.classList.remove('__hide'); for (const x of [...document.querySelectorAll('x-t')]) x.replaceWith(...x.childNodes); }"""
HIDE = r"""() => {
  if (!document.getElementById('__hidecss')) { const s = document.createElement('style'); s.id = '__hidecss';
    s.textContent = `.__hide *:not([aria-hidden="true"]):not([aria-hidden="true"] *){-webkit-text-fill-color:transparent!important;text-shadow:none!important;-webkit-text-stroke-color:transparent!important;text-decoration-color:transparent!important}
      .__hide *::before,.__hide *::after,.__hide [aria-hidden="true"],.__hide [aria-hidden="true"] *{-webkit-text-fill-color:currentColor!important}
      .__hide svg text, .__hide svg tspan{fill:transparent!important;stroke:transparent!important}
      .__hide .__clip{background:none!important}`; document.head.appendChild(s); }
  for (const e of document.querySelectorAll('body *')) { const c = getComputedStyle(e); if ((c.webkitBackgroundClip || c.backgroundClip) === 'text') e.classList.add('__clip'); }
  document.documentElement.classList.add('__hide');
}"""
EXTRACT = r"""(clip) => {
  const sx = window.scrollX, sy = window.scrollY;
  const cv = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  const norm = c => { cv.clearRect(0, 0, 1, 1); cv.fillStyle = '#000'; cv.fillStyle = c; cv.fillRect(0, 0, 1, 1); const d = cv.getImageData(0, 0, 1, 1).data; return `rgba(${d[0]},${d[1]},${d[2]},${(d[3] / 255).toFixed(3)})`; };
  const isBlock = el => { const d = getComputedStyle(el).display; return d !== 'inline' && d !== 'contents'; };
  const rot = el => { let a = 0; for (let e = el; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e);
      if (c.transform && c.transform.startsWith('matrix(')) { const m = c.transform.slice(7, -1).split(',').map(Number); a += Math.atan2(m[1], m[0]) * 180 / Math.PI; }
      if (c.rotate && c.rotate !== 'none') a += parseFloat(c.rotate); } return a; };
  const visibleIn = (el, r) => { for (let e = el.parentElement; e && e !== document.documentElement; e = e.parentElement) { const c = getComputedStyle(e);
      if (c.overflowX !== 'visible' || c.overflowY !== 'visible' || c.clipPath !== 'none') { const q = e.getBoundingClientRect();
        const cx = r.x + r.width / 2, cy = r.y + r.height / 2; if (cx < q.left - 1 || cx > q.right + 1 || cy < q.top - 1 || cy > q.bottom + 1) return false; } } return true; };
  const blockOf = (x, svgText) => { let b = svgText || x; if (!svgText) while (b && b.parentElement) {
      const d = getComputedStyle(b).display;
      if (d === 'inline' || d === 'contents') { b = b.parentElement; continue; }
      // an inline-block in running text (a highlighter mark in a sentence) belongs to its sentence
      if (d.startsWith('inline-')) { let p = b.parentElement; while (p && /^(inline|contents|inline-)/.test(getComputedStyle(p).display)) p = p.parentElement;
        if (p && [...p.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim())) { b = b.parentElement; continue; } }
      break; } return b; };
  const blocks = new Map(); const order = [];
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT); let t;
  while ((t = tw.nextNode())) {
    if (t.nodeType === 1) { if (t.tagName === 'BR') { const B = blocks.get(blockOf(t.parentElement, null));
        if (B && B.runs.length) B.runs[B.runs.length - 1].s = B.runs[B.runs.length - 1].s.replace(/ $/, '') + '\n'; } continue; }
    const x = t.parentElement; if (!x || x.closest('script,style,noscript,title,[aria-hidden="true"]')) continue;
    if (!t.nodeValue.trim()) {   // a space between two inline pieces (two marked words) still counts
      if (!/\s/.test(t.nodeValue)) continue; const bb = blockOf(x, null); const B = bb && blocks.get(bb);
      if (B && B.runs.length && !/ $/.test(B.runs[B.runs.length - 1].s)) B.runs[B.runs.length - 1].s += ' '; continue; }
    if (!x.checkVisibility({ opacityProperty: true, visibilityProperty: true })) continue;
    const range = document.createRange(); range.selectNodeContents(t);
    const rects = [...range.getClientRects()].filter(q => q.width > 0.5 && q.height > 0.5 && visibleIn(x, q));
    if (!rects.length) continue;
    const svgText = x.closest('text');
    const b = blockOf(x, svgText);
    const c = getComputedStyle(x);
    let s = t.nodeValue;
    if (!/pre/.test(c.whiteSpace)) s = s.replace(/\s+/g, ' ');
    if (c.textTransform === 'uppercase') s = s.toUpperCase(); else if (c.textTransform === 'lowercase') s = s.toLowerCase();
    else if (c.textTransform === 'capitalize') s = s.replace(/\b\w/g, m => m.toUpperCase());
    let size = parseFloat(c.fontSize), ls = c.letterSpacing === 'normal' ? 0 : parseFloat(c.letterSpacing);
    if (svgText) { const k = svgText.getScreenCTM()?.a || 1; size *= k; ls *= k; }
    const fam = c.fontFamily.split(',')[0].replace(/["']/g, '').trim();
    const col = norm(svgText ? (svgText.getAttribute('fill') || getComputedStyle(svgText).fill) : c.color);
    const run = { s, fam, w: +c.fontWeight || 400, it: c.fontStyle !== 'normal', size, ls, col, u: /underline/.test(c.textDecorationLine) };
    if (!blocks.has(b)) { blocks.set(b, { runs: [], rects: [] }); order.push(b); }
    const B = blocks.get(b); B.runs.push(run); B.rects.push(...rects.map(q => ({ x: q.x, y: q.y, w: q.width, h: q.height })));
  }
  const out = [];
  for (const b of order) {
    const B = blocks.get(b); const c = getComputedStyle(b);
    const x0 = Math.min(...B.rects.map(q => q.x)), y0 = Math.min(...B.rects.map(q => q.y));
    const x1 = Math.max(...B.rects.map(q => q.x + q.w)), y1 = Math.max(...B.rects.map(q => q.y + q.h));
    const cx = (x0 + x1) / 2 + sx, cy = (y0 + y1) / 2 + sy;
    if (cx < clip.x || cx > clip.x + clip.w || cy < clip.y || cy > clip.y + clip.h) continue;
    // trim leading/trailing spaces of the block, and collapse a space that follows a space across runs
    const runs = B.runs; let prevSpace = true;
    for (const r of runs) { if (prevSpace) r.s = r.s.replace(/^ /, ''); prevSpace = /[ \n]$/.test(r.s) || prevSpace && !r.s; }
    for (let i = runs.length - 1; i >= 0; i--) { runs[i].s = runs[i].s.replace(/ $/, ''); if (runs[i].s) break; }
    const kept = runs.filter(r => r.s); if (!kept.length) continue;
    const tops = []; for (const q of B.rects) if (!tops.some(t => Math.abs(t - q.y) < q.h * 0.5)) tops.push(q.y);
    const lh = c.lineHeight === 'normal' ? null : parseFloat(c.lineHeight) * (b.closest && b.closest('svg') ? (b.getScreenCTM?.()?.a || 1) : 1);
    const firstH = B.rects[0].h;
    out.push({ x: x0 + sx - clip.x, y: y0 + sy - clip.y, w: x1 - x0, h: y1 - y0, lines: tops.length, lh, firstH,
      align: ['center', 'right', 'end'].includes(c.textAlign) ? (c.textAlign === 'center' ? 'CENTER' : 'RIGHT') : 'LEFT',
      rot: rot(b), runs: kept, tag: (b.tagName || '').toLowerCase() + (b.className && typeof b.className === 'string' ? '.' + b.className.split(' ')[0] : '') });
  }
  return out;
}"""


async def new_page(b, **kw):
    pg = await b.new_page(**kw)
    css = open(f'{FONTS}/fonts.css').read()
    await pg.route('**/fonts.googleapis.com/**', lambda r: r.fulfill(status=200, content_type='text/css', body=css))
    await pg.route('**/fonts.gstatic.com/**', lambda r: r.abort())
    async def font(r):
        name = r.request.url.rsplit('/', 1)[1].replace('%5B', '[').replace('%5D', ']').replace('%2C', ',')
        await r.fulfill(status=200, content_type='font/ttf', body=open(f'{FONTS}/{name}', 'rb').read())
    await pg.route('http://fonts.local/**', font)
    return pg


async def capture(pg, clip, full, img_path):
    """text blocks inside clip (page coords) + render of the clip with text hidden"""
    blocks = await pg.evaluate(EXTRACT, clip)
    await pg.evaluate(HIDE)
    await pg.screenshot(path=img_path, full_page=full, clip={'x': clip['x'], 'y': clip['y'], 'width': clip['w'], 'height': clip['h']}, type='jpeg', quality=90)
    await pg.evaluate("document.documentElement.classList.remove('__hide')")
    return blocks


SECTIONS = r"""() => {
  // the page's top-level bands, in order: children of body (or of main / a single wrapper), skipping the phone UI and overlays
  const skip = e => { const c = getComputedStyle(e); const r = e.getBoundingClientRect();
    return c.display === 'none' || c.position === 'fixed' || r.height < 20 || /^(SCRIPT|STYLE|SVG|svg)$/.test(e.tagName) || e.matches('.phone,.cmenu,.cm-scrim,[hidden]'); };
  let kids = [...document.body.children].filter(e => !skip(e));
  for (let k = 0; k < 3; k++) { const n = []; for (const e of kids) { if (/^(MAIN|DIV)$/.test(e.tagName) && e.children.length > 2 && e.getBoundingClientRect().height > 3000 && !e.id) n.push(...[...e.children].filter(x => !skip(x))); else n.push(e); } kids = n; }
  return kids.map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h1,h2,h3,[class*=label],p');
    return { tag: e.tagName.toLowerCase(), id: e.id, cls: (typeof e.className === 'string' ? e.className : '').split(' ')[0], head: h ? h.textContent.trim().replace(/\s+/g, ' ').slice(0, 60) : '',
      y: r.y + scrollY, h: r.height }; });
}"""


async def desktop(b):
    pg = await new_page(b, viewport={'width': 1440, 'height': 900}, reduced_motion='reduce')
    await pg.goto(f'{BASE}/{V}/{PAGE}', wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
    await pg.add_style_tag(content='html{scrollbar-gutter:auto!important}'); await pg.wait_for_timeout(300)  # full 1440 width, no reserved scrollbar strip
    H = await pg.evaluate('document.documentElement.scrollHeight')
    for y in range(0, H, 700):
        await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(50)
    await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(1000)
    secs = await pg.evaluate(SECTIONS)
    H = await pg.evaluate('document.documentElement.scrollHeight')
    out = []
    for i, s in enumerate(secs):
        y, h = max(0, round(s['y'])), round(s['h'])
        if h < 20: continue
        blocks = await capture(pg, {'x': 0, 'y': y, 'w': 1440, 'h': h}, True, f'{OUT}/desktop/sec-{i:02d}.jpg')
        out.append({**s, 'y': y, 'h': h, 'img': f'sec-{i:02d}.jpg', 'blocks': blocks})
        print('desktop', i, s['tag'], s['cls'], s['head'][:30], h, len(blocks))
    json.dump({'w': 1440, 'h': H, 'sections': out}, open(f'{OUT}/desktop.json', 'w'))
    await pg.close()


async def phone(b):
    pg = await new_page(b, viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2)
    await pg.goto(f'{BASE}/{V}/{PAGE}', wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(2500)
    tr = await pg.evaluate("""(()=>{const h=document.querySelector('.ph-head').getBoundingClientRect();
      const p=document.querySelector('.ph-progress')?.getBoundingClientRect();
      let top=h.bottom; if (p && p.top < 200) top=Math.max(top,p.bottom);
      let bar=document.querySelector('.ph-arrow').parentElement; while (bar.getBoundingClientRect().width < 300) bar=bar.parentElement;
      let bot=bar.getBoundingClientRect().top; if (p && p.top > 600) bot=Math.min(bot,p.top);
      return {y:top,b:bot}})()""")
    ty = round(tr['y']); th = round(tr['b']) - ty
    n = await pg.evaluate("document.querySelectorAll('.ph-track > *').length")
    screens = []
    for i in range(n):
        name = await pg.evaluate(f"document.querySelectorAll('.ph-track > *')[{i}].dataset.name || ''")
        blocks = await capture(pg, {'x': 0, 'y': ty, 'w': 390, 'h': th}, False, f'{OUT}/phone/scr-{i + 1:02d}.jpg')
        top = bot = None
        if i == 0:
            top = await capture(pg, {'x': 0, 'y': 0, 'w': 390, 'h': ty}, False, f'{OUT}/phone/chrome-top.jpg')
            bot = await capture(pg, {'x': 0, 'y': ty + th, 'w': 390, 'h': 844 - ty - th}, False, f'{OUT}/phone/chrome-bot.jpg')
        else:
            bot = await capture(pg, {'x': 0, 'y': ty + th, 'w': 390, 'h': 844 - ty - th}, False, f'{OUT}/phone/bot-{i + 1:02d}.jpg')
        screens.append({'name': name, 'img': f'scr-{i + 1:02d}.jpg', 'blocks': blocks, 'top': top, 'bot': bot})
        print('phone', i + 1, name, len(blocks))
        if i < n - 1:
            await pg.click(NEXT[V]); await pg.wait_for_timeout(3400)
    json.dump({'w': 390, 'trackY': ty, 'trackH': th, 'screens': screens}, open(f'{OUT}/phone.json', 'w'))
    await pg.close()


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--hide-scrollbars'])
        if MODE in ('desktop', 'both'): await desktop(b)
        if MODE in ('phone', 'both'): await phone(b)
        await b.close()
asyncio.run(main())
