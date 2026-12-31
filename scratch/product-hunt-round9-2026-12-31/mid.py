import json,re
S=json.load(open('stores.json'))
bad=re.compile(r'supplement|vitamin|gumm|capsule|serum|cream|shapewear|bra\b|dress|shirt|jacket|hoodie|pants|jean|legging|shoe|sneaker|boot|necklace|ring\b|earring|bracelet|watch|wig|perfume|cologne|christmas|xmas|santa|advent|halloween|snow|heat|blanket|peptide|creatine|protein|coffee|tea\b|collagen|sunglass|wallet|sweater|coat|bag\b|skirt|bikini|swim|sock|jewel|tee\b|tree|garland|mask|lip|makeup|bible|oil|drops|soap|balm|candle|mug|sticker|case|dog|cat\b|pet|paw|patch|butter|primer|foundation|hair|skin|softgel|shampoo|polish|nail',re.I)
def f(b):
    try:return float(b['price'])
    except Exception:return 0
n=0
for k,x in sorted(S.items(),key=lambda t:-(t[1].get('30d_rev_estimated_max')or 0)):
    h=x.get('monthly_visits_historical')or{};v=h.get('2026-11',0);a=h.get('2026-08',0)
    if v<30000 or (a and v/a<2.2) or (x.get('published_products_count')or 0)>60: continue
    c=x.get('category_v2_path')or''
    if re.search('Cloth|Apparel|Jewel|Nutrition|Skin|Makeup|Pet|Food|Hair',c): continue
    b=[b for b in x['bestsellers']or[] if 22<=f(b)<45]
    if not b or bad.search(' '.join(t['title'] for t in b[:2])): continue
    n+=1
    print(k,'|','/'.join(str(round(h.get('2026-%02d'%m,0)/1000)) for m in (7,8,9,10,11)),'|$%dK'%((x.get('30d_rev_estimated_max')or 0)/1000),x.get('active_ad_count'),(x.get('top_countries')or[{}])[0].get('countryCode'),'|',x['currency'],'; '.join(t['title'][:50]+' '+str(t['price']) for t in b[:2]))
print(n)
