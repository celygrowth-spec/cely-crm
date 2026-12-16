"""Applique enrich/out_*.json sur m2_consolide.json (sauvegarde de l'original dans m2_consolide_avant_enrich.json)."""
import json, glob, os, re, collections, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = f'{HERE}/m2_consolide.json'; BAK = f'{HERE}/m2_consolide_avant_enrich.json'
if not os.path.exists(BAK): shutil.copy(SRC, BAK)
d = json.load(open(BAK))
FLIT_INTRO = "Albéric Sakon, notre head of legal, fait partie du FLIT network comme vous. "
st = collections.Counter(); retirer = []
for f in sorted(glob.glob(f'{HERE}/enrich/out_*.json')):
    try: out = json.load(open(f))
    except Exception as e: print('ILLISIBLE', f, e); continue
    for o in out:
        i = o.get('id')
        if not isinstance(i, int) or i >= len(d): st['id invalide'] += 1; continue
        r = d[i]; acc = (o.get('accroche') or '').strip()
        if not acc: st['sans accroche'] += 1; continue
        if r['campagne'].startswith('Directions juridiques · réseau FLIT'): acc = acc.replace(FLIT_INTRO, '')
        old = r.get('score_revu') or r.get('score_priorite'); new = (o.get('score_revu') or old or '').strip()[:1]
        st[f'score {old}->{new}'] += 1
        r['accroche_m1'] = r.get('accroche', '')
        r['accroche'] = acc
        for k in ('perso_faits', 'signal', 'source_signal', 'maturite_ia', 'outils_ia_cites', 'douleur_confidentialite'):
            if (o.get(k) or '').strip(): r[k] = o[k].strip()
        if new in 'ABC' and new: r['score_revu'] = new
        q = (o.get('qualif_ajout') or '').strip()
        if q:
            r['qualif_commentaire'] = (r.get('qualif_commentaire', '') + ' Enrichissement : ' + q).strip()
            if q.upper().startswith('À RETIRER') or q.upper().startswith('A RETIRER'): retirer.append((i, r['prenom'], r['nom'], r['entreprise'], q))
        st['enrichi'] += 1; st['avec fait'] += bool((o.get('perso_faits') or '').strip())
# FLIT : accroche sans mention FLIT (ajoutée dans le corps de l'e-mail) pour les lignes non enrichies aussi
for r in d:
    if r['campagne'].startswith('Directions juridiques · réseau FLIT'): r['accroche'] = r['accroche'].replace(FLIT_INTRO, '')
json.dump(d, open(SRC, 'w'), ensure_ascii=False, indent=1)
print(dict(st)); print('À RETIRER :'); [print(' ', x) for x in retirer]
