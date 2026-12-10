"""usage: python3 phshot.py Var2/chapter-1.html out.png [cols]
Phone preview at 390x844 with local fonts. Swipe pages: one tile per screen (flags overflow).
Scroll pages: full-page strip cut into 844px tiles."""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
FONTS = '/home/claude/fonts'
async def main():
    page, out = sys.argv[1], sys.argv[2]
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--hide-scrollbars'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=1)
        css = open(f'{FONTS}/fonts.css').read()
        await pg.route('**/fonts.googleapis.com/**', lambda r: r.fulfill(status=200, content_type='text/css', body=css))
        await pg.route('**/fonts.gstatic.com/**', lambda r: r.abort())
        async def font(r):
            name = r.request.url.rsplit('/', 1)[1].replace('%5B', '[').replace('%5D', ']').replace('%2C', ',')
            await r.fulfill(status=200, content_type='font/ttf', body=open(f'{FONTS}/{name}', 'rb').read())
        await pg.route('http://fonts.local/**', font)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://127.0.0.1:8765/' + page, wait_until='networkidle')
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(2500)
        n = await pg.evaluate("document.querySelectorAll('.ph-track > .screen').length")
        vis = await pg.evaluate("(()=>{const t=document.querySelector('.ph-track');return !!t && t.getBoundingClientRect().width>0})()")
        shots = []
        if n and vis:
            for i in range(n):
                info = await pg.evaluate(f"(()=>{{const s=document.querySelectorAll('.ph-track > .screen')[{i}];return [s.dataset.name||'',s.scrollHeight,s.clientHeight]}})()")
                print(i + 1, info, 'OVER' if info[1] - info[2] > 8 else '')
                f = f'/tmp/ph-{i}.png'; await pg.screenshot(path=f); shots.append(f)
                if i < n - 1:
                    await pg.evaluate("(()=>{const a=document.querySelector('.ph-arrow.next')||[...document.querySelectorAll('.ph-arrow')].pop();a.click()})()")
                    await pg.wait_for_timeout(1300)
        else:
            print('scroll page, height', await pg.evaluate('document.documentElement.scrollHeight'))
            await pg.screenshot(path='/tmp/full.png', full_page=True)
            im = Image.open('/tmp/full.png'); H = im.height
            for k in range(0, H, 844):
                f = f'/tmp/ph-{k}.png'; im.crop((0, k, 390, min(H, k + 844))).save(f); shots.append(f)
        rows = (len(shots) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * 390, rows * 844), 'white')
        for k, f in enumerate(shots): sheet.paste(Image.open(f), ((k % cols) * 390, (k // cols) * 844))
        sheet.save(out)
        print('errors', errs[:3])
        await b.close()
asyncio.run(main())
