"""python3 check.py <family-id> [...]   Links, JSON-LD, lengths, banned words. Must end with 'PROBLEMS 0'."""
import re,os,html,json,sys
from common import *
bad=0
def say(*x):
    global bad; bad+=1; print('PROBLEM',*x)
def ok(p):
    p=p.split('#')[0].split('?')[0]
    if p in('','/'): return True
    f=R+p; return os.path.isfile(f) or os.path.isfile(f+'.html') or os.path.isfile(f.rstrip('/')+'/index.html')
F=[f for f in families() if f['META']['id'] in sys.argv[1:]]; assert F,'name a family id'
pages=[f"{R}/blog/{a['slug']}.html" for f in F for a in f['ARTICLES']]+[f'{R}/blog.html']+[f"{R}/{f['META']['product_page']}" for f in F if f['META'].get('product_page')]
for f in pages:
    s=open(f).read(); n=os.path.basename(f)
    refs=re.findall(r'(?:href|src)="(/[^"]*)"',s)+[u.split()[0] for x in re.findall(r'srcset="([^"]*)"',s) for u in x.split(', ')]
    for r in set(refs):
        if not ok(html.unescape(r)): say(n,'broken link or image',r)
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S): json.loads(j)
for f in F:
    if len(f['ARTICLES'])!=10: say(f['META']['id'],'has',len(f['ARTICLES']),'articles, not 10')
    for a in f['ARTICLES']:
        t=re.sub(r'<[^>]+>',' ',a['body'])+' '+a['desc']+' '+a['lead']+' '+a['title']+' '+' '.join(q+' '+x for q,x in a['faq'])
        w=len(re.sub(r'<[^>]+>',' ',a['body']).split())
        if not 300<=w<=900: say(a['slug'],'body words',w)
        if len(a['title'])>66: say(a['slug'],'title length',len(a['title']))
        if not 110<=len(a['desc'])<=160: say(a['slug'],'description length',len(a['desc']))
        if len(a['faq'])<3 or not a['sources']: say(a['slug'],'needs 3+ FAQs and a source')
        if '{INFO}' not in a['body']: say(a['slug'],'no infographic')
        for p in (r'[–—]',r'\bherb\w*',r'\btea\b',r'\btulsi\b',r'\bcures?\b',r'\bheals?\b',r'₹',r'\$\s?\d',r'Rs\.? ?\d+ ?(?:/|per)'):
            for m in re.finditer(p,t,re.I): say(a['slug'],repr(m.group(0)),'in:',t[max(0,m.start()-30):m.end()+30].replace('\n',' '))
print('PROBLEMS',bad)
