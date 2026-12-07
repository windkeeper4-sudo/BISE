import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
page = sys.argv[1]; out = sys.argv[2]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--hide-scrollbars'])
        pg = await b.new_page(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, device_scale_factor=1)
        await pg.goto(f'http://127.0.0.1:8765/Var3/{page}', wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1500)
        n = await pg.evaluate("document.querySelectorAll('.ph-track > .screen').length")
        shots=[]
        for i in range(n):
            info = await pg.evaluate(f"(()=>{{const s=document.querySelectorAll('.ph-track > .screen')[{i}];return [s.dataset.name,s.scrollHeight,s.clientHeight]}})()")
            print(i+1, info, 'OVER' if info[1]-info[2]>8 else '')
            f=f'/tmp/ph-{i}.png'; await pg.screenshot(path=f); shots.append(f)
            if i<n-1: await pg.click('.ph-arrow.next'); await pg.wait_for_timeout(1200)
        cols=6; rows=(n+cols-1)//cols; W,H=390,844
        sheet=Image.new('RGB',(cols*W,rows*H),'white')
        for k,f in enumerate(shots): sheet.paste(Image.open(f),((k%cols)*W,(k//cols)*H))
        sheet.save(out)
        await b.close()
asyncio.run(main())
