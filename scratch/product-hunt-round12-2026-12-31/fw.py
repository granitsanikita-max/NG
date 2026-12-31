import json,sys,re,glob,os
T='/root/.claude/projects/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/tool-results/'
fs=[f if '/' in f else T+f for f in sys.argv[1:]]
s={}
for f in fs:
    try:d=json.load(open(f))
    except Exception as e: print(f,e); continue
    print('##',os.path.basename(f)[-24:],d.get('total'),(d.get('mcp_filters')or{}).get('keyword'))
    for a in d['data']:
        u=(a.get('link')or'').split('?')[0].replace('https://','').replace('www.','')
        k=u
        if k in s: s[k][0]+=1; continue
        s[k]=[1,a['pageName'][:22],a.get('total_active_ads_on_page'),a.get('shopify_productprice'),(a.get('shopify_currency')or{}).get('active'),a.get('monthly_visits') or (a.get('store_traffic')or{}).get('monthly_visits'),','.join(a.get('countries')or[])[:12],a['started'],re.sub(r'\s+',' ',a.get('copy')or'')[:95]]
for k,v in s.items(): print(k[:85],'|',*v,sep=' | ')
