"""Consolide les fichiers m2_*.json → m2_consolide.json (une ligne par contact, decision garder / écarté + motif).
Usage : python3 -I consolidate.py <exclusion.json>"""
import sys, json, glob, csv, re, unicodedata, collections, os
HERE = os.path.dirname(os.path.abspath(__file__))
M1 = os.path.join(HERE, '..', '..', 'campagnes')
E = json.load(open(sys.argv[1]))
EXN, EXM, EXD = set(E['names']), set(E['emails']), set(E['domains'])
n = lambda x: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', x or '').encode('ascii', 'ignore').decode().lower())
PERSO = {'gmail.com','hotmail.com','hotmail.fr','outlook.fr','outlook.com','orange.fr','wanadoo.fr','protonmail.ch','yahoo.fr','free.fr','sfr.fr','icloud.com','live.fr','laposte.net','avocat-conseil.fr'}
STOP = r'\b(avocats?|associes|associés|and|et|law|legal|cabinet|selarl|selas|sas|sa|aarpi|groupe|group|france|partners|&)\b'
def ckey(company): return re.sub(r'[^a-z0-9]', '', re.sub(STOP, ' ', unicodedata.normalize('NFKD', (company or '').lower()).encode('ascii','ignore').decode()))
def dom(e): return e.split('@')[1].lower() if e and '@' in e else ''
def email_of(r): return (r.get('email') or '').strip().lower()
# Sociétés exclues (SPEC + concurrents)
SPEC_EXCL = ['centrius','cyplom','ramure','parallel','intentia','axiome','legaia','lawxer','zevra','lexform','doctrine','jimini','ordalie','lefebvre','dalloz','lexisnexis','predictice','wolters']
# Entreprises / domaines contactés au mois 1, par famille
FAM = {'C1_avocats':'avocat','C3_partenaires_anthropic':'partenaire','C4_directions_juridiques':'dj','C5_linkedin_uniquement':'dj','C2_experts_comptables':'ec'}
m1 = collections.defaultdict(set)
for f, fam in FAM.items():
    for r in csv.DictReader(open(f'{M1}/{f}.csv', encoding='utf-8-sig')):
        d = dom(r.get('email',''))
        if d and d not in PERSO: m1[fam].add('d:'+d)
        k = ckey(r.get('companyName'))
        if len(k) > 2: m1[fam].add('c:'+k)
def family(r):
    c = r['campagne']
    if c.startswith('Avocats'): return 'avocat'
    if c.startswith('Intégrateurs'): return 'partenaire'
    if c.startswith('Directions'): return 'dj'
    if c.startswith('Grands'): return 'gc'
    t = (r.get('poste','')+' '+r.get('entreprise','')+' '+r.get('qualif_commentaire','')).lower()
    if 'avocat' in t: return 'avocat'
    if 'conseil' in t: return 'partenaire'
    return 'dj'
ORDER = ['flit','warm','seminaire','av1','av2','av3','av4','av5','dj1','dj2','gc1','gc2','gc3','gc4','int']
rows = []
for src in ORDER:
    for r in json.load(open(f'{HERE}/m2_{src}.json')):
        r = dict(r); r['fichier'] = src; r['decision'] = 'garder'; r['motif_ecart'] = ''; r['autres_signaux'] = ''
        rows.append(r)
seen_e, seen_n = {}, {}
def drop(r, why): r['decision'] = 'écarté'; r['motif_ecart'] = why
for r in rows:
    e = email_of(r); nk = n(r.get('prenom','') + r.get('nom',''))
    ent = ckey(r.get('entreprise')); d = dom(e)
    # 1. exclusions personnes / domaines
    if e and e in EXM: drop(r, 'E-mail déjà en base (M1, Mariia, HubSpot ou Lemlist)'); continue
    if len(nk) > 4 and nk in EXN: drop(r, 'Personne déjà contactée (M1, Mariia, HubSpot ou Lemlist)'); continue
    if d and d in EXD: drop(r, 'Domaine client / utilisateur Hexagone'); continue
    if any(x in ent or x in d for x in SPEC_EXCL): drop(r, 'Société exclue (SPEC : partenaire, concurrent ou éditeur)'); continue
    # 2. doublons internes M2 (le premier fichier dans ORDER gagne, on note le signal en plus)
    k = seen_e.get(e) if e else None
    k = k or (seen_n.get(nk) if len(nk) > 4 else None)
    if k is not None:
        keep = rows[k]; keep['autres_signaux'] = (keep['autres_signaux'] + f" Aussi dans {r['campagne']} ({r.get('signal','')[:120]})").strip()
        drop(r, f"Doublon de la ligne {keep.get('prenom','')} {keep.get('nom','')} ({keep['campagne']})"); continue
    i = rows.index(r)
    if e: seen_e[e] = i
    if len(nk) > 4: seen_n[nk] = i
    # 3. même entreprise déjà contactée au mois 1 dans la même famille
    fam = family(r)
    hit = (d and d not in PERSO and 'd:'+d in m1.get(fam, set())) or (len(ent) > 2 and 'c:'+ent in m1.get(fam, set()))
    if hit and fam in ('avocat','partenaire','dj'):
        drop(r, f'Entreprise déjà contactée au mois 1 ({fam}) : un autre interlocuteur a reçu la séquence'); continue
    if hit: r['qualif_commentaire'] = (r.get('qualif_commentaire','') + ' Entreprise déjà touchée au mois 1 (autre direction).').strip()
# 4. plafond par entreprise (2, intégrateurs 4) parmi les gardés
cnt = collections.Counter()
def score(r): return {'A':0,'B':1,'C':2}.get(r.get('score_revu') or r.get('score_priorite'), 3)
for r in sorted([r for r in rows if r['decision']=='garder'], key=score):
    d = dom(email_of(r)); key = ckey(r.get('entreprise')) or ('' if d in PERSO else d)
    if not key: continue
    cap = 4 if r['campagne'].startswith('Intégrateurs') else 2
    cnt[key] += 1
    if cnt[key] > cap: drop(r, f'Plafond de {cap} contacts par entreprise')
json.dump(rows, open(f'{HERE}/m2_consolide.json','w'), ensure_ascii=False, indent=1)
k = [r for r in rows if r['decision']=='garder']
print('total', len(rows), 'gardés', len(k))
print(collections.Counter(r['campagne'] for r in k))
print(collections.Counter(r['motif_ecart'].split(' (')[0].split(' :')[0][:60] for r in rows if r['decision']!='garder'))
