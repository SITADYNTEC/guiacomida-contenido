"""Como frames.py pero en PNG con fondo transparente, para montar la interfaz sobre un clip de video
(reels R10). La plantilla debe tener html/body con background:transparent.
Uso: python3 scripts/frames_alpha.py plantilla.html carpeta duracion"""
import sys, asyncio
from playwright.async_api import async_playwright
async def main(html, outdir, dur, fps=30):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+html); await pg.wait_for_timeout(500)
        st = await pg.query_selector('#stage')
        for i in range(int(dur*fps)):
            await pg.evaluate(f'render({i/fps})')
            await st.screenshot(path=f'{outdir}/f{i:04d}.png', omit_background=True)
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2], float(sys.argv[3])))
