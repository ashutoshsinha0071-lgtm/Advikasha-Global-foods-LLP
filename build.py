"""python3 build.py <family-id> [...]   Writes the pages of those families, then rebuilds the /blog sections, search.json, sitemap.xml and product-page links from every family file."""
import re,html,json,os,glob,sys
from datetime import date
from urllib.parse import quote
from PIL import Image
from common import *
O=OUT; FAM=families(); A=[a for f in FAM for a in f["ARTICLES"]]; BY={a["slug"]:a for a in A}; WANT=set(sys.argv[1:]); assert WANT,"name a family id"
assert len(BY)==len(A),"duplicate slug"
E=lambda s:html.escape(s,quote=True)
tpl=open(f'{R}/guides/ethylene-oxide-spices.html').read()
head_org=re.search(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Organization".*?</script>',tpl).group(0)
css=re.search(r'<link rel="stylesheet" href="/styles\.css[^>]*>',tpl).group(0); bcss=re.search(r'<link rel="stylesheet" href="/banners\.css[^>]*>',tpl).group(0)
i0=tpl.index('<body>'); i1=tpl.index('<main id="main">'); HEADER=tpl[i0:i1]; FOOT=tpl[tpl.index('</main>'):]
def bimg(d,n,first):
    p=f'/img/banners/{d}/{d}-{n}'; assert os.path.exists(f'{R}{p}.jpg') and os.path.exists(f'{R}{p}-960.webp'),p
    return f'<picture class="ab-photo"><source type="image/webp" srcset="{p}-960.webp 960w, {p}.webp 1920w" sizes="100vw"><img src="{p}.jpg" alt="" width="1920" height="800" decoding="async" {"fetchpriority=\"high\"" if first else "loading=\"lazy\""}></picture>'
def rot(a):
    c=a['cat']; s2=a['slide2']; sl=[(a['short'],a['lead'],'#article','Read the article'),(s2[0],s2[1],c[0],c[1]),(a['side'][1],'Send your product, quantity, pack size and destination.','/contact?product='+quote(a['side'][3])+'#quote','Request a quotation')]
    h=f'<section class="ab-rotator ab-compact" aria-roledescription="carousel" aria-label="{E(a["short"])} banners" data-interval="6500"><div class="ab-viewport"><div class="ab-track">'
    for k,((d,b),(t,p,u,ct)) in enumerate(zip(a['banners'],sl),1):
        h+=f'<div class="ab-slide" role="group" aria-roledescription="slide" aria-label="{k} of 3" data-title="{E(t)}">{bimg(d,b,k==1)}<div class="ab-copy"><p class="ab-tag">Advikasha · Blog</p><p class="ab-title">{E(t)}</p><p class="ab-description">{E(p)}</p><a class="ab-cta" href="{E(u)}">{E(ct)}</a></div></div>'
    h+='</div></div><div class="ab-nav"><button class="ab-arrow ab-prev" type="button" aria-label="Previous banner"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14 5-7 7 7 7"/></svg></button><button class="ab-arrow ab-next" type="button" aria-label="Next banner"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m10 5 7 7-7 7"/></svg></button><div class="ab-dots">'
    h+=''.join(f'<button class="ab-dot" type="button" aria-label="Show banner {k}" aria-current="{"true" if k==1 else "false"}"><span></span></button>' for k in (1,2,3))
    return h+'</div><span class="ab-count" aria-hidden="true">01 / 03</span><button class="ab-toggle" type="button" aria-pressed="false" aria-label="Pause automatic banner rotation">Pause</button></div><span class="ab-live" aria-live="polite" aria-atomic="true"></span></section>'
STYLE='''<style>
.spec-wrap{overflow-x:auto;margin:20px 0 8px;-webkit-overflow-scrolling:touch}
.spec-table{width:100%;border-collapse:collapse;font-size:.95rem;line-height:1.45;background:#fff}
.spec-table caption{text-align:left;font-weight:600;padding:0 0 10px}
.spec-table th,.spec-table td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid rgba(23,61,115,.14)}
.spec-table thead th{background:#173D73;color:#FFF9F0;font-weight:600}
.spec-table tbody tr:nth-child(even) td{background:rgba(215,183,119,.10)}
.prose h2{margin-top:36px}.post-grid>*{min-width:0}
.post-info{margin:32px 0;max-width:560px}.post-info img{width:100%;height:auto;display:block;border-radius:10px;border:1px solid rgba(23,61,115,.14)}
.post-info figcaption,.xp figcaption{font-size:.875rem;color:#5b6b82;margin-top:10px}
.xp{margin:32px 0;padding:22px 24px;background:#fff;border:1px solid rgba(23,61,115,.16);border-radius:10px}
.xp h3{margin:0 0 4px}.xp ul{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:10px}
.xp li{display:grid;grid-template-columns:92px 1fr 44px;gap:12px;align-items:center;font-size:.95rem;margin:0}
.xp .t{height:18px;border-left:1px solid rgba(23,61,115,.35)}.xp .t i{display:block;height:100%;background:#173D73;border-radius:0 4px 4px 0}.xp .o i{background:#A9B4C5}
.xp b{font-weight:600;font-variant-numeric:tabular-nums}
.prose p+.ticks{margin-top:14px}
.srcs{font-size:.875rem;line-height:1.6;color:#5b6b82}.srcs li{margin:2px 0}
</style>'''
CH=[('Canada',22),('UAE',19),('USA',16),('Nepal',10),('Australia',8),('All others',25)]
CHART='<figure class="xp"><h3>Where India\'s popped makhana goes</h3><p class="small muted">Share of popped makhana exports by volume</p><ul>'+''.join(f'<li class="{"o" if n=="All others" else ""}"><span>{n}</span><span class="t" aria-hidden="true"><i style="width:{v/25*100:.0f}%"></i></span><b>{v}%</b></li>' for n,v in CH)+'</ul><figcaption>Source: APEDA makhana dashboard, May 2026 edition, HS 2008 19 21.</figcaption></figure>'
def item(n):
    f=[p for p in glob.glob(f'{R}/blog/item-{n}-*.html')][0]; s=open(f).read(); sl=os.path.basename(f)[:-5]
    return '/blog/'+sl, html.unescape(re.search(r'<h1>(.*?)</h1>',s,re.S).group(1)), html.unescape(re.search(r'name="description" content="(.*?)"',s).group(1)), f'/img/blog/thumbs/{sl}.webp', f'/img/blog/{sl}.webp'
def rel(k):
    if k.startswith('item:'): return item(k[5:])
    if k.startswith('guide:'):
        g=k[6:]; s=open(f'{R}/guides/{g}.html').read(); og=re.search(r'og:image" content="https://advikasha.com(.*?)"',s).group(1)
        b=os.path.basename(og); ok=os.path.exists(f'{R}/img/blog/thumbs/{b}'); return '/guides/'+g, html.unescape(re.sub('<.*?>','',re.search(r'<h1>(.*?)</h1>',s,re.S).group(1))), html.unescape(re.search(r'name="description" content="(.*?)"',s).group(1)), (f'/img/blog/thumbs/{b}' if ok else og), (f'/img/blog/{b}' if ok else og)
    a=BY[k]; return '/blog/'+k,a['h1'],a['desc'],f'/img/blog/thumbs/{k}.webp',f'/img/blog/{k}.webp'
def cardli(u,t,d,th,fu,tag=None):
    return f'<li class="cat-card"><a href="{u}"><div class="plate"><img src="{th}" srcset="{th} 640w, {fu} 1600w" sizes="(max-width:640px) 50vw, 320px" alt="" loading="lazy" decoding="async" width="640" height="400"></div>'+(f'<p class="tag">{E(tag)}</p>' if tag else '')+f'<h3>{E(t)}</h3><p>{E(d)}</p><span class="quiet">Read the article →</span></a></li>'
os.makedirs(f'{R}/img/blog/info',exist_ok=True)
for a in A:
    if a['_fam'] not in WANT: continue
    c2=a['cat']; s=a['slug']; D=a['date']; _d=date.fromisoformat(D); DH=f'{_d.day} {_d:%B %Y}'; U=f'https://advikasha.com/blog/{s}'
    im=Image.open(f'{O}/{s}-cover.png').convert('RGB'); im.save(f'{R}/img/blog/{s}.webp',quality=84,method=6); im.resize((640,400),Image.LANCZOS).save(f'{R}/img/blog/thumbs/{s}.webp',quality=82,method=6)
    im.resize((1200,750),Image.LANCZOS).crop((0,60,1200,690)).save(f'{R}/img/blog/info/{s}-og.jpg',quality=86)
    Image.open(f'{O}/{s}-info.png').convert('RGB').save(f'{R}/img/blog/info/{s}.webp',quality=86,method=6)
    info=f'<figure class="post-info"><img src="/img/blog/info/{s}.webp" alt="{E(a["info"]["alt"])}" width="1080" height="1350" loading="lazy" decoding="async"></figure>'
    body=a['body'].replace('{INFO}',info).replace('{CHART}',CHART).strip()
    ld=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
    og=f'https://advikasha.com/img/blog/info/{s}-og.jpg'
    H=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(a['title'])}</title>
