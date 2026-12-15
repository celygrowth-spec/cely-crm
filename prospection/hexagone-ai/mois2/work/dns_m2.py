"""Vérification DNS (MX/SPF/DMARC) des domaines du mois 2 → mois2/work/dns_cache_m2.json. Réutilise work/dns_check.py."""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'work'))
from dns_check import email_domain, check
rows = [r for r in json.load(open(f'{HERE}/m2_consolide.json')) if r['decision'] == 'garder']
cache_f = f'{HERE}/dns_cache_m2.json'
cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
doms = sorted({email_domain(r) for r in rows} - {''} - set(cache))
for i, d in enumerate(doms):
    try: cache[d] = check(d)
    except Exception as e: cache[d] = {'dns_verdict': f'erreur {e}'}
    if i % 25 == 0: json.dump(cache, open(cache_f, 'w'), indent=1)
json.dump(cache, open(cache_f, 'w'), indent=1)
from collections import Counter
print(len(cache), Counter(v.get('dns_verdict','')[:30] for v in cache.values()))
