#!/usr/bin/env python3
"""Split a research doc into Notion pages (<=70 KB) and paste-ready chunks (<=13 KB).
Escapes characters Notion-flavoured Markdown would misread ($ = inline maths, <word = tag)."""
import re,sys,os,json
doc=sys.argv[1]; name=os.path.basename(doc)[:-3]; out=f'notion/pub/{name}'; os.makedirs(out,exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out,f))
s=open(doc).read()
PAGE=70_000; CH=13_000
def esc(t):
    t=re.sub(r'(?<!\\)\$',r'\\$',t)
    t=re.sub(r'<(?=[A-Za-z/!])',r'\\<',t)
    return t
secs=re.split(r'(?m)^(?=## )',s)
title_line=secs[0].strip(); secs=secs[1:]
take=[x for x in secs if x.startswith('## Top 5 takeaways')]
secs=[x for x in secs if not x.startswith('## Top 5 takeaways')]
_back=[x for x in secs if x.startswith(('## Corrections','## Conflicts'))]
_src=[x for x in secs if x.startswith(('## Sources','## §20'))]
secs=[x for x in secs if x not in _back and x not in _src]+_back+_src
def h(x): return re.sub(r'^#+\s*','',x.split('\n')[0]).strip()
units=[]  # (label, text)
for x in secs:
    if len(x)<=PAGE: units.append((h(x),x)); continue
    subs=re.split(r'(?m)^(?=### )',x); cur='';n=1
    for sb in subs:
        if cur and len(cur)+len(sb)>PAGE: units.append((f'{h(x)} (part {n})',cur)); n+=1; cur=''
        cur+=sb
    if cur: units.append((f'{h(x)} (part {n})' if n>1 else h(x),cur))
pages=[];cur=[];size=0
for lab,t in units:
    if cur and size+len(t)>PAGE: pages.append(cur);cur=[];size=0
    cur.append((lab,t)); size+=len(t)
if cur: pages.append(cur)
def blocks(t):
    # split on blank lines, keeping tables and fenced code intact
    parts=re.split(r'\n{2,}',t.strip('\n')); return parts
man={'doc':name,'title_line':title_line,'takeaways':esc(take[0]) if take else '', 'pages':[]}
for i,pg in enumerate(pages,1):
    labs=[l for l,_ in pg]
    short=[re.sub(r'\s*—.*$','',re.sub(r'\s*\(.*?\)\s*$','',l)) if 'part' not in l else l for l in labs]
    title=f"{name[-1]}.{i} · "+' · '.join(short)
    if len(title)>110: title=title[:107]+'…'
    text='\n\n'.join(t.strip('\n') for _,t in pg)
    bl=[]
    for b in blocks(text):
        if len(b)<=CH or not b.lstrip().startswith('- '): bl.append(b); continue
        cur_l=[];sz=0
        for ln in b.split('\n'):
            if cur_l and sz+len(ln)+1>CH-500 and ln.startswith('- '): bl.append('\n'.join(cur_l)); cur_l=[];sz=0
            cur_l.append(ln); sz+=len(ln)+1
        if cur_l: bl.append('\n'.join(cur_l))
    chunks=[];cur=''
    for b in bl:
        if cur and len(cur)+len(b)+2>CH: chunks.append(cur);cur=''
        cur=(cur+'\n\n'+b) if cur else b
    if cur: chunks.append(cur)
    files=[]
    for j,c in enumerate(chunks,1):
        fn=f'{out}/page{i:02d}-chunk{j:02d}.md'; open(fn,'w').write(esc(c)+'\n'); files.append(fn)
    man['pages'].append({'n':i,'title':title,'chunks':files,'bytes':len(text),'max_chunk':max(len(c) for c in chunks)})
json.dump(man,open(f'{out}/manifest.json','w'),ensure_ascii=False,indent=1)
print(name,'pages',len(man['pages']))
for p in man['pages']: print('  ',p['n'],p['bytes'],len(p['chunks']),'chunks, max',p['max_chunk'],'|',p['title'])
