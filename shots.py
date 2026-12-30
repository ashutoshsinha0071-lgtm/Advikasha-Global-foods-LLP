"""python3 shots.py <family-id>   Opens every page on desktop and phone, reports overflow, broken images and script errors, and saves sheets to out/."""
import asyncio,sys,os,threading,http.server
from playwright.async_api import async_playwright
from PIL import Image
from common import *
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=R,**k)
    def translate_path(s,p):
        f=super().translate_path(p); return f+'.html' if not os.path.exists(f) and os.path.exists(f+'.html') else f
    def log_message(*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start(); P=srv.server_port
S=[a['slug'] for f in families() if f['META']['id'] in sys.argv[1:] for a in f['ARTICLES']]
CH=next((c for c in ('/usr/bin/google-chrome','/usr/bin/chromium') if os.path.exists(c)),None)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH)
        for w,h,n in [(1366,850,'desktop'),(390,844,'phone')]:
            pg=await (await b.new_context(viewport={'width':w,'height':h})).new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            for s in ['blog.html']+['blog/'+x for x in S]:
                await pg.goto(f'http://127.0.0.1:{P}/{s}'); await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(700)
                o=await pg.evaluate("[document.documentElement.scrollWidth-innerWidth,[...document.images].filter(i=>i.complete&&!i.naturalWidth).length]"); print(n,s,'overflow',o[0],'broken',o[1],errs); errs.clear()
            for s in S[:2]: await pg.goto(f'http://127.0.0.1:{P}/blog/{s}'); await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(1500); await pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))"); await pg.screenshot(path=f'{OUT}/page-{n}-{s}.png',full_page=True)
        await b.close()
asyncio.run(m())
for k,w,h in (('info',378,472),('cover',378,236)):
    im=Image.new('RGB',(5*(w+8),((len(S)+4)//5)*(h+8)),'#888')
    for i,s in enumerate(S): im.paste(Image.open(f'{OUT}/{s}-{k}.png').convert('RGB').resize((w,h),Image.LANCZOS),((i%5)*(w+8),(i//5)*(h+8)))
    im.save(f'{OUT}/sheet-{k}.jpg',quality=86)
print('look at out/sheet-info.jpg, out/sheet-cover.jpg and out/page-*.png')
