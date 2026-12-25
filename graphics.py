import glob, os, html, sys, asyncio
from common import *
ART=[a for f in families() for a in f['ARTICLES']]; EXTRA=[]
def ph(n):
    if isinstance(n,str) and n[0]=='@': return f'file://{TOOLS}/crops/{n[1:]}.jpg'
    if isinstance(n,str): return 'file://'+R+'/'+n
    return 'file://'+glob.glob(f'{R}/img/blog/item-{n}-*.webp')[0]
F=f'file://{R}/fonts/'
CSS=f"""
@font-face{{font-family:LB;font-weight:400;src:url({F}libre-baskerville-latin-400-normal.woff2)}}
@font-face{{font-family:LB;font-weight:700;src:url({F}libre-baskerville-latin-700-normal.woff2)}}
@font-face{{font-family:LB;font-style:italic;src:url({F}libre-baskerville-latin-400-italic.woff2)}}
@font-face{{font-family:IN;font-weight:400;src:url({F}inter-latin-400-normal.woff2)}}
@font-face{{font-family:IN;font-weight:500;src:url({F}inter-latin-500-normal.woff2)}}
@font-face{{font-family:IN;font-weight:600;src:url({F}inter-latin-600-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{font-family:IN;-webkit-font-smoothing:antialiased}}
.arch{{border-radius:999px 999px 0 0;overflow:hidden;position:absolute}} .arch img{{width:100%;height:100%;object-fit:cover;object-position:62% 55%;display:block}}
.dk{{--bg:#0E284D;--ink:#FFF9F0;--sub:#C9D3E3;--gold:#D7B777;--line:rgba(215,183,119,.38);--card:#173D73}}
.lt{{--bg:#FFF9F0;--ink:#0E284D;--sub:#4A5B75;--gold:#8A6420;--line:#E0D2B4;--card:#fff}}
.card{{width:1080px;height:1350px;background:var(--bg);color:var(--ink);padding:72px 72px 0;position:relative;overflow:hidden;display:flex;flex-direction:column}}
.k{{font-weight:600;font-size:28px;color:var(--gold)}} h1{{font-family:LB;font-weight:700;font-size:66px;line-height:1.16;letter-spacing:-.015em;margin-top:18px;max-width:900px;text-wrap:balance}}
.body{{flex:1;margin-top:40px;min-height:0;display:flex;flex-direction:column}}
.tb{{flex:1;width:100%;height:100%;border-collapse:collapse}} .tb th{{font:700 38px LB;text-align:left;color:var(--gold);padding:0 0 22px}} .tb td{{border-top:1.5px solid var(--line);font-size:38px;font-weight:600;vertical-align:middle}} .tb td:first-child{{font-weight:400;font-size:34px;color:var(--sub);width:38%}}
.note{{font-size:27px;line-height:1.4;color:var(--sub);margin-top:26px}}
.foot{{margin:0 -72px;padding:0 72px;height:128px;display:flex;align-items:center;justify-content:space-between;background:#173D73;color:#FFF9F0;font-size:29px;font-weight:500}}
.dk .foot{{background:#D7B777;color:#0E284D}} .foot img{{height:74px}} .foot .r{{text-align:right;line-height:1.4}} .foot b{{font-weight:600}}
.rows{{flex:1;display:flex;flex-direction:column;justify-content:space-between}} .row{{display:grid;grid-template-columns:auto 1fr;gap:34px;align-items:center;flex:1;border-top:1.5px solid var(--line)}}
.row .c{{border-radius:50%;overflow:hidden}} .row .c img,.cell .im img{{width:100%;height:100%;object-fit:cover;object-position:62% 55%;display:block}}
.row h2{{font-family:LB;font-weight:700;font-size:38px;line-height:1.2}} .row p{{font-size:31px;color:var(--sub);margin-top:6px}} .big .row{{gap:44px}} .big .row h2{{font-size:46px}} .big .row p{{font-size:35px;margin-top:8px}}
.grid{{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:26px;min-height:0}} .cell{{background:var(--card);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;border:1.5px solid var(--line);min-height:0}}
.cell .im{{flex:1;min-height:0;overflow:hidden}} .cell .t{{padding:22px 26px 26px}} .cell h2{{font-family:LB;font-size:33px;font-weight:700}} .cell p{{font-size:27px;line-height:1.35;color:var(--sub);margin-top:8px}}
.steps{{flex:1;display:flex;flex-direction:column}} .st{{display:grid;grid-template-columns:78px 1fr;gap:26px;align-items:center;flex:1;border-top:1.5px solid var(--line)}} .st i{{font-family:LB;font-style:normal;font-weight:700;font-size:54px;color:var(--gold)}}
.st h2{{font-family:LB;font-size:36px;font-weight:700}} .st p{{font-size:29px;color:var(--sub);margin-top:4px}}
.ck{{flex:1;display:grid;grid-template-columns:1fr 1fr;column-gap:40px}} .ck div{{display:flex;gap:20px;align-items:center;font-size:32px;font-weight:500;border-top:1.5px solid var(--line);line-height:1.25}} .ck svg{{flex:none;width:44px;height:44px}}
.bl{{flex:1;display:flex;flex-direction:column;justify-content:space-between}} .b1{{border-top:1.5px solid var(--line);padding-top:18px}} .b1 h2{{font-family:LB;font-size:35px;font-weight:700;margin-bottom:12px}} .bar{{display:flex;gap:4px;height:92px}} .bar div{{overflow:hidden;border-radius:8px}} .bar img{{width:100%;height:100%;object-fit:cover;object-position:62% 58%;transform:scale(1.9)}} .lg{{font-size:27px;color:var(--sub);margin-top:10px;line-height:1.35}}
.tl{{flex:1;position:relative;display:flex;flex-direction:column;padding-left:52px}} .tl:before{{content:'';position:absolute;left:13px;top:44px;bottom:44px;width:3px;background:var(--gold)}} .pt{{flex:1;display:flex;flex-direction:column;justify-content:center;position:relative}} .pt:before{{content:'';position:absolute;left:-52px;top:50%;margin-top:-15px;width:30px;height:30px;border-radius:50%;background:var(--bg);border:6px solid var(--gold)}}
.pt em{{font-style:normal;font-weight:600;font-size:32px;color:var(--gold)}} .pt h2{{font-family:LB;font-size:42px;font-weight:700;margin-top:2px}} .pt p{{font-size:30px;color:var(--sub);margin-top:6px}}
"""
CHK='<svg viewBox="0 0 44 44"><circle cx="22" cy="22" r="20" fill="none" stroke="#D7B777" stroke-width="3"/><path d="M13 23l6 6 12-14" fill="none" stroke="#D7B777" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
e=html.escape
LOGO=f'file://{R}/img/logo-gold.webp'; WORD=f'file://{R}/img/word-gold.webp'; MARK=f'file://{R}/img/mark-gold.webp'
def card(i):
    d=i['dark']; k=i['kind']; hs=''
    if k=='rows':
        n=len(i['rows']); s={7:108,6:124,5:146,4:170}[n]; big=' big' if n<=5 else ''
        b=f'<div class="rows{big}">'+''.join(f'<div class="row"><div class="c" style="width:{s}px;height:{s}px"><img src="{ph(a)}"></div><div><h2>{e(t)}</h2><p>{e(p)}</p></div></div>' for a,t,p in i['rows'])+'</div>'
    elif k=='grid':
        n=len(i['cells']); b=f'<div class="grid" style="grid-template-rows:repeat({n//2},1fr)">'+''.join(f'<div class="cell"><div class="im"><img src="{ph(a)}"></div><div class="t"><h2>{e(t)}</h2><p>{e(p)}</p></div></div>' for a,t,p in i['cells'])+'</div>'
    elif k=='steps':
        b='<div class="steps">'+''.join(f'<div class="st"><i>{n}</i><div><h2>{e(t)}</h2><p>{e(p)}</p></div></div>' for n,(t,p) in enumerate(i['steps'],1))+'</div>'
        hs=f'<div class="arch" style="right:-90px;top:350px;width:400px;height:900px;"><img src="{ph(i["photo"])}" style="object-position:68% 50%"></div>'
    elif k=='timeline':
        b='<div class="tl">'+''.join(f'<div class="pt"><em>{e(a)}</em><h2>{e(t)}</h2><p>{e(p)}</p></div>' for a,t,p in i['points'])+'</div>'
        hs=f'<div class="arch" style="right:-110px;top:300px;width:400px;height:960px;"><img src="{ph(i["photo"])}" style="object-position:66% 50%"></div>'
    elif k=='table':
        b='<table class="tb"><tr>'+''.join(f'<th>{e(c)}</th>' for c in i['head'])+'</tr>'+''.join('<tr>'+''.join(f'<td>{e(c)}</td>' for c in rw)+'</tr>' for rw in i['rows'])+'</table>'
    elif k=='checklist':
        b='<div class="ck">'+''.join(f'<div>{CHK}{e(t)}</div>' for t in i['items'])+'</div>'
    elif k=='blends':
        b='<div class="bl">'+''.join(f'<div class="b1"><h2>{e(t)}</h2><div class="bar">'+''.join(f'<div style="flex:{w}"><img src="{ph(a)}"></div>' for a,_,w in pp)+'</div><p class="lg">'+', '.join(f'{w}% {e(nm.lower())}' for _,nm,w in pp)+'</p></div>' for t,pp in i['blends'])+'</div>'
    elif k=='hero':   # photo-led card for non-blog posts
        if i.get('photo2'): arches=f'<div class="arch" style="left:84px;width:440px;top:110px;height:680px;border:4px solid #D7B777;border-bottom:0"><img src="{ph(i["photo"])}" style="object-position:64% 50%"></div><div class="arch" style="right:84px;width:440px;top:110px;height:680px;border:4px solid #D7B777;border-bottom:0"><img src="{ph(i["photo2"])}" style="object-position:{i.get("pos","62% 50%")}"></div>'
        else: arches=f'<div class="arch" style="left:110px;right:110px;top:90px;height:700px;border:4px solid #D7B777;border-bottom:0"><img src="{ph(i["photo"])}" style="object-position:{i.get("pos","50% 50%")}"></div>'
        return f'<div class="card dk" style="padding:0">{arches}<div style="position:absolute;left:0;right:0;top:790px;bottom:128px;background:#0E284D;border-top:4px solid #D7B777;padding:46px 84px;text-align:center"><p class="k">{e(i["kicker"])}</p><h1 style="margin:14px auto 0;font-size:60px">{e(i["title"])}</h1><p style="font-size:32px;line-height:1.45;color:#C9D3E3;margin:22px auto 0;max-width:820px">{e(i["sub"])}</p></div><div class="foot" style="position:absolute;left:72px;right:72px;bottom:0"><img src="{MARK}" style="filter:brightness(0) saturate(100%) invert(12%) sepia(34%) saturate(2500%) hue-rotate(190deg)"><div class="r"><b>advikasha.com</b><br>WhatsApp +91 72919 40154</div></div></div>'
    note=f'<p class="note">{e(i["note"])}</p>' if i.get('note') else ''
    mk='filter:brightness(0) saturate(100%) invert(12%) sepia(34%) saturate(2500%) hue-rotate(190deg)' if d else ''
    pad='padding-right:300px' if k=='steps' else 'padding-right:270px' if k=='timeline' else ''
    return f'<div class="card {"dk" if d else "lt"}">{hs}<p class="k">{e(i["kicker"])}</p><h1>{e(i["title"])}</h1><div class="body" style="{pad}">{b}{note}</div><div style="height:34px"></div><div class="foot" style="position:relative"><img src="{MARK}" style="{mk}"><div class="r"><b>advikasha.com</b><br>WhatsApp +91 72919 40154</div></div></div>'
