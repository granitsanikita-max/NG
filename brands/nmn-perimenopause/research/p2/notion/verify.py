#!/usr/bin/env python3
"""verify.py <fetched-notion-result-file> <chunk files...>  — word-level comparison of a published page with its source chunks."""
import sys,re,json,difflib
raw=open(sys.argv[1]).read()
try:
    d=json.loads(raw); raw=d.get('text',raw) if isinstance(d,dict) else (d[0].get('text',raw) if d else raw)
except Exception: pass
m=re.search(r'<content>(.*)</content>',raw,re.S); page=m.group(1) if m else raw
src=''.join(open(f).read()+'\n' for f in sys.argv[2:])
def tok(t):
    t=t.replace('\\','')
    t=re.sub(r'\[(https?://[^\]\s]+)\]\(https?://[^)\s]+\)',r'\1',t)
    t=re.sub(r'<[^>\n]{0,80}>',' ',t)
    return re.findall(r'\w+',t,re.U)
a=tok(src); b=tok(page)
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
print(f'source words {len(a)} · page words {len(b)} · match {sm.ratio():.4f}')
n=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    n+=1
    if n<=40: print(f'{tag:8} source[{i1}:{i2}]={" ".join(a[i1:i2])[:140]!r} | page={" ".join(b[j1:j2])[:140]!r}')
print('differences:',n)
