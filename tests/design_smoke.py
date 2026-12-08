"""Browser smoke tests using fake data only. No external school backend is contacted."""
import asyncio, os, subprocess, sys
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path(__file__).resolve().parent.parent
URL = 'http://127.0.0.1:8765/'
async def run():
    async with async_playwright() as p:
        for engine in [p.chromium, p.webkit]:
            browser = await engine.launch()
            for width,height in [(320,640),(390,844),(768,1024),(1024,768),(1440,900)]:
                for theme in ['light','dark']:
                    ctx = await browser.new_context(viewport={'width':width,'height':height},color_scheme=theme,service_workers='block')
                    async def route(r):
                        if r.request.url.startswith(URL): await r.continue_()
                        else: await r.abort()
                    await ctx.route('**/*',route)
                    await ctx.add_init_script("localStorage.setItem('abs_url','');localStorage.setItem('abs_tok','');")
                    pg=await ctx.new_page()
                    await pg.goto(URL)
                    await pg.wait_for_function("typeof ready !== 'undefined' && ready")
                    await pg.evaluate("""() => {
                      URL_='https://example.invalid/'; GATE=0; setRole('admin'); canW=true;
                      CFG=DEFG(); CFG.school='مدرسة تجريبية'; CFG.grades=[{id:'g1',name:'السادس',count:2}];
                      STU={'g1_1':[{id:'a',name:'طالب تجريبي الأول'},{id:'b',name:'طالب تجريبي الثاني'}]};
                      ABS={'g1_1@1':['a']}; PD=1; G='g1'; K='g1_1'; T='entry'; R();
                    }""")
                    assert await pg.locator('.st').count()==2
                    assert await pg.locator('.st.a').count()==1
                    assert await pg.locator('#t-entry').get_attribute('aria-current')=='page'
                    for view in ['entry','rep','man','conn']:
                        await pg.locator('#t-'+view).click()
                        await pg.wait_for_timeout(100)
                        assert await pg.evaluate("document.documentElement.scrollWidth <= innerWidth+1"), (engine.name,width,theme,view)
                        assert await pg.locator('#t-'+view).get_attribute('aria-current')=='page'
                        if view=='rep': assert await pg.locator('.cards > div').count()==5
                    await pg.locator('#t-entry').click()
                    assert await pg.locator('.st').count()==2
                    assert await pg.locator('.st').first.evaluate("e=>e.getBoundingClientRect().height>=44")
                    await pg.screenshot(path=str(ROOT/'tests'/'out'/f'{engine.name}-{width}-{theme}.png'),full_page=True)
                    await ctx.close()
            await browser.close()
if __name__=='__main__':
    (ROOT/'tests'/'out').mkdir(parents=True,exist_ok=True)
    server=subprocess.Popen([sys.executable,'-m','http.server','8765','--bind','127.0.0.1'],cwd=ROOT)
    try:
        import time; time.sleep(1)
        asyncio.run(run())
    finally:
        server.terminate(); server.wait()
