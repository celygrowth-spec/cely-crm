"""Construit les CSV d'import Lemlist (mois2/lemlist/*.csv) à partir de m2_consolide.json + lemlist/out_*.json."""
import json, glob, os, csv, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'lemlist'); os.makedirs(OUT, exist_ok=True)
d = json.load(open(f'{HERE}/m2_consolide.json'))
msg = {}
for f in sorted(glob.glob(f'{HERE}/lemlist/out_*.json')):
    for o in json.load(open(f)): msg[o['id']] = o
# Corrections manuelles
OVR = {45: {'noteLinkedin': "Bonjour {{firstName}}, Albéric Sakon, notre directeur des affaires juridiques, est au FLIT comme vous. Qonto ouvre Claude et ChatGPT aux données clients via MCP. Curieuse : et côté juridique ?"}}
EM = re.compile(r"[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PERSO_PITCH = "Je suis cofondatrice d'Hexagone AI : vos documents sont pseudonymisés sur votre poste avant ChatGPT, Claude ou Copilot, puis les vrais noms reviennent dans la réponse."
C = {
 "Avocats d'affaires": ('1_avocats_affaires', PERSO_PITCH + " Rien d'identifiant ne quitte le cabinet.",
   "quand vous voulez faire travailler Claude ou ChatGPT sur un dossier, vous masquez les noms et les montants à la main, ou vous évitez tout simplement ces outils sur les pièces sensibles ?", "les cabinets d'affaires"),
 'Directions juridiques · réseau FLIT': ('2_dj_reseau_flit', "Albéric Sakon, notre directeur des affaires juridiques, fait partie du FLIT comme vous. Hexagone AI pseudonymise vos contrats sur votre poste avant Copilot, ChatGPT ou Claude, puis réinsère les vrais noms dans la réponse.",
   "quand vos équipes passent un contrat ou un dossier précontentieux dans Copilot ou ChatGPT, les noms et les montants sont-ils masqués avant, ou ces documents restent-ils hors de l'IA ?", "les directions juridiques"),
 'Directions juridiques (nos listes)': ('3_dj_nos_listes', "Hexagone AI pseudonymise vos contrats sur votre poste avant Copilot, ChatGPT ou Claude, puis réinsère les vrais noms dans la réponse : rien d'identifiant ne sort.",
   "quand vos équipes passent un contrat ou un dossier précontentieux dans Copilot ou ChatGPT, les noms et les montants sont-ils masqués avant, ou ces documents restent-ils hors de l'IA ?", "les directions juridiques"),
 'Grands comptes on-premise': ('4_grands_comptes', "Hexagone AI ne remplace ni Copilot ni votre IA interne : c'est une brique de pseudonymisation installée sur vos serveurs, hors ligne, avant tout appel à un LLM. Les vraies données reviennent dans la réponse.",
   "aujourd'hui, quels documents restent interdits dans Copilot ou dans votre IA interne, faute de pouvoir les pseudonymiser ?", "les grandes entreprises"),
 'Intégrateurs IA (partenaires)': ('5_integrateurs_ia', "Hexagone AI pseudonymise localement et de façon réversible les documents avant Claude, ChatGPT, Mistral ou Copilot : une brique que vous pourriez intégrer dans vos projets chez des clients réglementés.",
   "chez vos clients réglementés, comment traitez-vous les données personnelles avant de les envoyer au modèle : masquage maison, données synthétiques, ou périmètre réduit ?", "les intégrateurs IA"),
 'Séminaire Transformations du droit': ('6_seminaire', PERSO_PITCH,
   "quand vous voulez utiliser Claude ou ChatGPT sur un document confidentiel, vous masquez les noms à la main, ou vous évitez tout simplement ces outils ?", "les professionnels du droit"),
 'Warm LinkedIn': ('7_warm_linkedin', PERSO_PITCH, "", "les équipes juridiques"),
}
H = ['email','firstName','lastName','companyName','jobTitle','linkedinUrl','phone','noteCorps','vqCorps','accrocheEmail','objetEmail','pitch','questionCible','cibleLabel','score','aVerifier']
def clean(s): s = re.split(r'\s[-–|]\s|,', s or '')[0]; return re.sub(r"[^\w\s'\-\.]", '', s).strip()
rows = collections.defaultdict(list); miss = []
for i, r in enumerate(d):
    if r['decision'] != 'garder': continue
    e = (r.get('email') or '').strip()
    gen = ''
    if not e:
        m = EM.search(r.get('email_generique') or ''); gen = m.group(0) if m else ''
    li = r.get('linkedin_url') or ''
    if not (e or gen or li): continue
    if i not in msg: miss.append(i); continue
    o = dict(msg[i]); o.update(OVR.get(i, {}))
    slug, pitch, q, lab = C[r['campagne']]
    pr, nm = clean(r['prenom']), clean(r['nom'])
    av = r['campagne'].startswith('Avocats') or 'avocat' in (r.get('poste') or '').lower()
    sal = f"Maître {nm}" if av and nm else (f"Bonjour {pr}" if pr else 'Bonjour')
    att = f"À l'attention de {pr} {nm}, {r.get('poste','')}".strip(', ') if gen and nm else ''
    note = o.get('noteLinkedin', '')
    if not pr: note = note.replace('Bonjour {{firstName}},', 'Bonjour,'); o['vraieQuestion'] = o.get('vraieQuestion','').replace('Merci {{firstName}} pour', 'Merci pour')
    for k in ('noteLinkedin','vraieQuestion','accrocheEmail','objetEmail'):
        v = (note if k == 'noteLinkedin' else o.get(k, '')) or ''
        v = v.replace('{{firstName}}', pr).replace('{{ firstName }}', pr).replace('{{companyName}}', r['entreprise'])
        if k == 'noteLinkedin': note = v
        else: o[k] = v
    flag = ''
    t = (r.get('qualif_commentaire','') + ' ' + r.get('statut_verification','')).lower()
    if 'à vérifier' in t or 'a verifier' in t: flag = 'oui'
    corps = re.sub(r'^Bonjour[^,]{0,40},\s*', '', note)
    vq = re.sub(r'^Merci[^!]{0,40}pour la connexion\s*!\s*', '', o.get('vraieQuestion',''))
    acc = o.get('accrocheEmail','')
    if att: acc = f"Je me permets de vous écrire à l'attention de {pr} {nm}. " + acc
    rows[slug].append([e or gen, pr, nm, r['entreprise'], r.get('poste',''), li, r.get('telephone',''), corps,
                       vq, acc, o.get('objetEmail',''), pitch, q, lab,
                       r.get('score_revu') or r.get('score_priorite'), flag])
for slug, rs in rows.items():
    with open(f'{OUT}/{slug}.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(H); w.writerows(rs)
    print(slug, len(rs), 'note max:', max(len(x[7]) + 10 + len(x[1]) for x in rs), 'vides:', sum(not x[7] for x in rs), 'corps commençant par Bonjour:', sum(x[7].startswith('Bonjour') for x in rs), 'vq Merci:', sum(x[8].startswith('Merci') for x in rs))
print('sans message :', len(miss), miss[:20])