def cover(a,W=1600,H=1000,text=True):
    p=a['photos']
    if text:
        return f'''<div style="width:{W}px;height:{H}px;background:#0E284D;position:relative;overflow:hidden">
<img src="{MARK}" style="position:absolute;left:84px;top:78px;height:112px"><div style="position:absolute;left:84px;top:236px;bottom:84px;width:560px;display:flex;flex-direction:column;justify-content:flex-end"><p style="font:600 30px IN;color:#D7B777">{e(a["tag"])}</p><h1 style="font:700 74px/1.14 LB;color:#FFF9F0;letter-spacing:-.02em;margin-top:18px;text-wrap:balance">{e(a["short"])}</h1><div style="height:4px;width:120px;background:#D7B777;margin-top:34px"></div></div>
<div class="arch" style="left:720px;bottom:0;width:270px;height:640px"><img src="{ph(p[1])}"></div>
<div class="arch" style="left:1014px;bottom:0;width:330px;height:880px"><img src="{ph(p[0])}"></div>
<div class="arch" style="left:1368px;bottom:0;width:270px;height:640px"><img src="{ph(p[2])}"></div></div>'''
    return f'''<div style="width:{W}px;height:{H}px;background:#0E284D;position:relative;overflow:hidden"><img src="{ph(p[0])}" style="width:100%;height:100%;object-fit:cover;display:block"></div>'''
