import re,pathlib,collections,time,sys
from bs4 import BeautifulSoup
ROOT=pathlib.Path('.')
files=['site.css','3d.css','theme.css','vivid.css','auto.css']
htmlfiles=['index.html','services.html','repairs.html','gallery.html','about.html','contact.html']
DYNAMIC=re.compile(r'\.(ReadBar|Shine|W|w-split|is-open|is-closed|is-today|is-menu-open|is-on)\b')
pages=[]
for f in htmlfiles:
    soup=BeautifulSoup((ROOT/f).read_text(),'html.parser')
    pages.append((f,soup))
def parse(css, ctx=()):
    out=[];i=0;n=len(css)
    while i<n:
        j=css.find('{',i)
        if j<0: break
        pre=css[i:j].strip(); depth=1;k=j+1
        while k<n and depth:
            if css[k]=='{':depth+=1
            elif css[k]=='}':depth-=1
            k+=1
        body=css[j+1:k-1]
        if pre.startswith(('@media','@supports','@layer','@starting-style','@container','@scope')): out+=parse(body, ctx+(pre,))
        elif pre.startswith('@keyframes'): out.append((ctx,'@kf',pre,body))
        elif pre.startswith('@'): out.append((ctx,'@other',pre,body))
        else: out.append((ctx,'rule',pre,body))
        i=k
    return out
rules=[]
for f in files: rules+=parse((ROOT/'assets'/f).read_text())
def split_sels(pre):
    parts=[];d=0;cur=''
    for ch in pre:
        if ch=='(':d+=1
        elif ch==')':d-=1
        if ch==',' and d==0: parts.append(cur);cur=''
        else: cur+=ch
    parts.append(cur)
    return [p.strip() for p in parts if p.strip()]
STATE=(':hover',':focus',':focus-visible',':focus-within',':active',':visited',':target',':checked',':disabled',':placeholder-shown')
def sig_and_base(sel):
    sig=[];base=sel
    for t in re.findall(r'::?[a-zA-Z-]+(?:\([^)]*\))?',sel):
        name=t.split('(')[0]
        if t.startswith('::') or name in (':before',':after'):
            sig.append(name); base=base.replace(t,'',1)
        elif name in STATE:
            sig.append(t); base=base.replace(t,'',1)
    base=base.strip() or '*'
    return tuple(sorted(sig)),base
def specificity(sel):
    s=re.sub(r'::[a-zA-Z-]+','',sel)
    ids=len(re.findall(r'#[A-Za-z_-][\w-]*',s))
    classes=len(re.findall(r'\.[A-Za-z_-][\w-]*',s))+len(re.findall(r'\[[^\]]+\]',s))+len(re.findall(r'(?<!:):(?!:)[a-zA-Z-]+(?:\([^)]*\))?',s))
    t=re.sub(r'#[\w-]+|\.[\w-]+|\[[^\]]+\]|:[a-zA-Z-]+(?:\([^)]*\))?',' ',s)
    tags=len(re.findall(r'\b[a-zA-Z][\w-]*\b',t))
    return (ids,classes,tags)
rules=[r for r in rules if not (r[1]=='rule' and r[2].strip()=='.PhotoBand::after')]
rule_meta=[]
for ctx,typ,pre,body in rules:
    if typ!='rule':
        rule_meta.append((ctx,typ,pre,body,body)); continue
    ds=[]
    for part in body.split(';'):
        if ':' not in part: continue
        p,v=part.split(':',1)
        ds.append((p.strip(),v.strip(),'!important' in v))
    if ds: rule_meta.append((ctx,'rule',pre,ds,body))
winners={};needed=collections.defaultdict(set);keep_all=collections.defaultdict(set)
t0=time.time()
for ridx,(ctx,typ,pre,data,raw) in enumerate(rule_meta):
    if typ!='rule': continue
    ds=data
    parts=split_sels(pre)
    for sel in parts:
        if DYNAMIC.search(sel):
            for di in range(len(ds)): keep_all[ridx].add(di)
            continue
        sig,base=sig_and_base(sel)
        if sig is None:
            for di in range(len(ds)): keep_all[ridx].add(di)
            continue
        spec=specificity(sel)
        for pname,soup in pages:
            try:
                matched=soup.select(base)
            except Exception:
                for di in range(len(ds)): keep_all[ridx].add(di)
                continue
            for el in matched:
                eid=id(el)
                for di,(prop,val,imp) in enumerate(ds):
                    key=(ctx,pname,eid,sig,prop)
                    cand=(1 if imp else 0, spec, ridx, di)
                    cur=winners.get(key)
                    if cur is None or cand>cur: winners[key]=cand