<meta name="description" content="{E(a['desc'])}">
<link rel="icon" href="/favicon.png">
<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/cormorant-garamond-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/libre-baskerville-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{css}
{head_org}
<link rel="canonical" href="{U}">
<meta name="theme-color" content="#173D73">
<meta property="og:type" content="article">
<meta property="og:title" content="{E(a['title'])}">
<meta property="og:description" content="{E(a['desc'])}">
<meta property="og:url" content="{U}">
<meta property="og:site_name" content="Advikasha">
<meta property="og:locale" content="en_IN">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="article:published_time" content="{D}">
<meta name="twitter:card" content="summary_large_image">
{ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://advikasha.com/"},{"@type":"ListItem","position":2,"name":"Blog","item":"https://advikasha.com/blog"},{"@type":"ListItem","position":3,"name":a['h1'],"item":U}]})}
{ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in a['faq']]})}
{ld({"@context":"https://schema.org","@type":"BlogPosting","headline":a['h1'],"description":a['desc'],"datePublished":D,"dateModified":D,"image":[f"https://advikasha.com/img/blog/{s}.webp",og],"author":{"@type":"Organization","name":"Advikasha","url":"https://advikasha.com/about"},"publisher":{"@type":"Organization","name":"ADVIKASHA GLOBAL FOODS LLP","logo":{"@type":"ImageObject","url":"https://advikasha.com/img/logo-gold.webp"}},"mainEntityOfPage":U,"inLanguage":"en"})}
{bcss}
{STYLE}
</head>
{HEADER}<main id="main">
{rot(a)}
<div class="dark"><section class="page-hero has-img post-hero"><div class="wrap ph-grid">
  <div><p class="eyebrow"><a class="crumb" href="/blog">Blog</a> · {E(a['tag'])}</p><h1>{E(a['h1'])}</h1>
  <p class="lead muted">{E(a['lead'])}</p>
  <p class="post-meta">Advikasha · {DH}</p></div>
  <figure class="ph-img"><img src="/img/blog/{s}.webp" srcset="/img/blog/thumbs/{s}.webp 640w, /img/blog/{s}.webp 1600w" sizes="(max-width:900px) 92vw, 560px" alt="{E(a['short'])}: representative product photos" width="1600" height="1000" fetchpriority="high"></figure>
