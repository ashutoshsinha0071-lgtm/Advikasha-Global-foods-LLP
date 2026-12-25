import os, runpy, json, html
TOOLS=os.path.dirname(os.path.abspath(__file__)); R=os.environ.get('ADV_SITE','/home/claude/advikasha-global-foods-llp'); OUT=TOOLS+'/out'; os.makedirs(OUT,exist_ok=True)
def queue(): return json.load(open(TOOLS+'/queue.json'))
def families():
    """Families with a content file, newest first after 'trends' (the order of sections on /blog)."""
    out=[]
    for q in queue()['families']:
        p=f"{TOOLS}/families/{q['id']}.py"
        if os.path.exists(p):
            d=runpy.run_path(p); f=dict(META=d['META'],ARTICLES=d['ARTICLES'])
            for a in f['ARTICLES']:
                a['_fam']=f['META']['id']; a.setdefault('cat',f['META'].get('cat')); a.setdefault('slide2',f['META'].get('slide2')); a['date']=f['META']['date']
            out.append(f)
    return out
