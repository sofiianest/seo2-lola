import csv, random, sys
random.seed(20261216)
base='/mnt/project-files/seo2-evidence/'
q={r['query_id']:r for r in csv.DictReader(open(base+'queries.csv',encoding='utf-8'))}
pick=['Q01','Q06','Q22','Q27','Q37','Q44','Q46','Q60']
engines=['google_organic','ai_overview','chatgpt','perplexity']
p_base={'google_organic':0.10,'ai_overview':0.05,'chatgpt':0.05,'perplexity':0.15}
pool=[('rental_shop','rental shop A'),('rental_shop','rental shop B'),('rental_shop','rental shop C'),('p2p_platform','p2p platform X'),('p2p_platform','p2p platform Y'),('classifieds','classifieds site Z'),('retailer','retailer R')]
cols=['data_status','query_id','trade','intent','language','query','run','engine','model_version','date_time','location_setting','ai_overview_present','lola_mentioned','lola_rank','lola_cited_url','n_providers','providers_named','provider_type_first','cited_domains','hand_checked','hand_agrees','screenshot_file']
rows=[]
for qid in pick:
  m=q[qid]; aio=1 if random.random()<0.6 else 0
  for e in engines:
    if e=='ai_overview' and not aio:
      provs=None
    else:
      k=random.randint(2,5); provs=random.sample(pool,k)
      if m['intent']=='peer_to_peer': provs.sort(key=lambda x: x[0]!='p2p_platform')
      p=p_base[e]+(0.30 if m['intent']=='peer_to_peer' else 0)+(-0.05 if m['trade']=='lighting' else 0)
      lola=random.random()<p
      if lola:
        pos=random.randint(1 if m['intent']=='peer_to_peer' else 2,len(provs)+1); provs.insert(pos-1,('p2p_platform','LOLA'))
    r=dict(data_status='SIMULATED',query_id=qid,trade=m['trade'],intent=m['intent'],language=m['language'],query=m['query'],run=0,engine=e,
      model_version='SIMULATED' if e!='google_organic' else 'n/a',date_time='',location_setting='Vienna (planned)',
      ai_overview_present=aio if e in('google_organic','ai_overview') else 'NA',hand_checked='NA',hand_agrees='NA',screenshot_file='none (simulated)')
    if provs is None:
      r.update(lola_mentioned='NA',lola_rank='NA',lola_cited_url='',n_providers='NA',providers_named='(no AI Overview shown)',provider_type_first='NA',cited_domains='')
    else:
      names=[n for _,n in provs]; li=names.index('LOLA')+1 if 'LOLA' in names else None
      r.update(lola_mentioned=int(bool(li)),lola_rank=li or 'NA',lola_cited_url='https://lola.market/ (simulated)' if li else '',
        n_providers=len(names),providers_named=';'.join(names),provider_type_first=provs[0][0],cited_domains='(simulated)')
    rows.append(r)
w=csv.DictWriter(open(base+'analysis/pilot_run0.csv','w',newline='',encoding='utf-8'),fieldnames=cols); w.writeheader(); w.writerows(rows)
# summary
from collections import Counter
for e in engines:
  rr=[r for r in rows if r['engine']==e and r['lola_mentioned']!='NA']
  men=sum(r['lola_mentioned'] for r in rr); first=sum(1 for r in rr if r['lola_rank']==1)
  c=Counter(r['provider_type_first'] for r in rr).most_common(1)
  print(e,len(rr),men,first,c)