</div></section></div>

<article class="post" id="article"><div class="wrap post-grid">
  <div class="post-body prose">
{body}
<h2>Frequently asked questions</h2><div class="faq faq-list">{''.join(f'<details><summary>{E(q)}</summary><p>{E(t)}</p></details>' for q,t in a['faq'])}</div>
<h2>Sources</h2><ul class="srcs">{''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></li>' for t,u in a['sources'])}</ul>
  </div>
  <aside class="post-side">
    <div class="side-card">
      <p class="tag">{E(a['side'][0])}</p><h3>{E(a['side'][1])}</h3>
      <p class="muted small">{E(a['side'][2])}</p>
      <a class="btn btn-primary" href="/contact?product={quote(a['side'][3])}#quote">Request a quote</a>
      <a class="btn btn-ghost" href="https://wa.me/917291940154?text={quote('Hello Advikasha, I read your article "'+a['short']+'". My requirement: ',safe='')}" target="_blank" rel="noopener">WhatsApp us</a>
      <a class="btn btn-ghost" href="/buy-samples">Buy a sample pack</a>
      <a class="quiet" href="{c2[0]}">{c2[1]} →</a>
      <a class="quiet" href="/blog">All articles and guides →</a>
    </div>
  </aside>
</div></article>
<section class="band"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Keep reading</p><h2>Related articles</h2></div></div>
  <ul class="cats cats-3">{''.join(cardli(*rel(k)) for k in a['related'])}</ul>
</div></section>
<div class="dark"><section class="closing"><div class="wrap closing-inner">
  <div><p class="eyebrow">Enquire</p><h2>Tell us what you need to source</h2><p class="muted lead">Send your product, grade, quantity and destination. We reply with specifications, packaging options and a quotation.</p></div>
  <div class="actions"><a class="btn btn-gold" href="/contact#quote">Request a quote</a><a class="btn btn-outline-dark" href="https://wa.me/917291940154?text=Hello%20Advikasha%2C%20I%20would%20like%20to%20discuss%20a%20sourcing%20requirement." target="_blank" rel="noopener">WhatsApp us</a></div>
</div></section></div>
{FOOT}'''
    open(f'{R}/blog/{s}.html','w').write(H)
# blog index (idempotent)
b=open(f'{R}/blog.html').read(); b=re.sub(r'<!--trends-->.*?<!--/trends-->','',b,flags=re.S)
def section(f):
    m=f['META']; n=len(f['ARTICLES'])
    return f'<section class="bcat" id="{m["anchor"]}"><div class="wrap">\n  <div class="section-head"><div><p class="eyebrow">New · {n} articles</p><h2>{E(m["heading"])}</h2></div><p class="muted">{E(m["sub"])}</p></div>\n  <ul class="cats">'+''.join(cardli(*rel(a['slug']),a['tag']) for a in f['ARTICLES'])+'</ul>\n</div></section>\n'
order=FAM[:1]+FAM[1:][::-1]   # trends first, then the newest family
sec='<!--trends-->'+''.join(section(f) for f in order)+'<!--/trends-->'
k=b.index('<section class="bcat" id="b-dry-fruits-nuts">'); b=b[:k]+sec+b[k:]
j='<!--trends-->'+''.join(f'<a href="#{f["META"]["anchor"]}">{E(f["META"]["jump"])}</a>' for f in order)+'<!--/trends-->'; k=b.index('<a href="#b-dry-fruits-nuts">'); b=b[:k]+j+b[k:]
open(f'{R}/blog.html','w').write(b)
# product-page links
for f in FAM:
    m=f['META']; p=m.get('product_page')
    if not p: continue
    t=open(f'{R}/{p}').read(); t=re.sub(r'<!--guides-block-->.*?<!--/guides-block-->|<!--mk-guides-->.*?<!--/mk-guides-->','',t,flags=re.S)
    links='<p class="cat-links">'+''.join(f'<a class="quiet" href="{u}">{E(n)} →</a>' for u,n in [('/blog/'+a['slug'],a['short']) for a in f['ARTICLES']]+m.get('extra_links',[]))+'</p>'
    a1='<h2>Buyer\'s guides</h2><p class="cat-links">'; a2='<div class="dark"><section class="closing">'
    if t.count(a1)==1: t=t.replace(a1,f'<!--guides-block--><h2>{E(m["heading"])}</h2>{links}<!--/guides-block-->'+a1)
    else: assert t.count(a2)==1,p; t=t.replace(a2,f'<!--guides-block--><section class="band"><div class="wrap"><h2>{E(m["heading"])}</h2>{links}</div></section><!--/guides-block-->'+a2)
    open(f'{R}/{p}','w').write(t)
# search
raw=open(f'{R}/search.json').read(); sep=(',',':') if '","u"' in raw[:200] or ('","u":' in raw[:200] and '": "' not in raw[:200]) else (', ',': ')
d=[x for x in json.loads(raw) if x['u'].replace('/blog/','') not in BY]+[{'t':a['h1'],'u':'/blog/'+a['slug'],'c':'Blog','k':a['desc']+' '+a['tag']} for a in A]
json.dump(d,open(f'{R}/search.json','w'),ensure_ascii=False,separators=sep)
# sitemap
m=open(f'{R}/sitemap.xml').read()
for a in A: m=re.sub(r'  <url><loc>https://advikasha.com/blog/'+a['slug']+r'</loc>.*?</url>\n','',m)
last=max(a['date'] for a in A); m=re.sub(r'(<loc>https://advikasha.com/blog</loc><lastmod>)[^<]*',lambda x:x.group(1)+last,m)
m=m.replace('</urlset>',''.join(f'  <url><loc>https://advikasha.com/blog/{a["slug"]}</loc><lastmod>{a["date"]}</lastmod></url>\n' for a in A)+'</urlset>')
open(f'{R}/sitemap.xml','w').write(m)
print('built',sorted(WANT))
