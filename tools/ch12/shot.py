"""usage: python3 shot.py Var1/chapter-1.html out.png [width]  — full-page preview with local fonts"""
import asyncio, sys
from playwright.async_api import async_playwright
FONTS='/home/claude/fonts'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--hide-scrollbars'])
        pg = await b.new_page(viewport={'width':int(sys.argv[3]) if len(sys.argv)>3 else 1440,'height':900}, reduced_motion='reduce')
        css=open(f'{FONTS}/fonts.css').read()
        await pg.route('**/fonts.googleapis.com/**', lambda r: r.fulfill(status=200, content_type='text/css', body=css))
        await pg.route('**/fonts.gstatic.com/**', lambda r: r.abort())
        async def font(r):
            name=r.request.url.rsplit('/',1)[1].replace('%5B','[').replace('%5D',']').replace('%2C',',')
            await r.fulfill(status=200, content_type='font/ttf', body=open(f'{FONTS}/{name}','rb').read())
        await pg.route('http://fonts.local/**', font)
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://127.0.0.1:8765/'+sys.argv[1], wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1200)
        await pg.screenshot(path=sys.argv[2], full_page=True)
        print('h', await pg.evaluate('document.documentElement.scrollHeight'), 'errors', errs[:3])
        await b.close()
asyncio.run(main())