async def main(which):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page()
        async def shot(h,w,hh,out):
            import re as _r; h=_r.sub(r'(<img src="file://'+TOOLS+'/crops/[^"]+")( style="[^"]*")?',r'\1 style="object-position:50% 50%"',h); f=TOOLS+'/_t.html'; open(f,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{h}')
            await pg.set_viewport_size({'width':w,'height':hh}); await pg.goto('file://'+f); await pg.evaluate('document.fonts.ready')
            ov=await pg.evaluate('''()=>{const f=document.querySelector('.card>.foot');const c=document.querySelector('.card');if(!f||!c)return 0;const lim=f.getBoundingClientRect().top;let m=0;document.querySelectorAll('.card h1,.card h2,.card p,.ck div').forEach(x=>{if(!x.closest('.foot'))m=Math.max(m,x.getBoundingClientRect().bottom-lim)});return m}''')
            if ov>0: print('OVERFLOW',out,ov)
            await pg.screenshot(path=out)
        for a in ART:
            if which and a['slug'] not in which and a['_fam'] not in which: continue
            await shot(cover(a),1600,1000,f'{OUT}/{a["slug"]}-cover.png'); await shot(card(a['info']),1080,1350,f'{OUT}/{a["slug"]}-info.png'); await shot(cover(a,1200,900,False),1200,900,f'{OUT}/{a["slug"]}-google.png')
        for x in EXTRA:
            if which and x['slug'] not in which: continue
            await shot(card(x['info']),1080,1350,f'{OUT}/{x["slug"]}-info.png'); await shot(cover(x,1200,900,False),1200,900,f'{OUT}/{x["slug"]}-google.png')
        await b.close()
if __name__=='__main__':
    asyncio.run(main(sys.argv[1:]))
