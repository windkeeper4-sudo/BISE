"""Var1 desktop: the scroll story (fixed parallax scene + captions) as a series of 1440x900 frames."""
import asyncio, json, sys
sys.argv = ['cap.py', 'Var1', 'none']
exec(open('cap.py').read().split('async def main')[0])
async def run():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--hide-scrollbars'])
        pg = await new_page(b, viewport={'width': 1440, 'height': 900})
        await pg.goto(f'{BASE}/Var1/', wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1500)
        frames = []
        for i, y in enumerate([0, 700, 1500, 2300, 3100, 3900, 4700]):
            await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(2200)
            blocks = await pg.evaluate(EXTRACT, {'x': 0, 'y': y, 'w': 1440, 'h': 900})
            await pg.evaluate(HIDE)
            await pg.screenshot(path=f'{OUT}/desktop/story-{i}.jpg', type='jpeg', quality=90)
            await pg.evaluate("document.documentElement.classList.remove('__hide')")
            frames.append({'y': y, 'img': f'story-{i}.jpg', 'blocks': blocks})
            print(i, y, [ ''.join(r['s'] for r in bl['runs'])[:50] for bl in blocks])
        json.dump(frames, open(f'{OUT}/story.json', 'w'))
        await b.close()
asyncio.run(run())