print('match time',round(time.time()-t0,1))
for key,w in winners.items(): needed[w[2]].add(w[3])
for r,d in keep_all.items(): needed[r]|=d
out_rules=[]
for ridx,(ctx,typ,pre,data,raw) in enumerate(rule_meta):
    if typ!='rule':
        out_rules.append((ctx,typ,pre,raw)); continue
    keep=[data[i] for i in sorted(needed.get(ridx,set()))]
    if not keep: continue
    parts=[]
    for sel in split_sels(pre):
        if DYNAMIC.search(sel): parts.append(sel); continue
        sig,base=sig_and_base(sel)
        if sig is None: parts.append(sel); continue
        ok=False
        for pname,soup in pages:
            try:
                if soup.select(base): ok=True; break
            except Exception: ok=True; break
        if ok: parts.append(sel)
    if not parts: continue
    out_rules.append((ctx,'rule',' , '.join(parts),';'.join(f'{p}:{v}' for p,v,_ in keep)))
used_anim=set()
for ctx,typ,pre,body in out_rules:
    if typ=='rule':
        for m in re.finditer(r'animation(?:-name)?\s*:\s*([^;]+)',body):
            used_anim.update(re.findall(r'\b([a-zA-Z][\w-]*)\b',m.group(1)))
out_rules=[r for r in out_rules if not (r[1]=='@kf' and r[2].replace('@keyframes','').strip() not in used_anim)]
seen_kf={}
for idx,r in enumerate(out_rules):
    if r[1]=='@kf': seen_kf[r[2].replace('@keyframes','').strip()]=idx
out_rules=[r for idx,r in enumerate(out_rules) if r[1]!='@kf' or seen_kf[r[2].replace('@keyframes','').strip()]==idx]
root_props=collections.OrderedDict(); last_root_idx=None
for i,(ctx,typ,pre,body) in enumerate(out_rules):
    if typ=='rule' and pre.strip()==':root' and not ctx:
        for part in body.split(';'):
            if ':' in part:
                p,v=part.split(':',1); root_props[p.strip()]=v.strip()
        last_root_idx=i
if last_root_idx is not None:
    new=[];done=False
    for i,(ctx,typ,pre,body) in enumerate(out_rules):
        if typ=='rule' and pre.strip()==':root' and not ctx:
            if i==last_root_idx:
                new.append((ctx,'rule',':root',';'.join(f'{p}:{v}' for p,v in root_props.items())))
            continue
        new.append((ctx,typ,pre,body))
    out_rules=new
def mincss(s):
    s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
    s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r'\s*([{};,])\s*',r'\1',s)
    s=re.sub(r':\s+',':',s)
    s=re.sub(r';}','}',s)
    s=re.sub(r'\(\s+','(',s); s=re.sub(r'\s+\)',')',s)
    return s
def final_render(rules):
    out=[];i=0;n=len(rules)
    while i<n:
        ctx,typ,pre,body=rules[i]
        if typ=='@kf':
            out.append(mincss(pre)+'{'+mincss(body)+'}'); i+=1; continue
        if not ctx:
            out.append(mincss(pre)+'{'+mincss(body)+'}'); i+=1; continue
        j=i+1
        while j<n and rules[j][0]==ctx and rules[j][1]!='@kf': j+=1
        inner=''.join(mincss(rules[k][2])+'{'+mincss(rules[k][3])+'}' for k in range(i,j))
        for c in reversed(ctx): inner=c+'{'+inner+'}'
        out.append(inner); i=j
    return ''.join(out)
css=final_render(out_rules)
pathlib.Path('tools/css_source.css').write_text(css,encoding='utf-8')
print('css_source bytes',len(css),'rules',len(out_rules))
