"""Retours de Mariia (17/12/2026) appliqués aux CSV Lemlist :
1. Albéric désigné comme « directeur des affaires juridiques » ;
2. juristes d'entreprise : messages réécrits sur leur usage interne de l'IA (rw_out_*.json) ;
3. « anonymis- » remplacé par « pseudonymis- » partout (sauf le titre « pseudo-anonymisation » de la conférence)."""
import csv, glob, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(HERE, '..', 'lemlist')
rw = {}
for f in sorted(glob.glob(f'{HERE}/lemlist/rw_out_*.json')):
    for o in json.load(open(f)): rw[o['key']] = o
def pseudo(s):
    s = re.sub(r'(?<!pseudo-)anonymis', 'pseudonymis', s)
    s = re.sub(r'(?<!pseudo-)Anonymis', 'Pseudonymis', s)
    s = s.replace("une anonymisation", "une pseudonymisation").replace("d'anonymisation", "de pseudonymisation")
    s = s.replace('Albéric Sakon, notre head of legal,', 'Albéric Sakon, notre directeur des affaires juridiques,')
    s = s.replace('Albéric Sakon (head of legal chez nous)', 'Albéric Sakon, notre directeur des affaires juridiques,')
    return s
n_rw = 0; bad = []
for f in sorted(glob.glob(f'{L}/*.csv')):
    slug = os.path.basename(f)[:-4]
    rows = list(csv.DictReader(open(f, encoding='utf-8'))); H = list(rows[0].keys())
    for i, r in enumerate(rows):
        o = rw.get(f'{slug}#{i}')
        if o:
            for k in ('noteCorps', 'vqCorps', 'accrocheEmail', 'objetEmail'): r[k] = o[k]
            n_rw += 1
        for k in H: r[k] = pseudo(r[k])
        lim = 200 - len(f"Bonjour {r['firstName']}, ") if r['firstName'] else 191
        if len(r['noteCorps']) > lim: bad.append((slug, i, len(r['noteCorps']), lim))
        if re.search(r'(?<!pseudo-)anonymis|head of legal|\{\{', ' '.join(r.values()), re.I): bad.append((slug, i, 'mot interdit'))
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=H); w.writeheader(); w.writerows(rows)
print('réécrits', n_rw, 'problèmes', bad[:20], len(bad))
