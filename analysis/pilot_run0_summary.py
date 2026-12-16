"""Summary table for pilot run 0 (real answers, 15 Dec 2026).
Reads coding/pilot_run0.csv and prints one line per engine.
Run from the repo root: python analysis/pilot_run0_summary.py"""
import csv
from collections import Counter

rows = list(csv.DictReader(open('coding/pilot_run0.csv', encoding='utf-8')))
engines = ['google_organic', 'ai_overview', 'chatgpt', 'claude']
print('engine | answers | LOLA mentioned | LOLA first | first provider type | mean providers | equipment.cafe named | Gearbooker named')
for e in engines:
    rr = [r for r in rows if r['engine'] == e]
    n = len(rr)
    men = sum(int(r['lola_mentioned']) for r in rr)
    first = sum(1 for r in rr if r['lola_rank'] == '1')
    types = Counter(r['provider_type_first'] for r in rr).most_common()
    mean = sum(int(r['n_providers']) for r in rr) / n
    eqc = sum(int(r['partner_eqc_named']) for r in rr)
    gb = sum(1 for r in rr if 'Gearbooker' in r['providers_named'])
    print(f"{e} | {n} | {men}/{n} | {first}/{n} | {types} | {mean:.1f} | {eqc}/{n} | {gb}/{n}")
n = len(rows)
print(f"all | {n} | {sum(int(r['lola_mentioned']) for r in rows)}/{n} | | | | {sum(int(r['partner_eqc_named']) for r in rows)}/{n} | {sum(1 for r in rows if 'Gearbooker' in r['providers_named'])}/{n}")
g = [r for r in rows if r['engine'] == 'google_organic']
print(f"google ads: on {sum(r['ads_present'] == '1' for r in g)}/{len(g)} pages; LOLA in ads: {sum('LOLA' in r['ads_named'] for r in g)}")
