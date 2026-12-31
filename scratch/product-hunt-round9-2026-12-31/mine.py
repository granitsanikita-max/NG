import json,glob,re,sys
D='/root/.claude/projects/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/tool-results/'
S={}
for f in glob.glob(D+'*search_shopify_stores*'):
    try: d=json.load(open(f))
    except Exception: continue
    for x in d.get('data',[]) or []:
        o=S.get(x['domain'])
        if not o or len(x.get('monthly_visits_historical')or{})>=len(o.get('monthly_visits_historical')or{}): S[x['domain']]=x
json.dump(S,open('stores.json','w'))
print('stores',len(S))
def pr(b):
    try: return float(b['price'])
    except Exception: return 0
bad=re.compile(r'supplement|vitamin|gummies|capsule|serum|cream|shapewear|bra\b|dress|shirt|jacket|hoodie|pants|jeans|legging|shoe|sneaker|boot|necklace|ring\b|earring|bracelet|watch\b|wig|perfume|cologne|christmas|xmas|santa|advent|halloween|snow|heater|heated|blanket|peptide|creatine|protein|coffee|tea\b|collagen|sunglass|wallet|sweater|coat|handbag|skirt|bikini|swim|sock|lingerie|jewel|tee\b|tree|garland',re.I)
R=[]
for k,x in S.items():
    h=x.get('monthly_visits_historical')or{}
    n=h.get('2026-11',0);pk=max([v for m,v in h.items() if m<'2026-11']or[0]);a=h.get('2026-08',h.get('2026-07',0))
    bs=[b for b in x.get('bestsellers')or[] if pr(b)>=45 and x.get('currency') in('USD','EUR','GBP','CAD','AUD','CHF')]
    if n<30000 or not bs or (x.get('published_products_count')or 0)>120: continue
    if a and n/a<1.5: continue
    if n<pk*0.9: continue
    if bad.search(' '.join(b['title'] for b in bs[:2])) or bad.search(x['name'] or ''): continue
    if re.search('cloth|apparel|jewel|fashion|supplement|nutrition|skin',(x.get('category_v2_l1')or'')+(x.get('category_v2_l2')or'')+(x.get('category_v2_l3')or''),re.I): continue
    R.append((x.get('30d_rev_estimated_max')or 0,k,x,h,bs))
R.sort(key=lambda r:-r[0]);print('kept',len(R))
for rv,k,x,h,bs in R:
    v='/'.join(str(round(h.get('2026-%02d'%m,0)/1000)) for m in range(6,12))
    c=(x.get('top_countries')or[{}])[0]
    print(k,'|',v,'|$%dK'%(rv/1000),'|ads',x.get('active_ad_count'),'|',c.get('countryCode'),'|',x.get('currency'),'; '.join(b['title'][:48]+' '+str(b['price']) for b in bs[:2]))
