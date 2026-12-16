"""Construit Hexagone_AI_leads_M2.xlsx + mois2/campagnes/*.csv à partir de m2_consolide.json et dns_cache_m2.json."""
import json, os, re, csv, sys, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'work'))
from dns_check import email_domain
ALL = json.load(open(f'{HERE}/m2_consolide.json')); DNS = json.load(open(f'{HERE}/dns_cache_m2.json'))
CAMPS = [("Avocats d'affaires", '1_avocats_affaires'), ('Directions juridiques · réseau FLIT', '2_dj_reseau_flit'),
         ('Directions juridiques (nos listes)', '3_dj_nos_listes'), ('Grands comptes on-premise', '4_grands_comptes'),
         ('Intégrateurs IA (partenaires)', '5_integrateurs_ia'), ('Séminaire Transformations du droit', '6_seminaire'),
         ('Warm LinkedIn', '7_warm_linkedin')]
EM = re.compile(r"[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
def clean_name(s):
    s = re.split(r'\s[-–|]\s|,', s or '')[0]
    return re.sub(r'[^\w\s\'\-\.]', '', s).strip()
def email_info(r):
    e = (r.get('email') or '').strip(); f = (r.get('format_email_suppose') or '').lower()
    g = EM.search(r.get('email_generique') or '')
    if e:
        if r['fichier'] == 'seminaire': return e, 'Fourni à l\'inscription'
        if r['fichier'] == 'flit': return e, 'Fourni (adhésion FLIT)'
        if f.startswith('déduit') or f.startswith('deduit') or r.get('statut_verification','').startswith('déduit') and 'publi' not in f:
            return e, 'Nominatif déduit (motif observé)'
        return e, 'Nominatif publié'
    if g: return g.group(0), 'Générique'
    return '', 'LinkedIn uniquement' if r.get('linkedin_url') else 'Aucun canal (à enrichir)'
def flag(r, dns):
    t = ' '.join([r.get('statut_verification',''), r.get('qualif_commentaire',''), r.get('format_email_suppose','')]).lower()
    out = []
    if dns.startswith('PAS'): out.append('Domaine sans MX : ne pas envoyer')
    if 'à vérifier' in t or 'a verifier' in t or 'à confirmer' in t: out.append('Point à vérifier (voir commentaire)')
    if 'hypoth' in t: out.append('Adresse = hypothèse')
    if r['fichier'] == 'flit' and r.get('statut_verification') == 'déduit': out.append('Vérifier qu\'il/elle est toujours en poste (liste FLIT ancienne)')
    return ' · '.join(out)
rows = []
for r in ALL:
    if r['decision'] != 'garder': continue
    e, et = email_info(r); d = email_domain(r); dns = DNS.get(d, {}).get('dns_verdict', '') if e else ''
    rows.append({'Campagne': r['campagne'], 'Score': r.get('score_revu') or r.get('score_priorite'),
        'Prénom': clean_name(r['prenom']), 'Nom': clean_name(r['nom']), 'Poste': r['poste'], 'Entreprise': r['entreprise'],
        'Ville': r.get('ville',''), 'Spécialité / secteur': r.get('specialite_secteur',''),
        'E-mail à utiliser': e, 'Type d\'e-mail': et, 'Délivrabilité (DNS)': dns or ('—' if not e else 'non testé'),
        'LinkedIn': r.get('linkedin_url',''), 'Téléphone': r.get('telephone',''), 'Accroche (1er message)': r.get('accroche',''),
        'Signal': r.get('signal',''), 'Source du signal': r.get('source_signal',''), 'Source du contact': r.get('source_contact',''),
        'Statut de vérification': r.get('statut_verification',''), 'À vérifier avant envoi': flag(r, dns),
        'Commentaire de qualification': r.get('qualif_commentaire',''), 'Autres signaux': r.get('autres_signaux',''),
        'Maturité IA': r.get('maturite_ia',''), 'Outils IA cités': r.get('outils_ia_cites',''),
        'Faits de personnalisation (sources)': r.get('perso_faits',''), 'Douleur confidentialité': r.get('douleur_confidentialite','')})
order = {c: i for i, (c, _) in enumerate(CAMPS)}
rows.sort(key=lambda x: (order.get(x['Campagne'], 9), x['Score'] or 'Z', x['Entreprise'] or ''))
HEAD = list(rows[0].keys())
AR = Font(name='Arial', size=10); ARB = Font(name='Arial', size=10, bold=True); HF = Font(name='Arial', size=10, bold=True, color='FFFFFF')
NAVY = PatternFill('solid', fgColor='1F3864'); SC = {'A': 'C6EFCE', 'B': 'FFEB9C', 'C': 'F4CCCC'}
WR = Alignment(wrap_text=True, vertical='top'); TOP = Alignment(vertical='top'); BD = Border(bottom=Side(style='thin', color='D9D9D9'))
WID = {'Campagne': 24, 'Score': 7, 'Prénom': 13, 'Nom': 16, 'Poste': 28, 'Entreprise': 22, 'E-mail à utiliser': 32, "Type d'e-mail": 20,
       'Délivrabilité (DNS)': 16, 'LinkedIn': 22, 'Accroche (1er message)': 70, 'Signal': 45, 'Commentaire de qualification': 50, 'Faits de personnalisation (sources)': 60, 'Douleur confidentialité': 40, 'À vérifier avant envoi': 30}
WRAP = {'Faits de personnalisation (sources)', 'Douleur confidentialité', 'Accroche (1er message)', 'Signal', 'Commentaire de qualification', 'Poste', 'À vérifier avant envoi', 'Autres signaux'}
def sheet(ws, head, data):
    for j, h in enumerate(head, 1):
        c = ws.cell(1, j, h); c.font = HF; c.fill = NAVY; c.alignment = Alignment(wrap_text=True, vertical='center')
        ws.column_dimensions[get_column_letter(j)].width = WID.get(h, 18)
    for i, r in enumerate(data, 2):
        for j, h in enumerate(head, 1):
            c = ws.cell(i, j, r.get(h, '')); c.font = AR; c.border = BD; c.alignment = WR if h in WRAP else TOP
            if h == 'Score' and r.get(h) in SC: c.fill = PatternFill('solid', fgColor=SC[r[h]])
    ws.freeze_panes = 'D2'; ws.auto_filter.ref = f'A1:{get_column_letter(len(head))}{len(data)+1}'; ws.row_dimensions[1].height = 30
wb = Workbook(); syn = wb.active; syn.title = 'Synthèse'
ws = wb.create_sheet('Tous les contacts'); sheet(ws, HEAD, rows)
N = len(rows) + 1; col = {h: get_column_letter(i + 1) for i, h in enumerate(HEAD)}
for c, slug in CAMPS:
    sub = [r for r in rows if r['Campagne'] == c]
    sheet(wb.create_sheet(slug.split('_', 1)[1].replace('_', ' ')[:31].capitalize()), HEAD[1:], sub)
EX = [r for r in ALL if r['decision'] != 'garder']
we = wb.create_sheet('Écartés'); EH = ['Campagne', 'Prénom', 'Nom', 'Poste', 'Entreprise', 'Motif']
sheet(we, EH, [{'Campagne': r['campagne'], 'Prénom': clean_name(r['prenom']), 'Nom': clean_name(r['nom']), 'Poste': r['poste'],
                'Entreprise': r['entreprise'], 'Motif': r['motif_ecart']} for r in EX]); we.column_dimensions['F'].width = 70
# Synthèse en formules
syn['A1'] = 'Hexagone AI · Base de leads mois 2 (15/12/2026)'; syn['A1'].font = Font(name='Arial', size=14, bold=True)
syn['A2'] = 'Toutes les cellules chiffrées sont des formules sur l\'onglet « Tous les contacts ».'; syn['A2'].font = Font(name='Arial', size=9, italic=True)
SH = ['Campagne', 'Contacts', 'Score A', 'Score B', 'Score C', 'E-mail nominatif publié / fourni', 'E-mail nominatif déduit', 'E-mail générique', 'LinkedIn uniquement', 'À vérifier avant envoi']
for j, h in enumerate(SH, 1):
    c = syn.cell(4, j, h); c.font = HF; c.fill = NAVY; c.alignment = Alignment(wrap_text=True, vertical='center')
    syn.column_dimensions[get_column_letter(j)].width = 34 if j == 1 else 14
syn.row_dimensions[4].height = 45
R = lambda h: f"'Tous les contacts'!${col[h]}$2:${col[h]}${N}"
for i, (c, _) in enumerate(CAMPS, 5):
    syn.cell(i, 1, c).font = ARB
    f = [f'=COUNTIF({R("Campagne")},$A{i})'] + [f'=COUNTIFS({R("Campagne")},$A{i},{R("Score")},"{s}")' for s in 'ABC'] + [
        f'=COUNTIFS({R("Campagne")},$A{i},{R(chr(84)+"ype d"+chr(39)+"e-mail")},"Nominatif publié")+COUNTIFS({R("Campagne")},$A{i},{R("Type d"+chr(39)+"e-mail")},"Fourni*")',
        f'=COUNTIFS({R("Campagne")},$A{i},{R("Type d"+chr(39)+"e-mail")},"Nominatif déduit*")',
        f'=COUNTIFS({R("Campagne")},$A{i},{R("Type d"+chr(39)+"e-mail")},"Générique")',
        f'=COUNTIFS({R("Campagne")},$A{i},{R("Type d"+chr(39)+"e-mail")},"LinkedIn uniquement")',
        f'=COUNTIFS({R("Campagne")},$A{i},{R("À vérifier avant envoi")},"?*")']
    for j, v in enumerate(f, 2): syn.cell(i, j, v).font = AR
t = 5 + len(CAMPS); syn.cell(t, 1, 'TOTAL').font = ARB
for j in range(2, len(SH) + 1):
    L = get_column_letter(j); c = syn.cell(t, j, f'=SUM({L}5:{L}{t-1})'); c.font = ARB
syn.cell(t + 2, 1, 'Écartés au nettoyage').font = ARB; syn.cell(t + 2, 2, f"=COUNTA('Écartés'!A2:A{len(EX)+1})").font = AR
syn.cell(t + 3, 1, 'Experts-comptables : en pause (décision revue M1)').font = Font(name='Arial', size=9, italic=True)
wb.save(f'{OUT}/Hexagone_AI_leads_M2.xlsx')
# CSV Lemlist par campagne (seulement les contacts avec un canal)
os.makedirs(f'{OUT}/campagnes', exist_ok=True)
CH = ['email', 'salutation', 'ligne_attention', 'firstName', 'lastName', 'companyName', 'jobTitle', 'linkedinUrl', 'phone', 'accroche', 'score', 'email_type', 'a_verifier']
for c, slug in CAMPS:
    with open(f'{OUT}/campagnes/{slug}.csv', 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.writer(fh); w.writerow(CH)
        for r in rows:
            if r['Campagne'] != c or r["Type d'e-mail"].startswith('Aucun canal') or r['Délivrabilité (DNS)'].startswith('PAS'): continue
            av = c.startswith('Avocats') or 'avocat' in (r['Poste'] or '').lower()
            sal = (f"Maître {r['Nom']}" if av and r['Nom'] else f"Bonjour {r['Prénom']}" if r['Prénom'] else 'Bonjour')
            att = (f"À l'attention de {r['Prénom']} {r['Nom']}, {r['Poste']}".strip(', ') if r["Type d'e-mail"] == 'Générique' and r['Nom'] else '')
            w.writerow([r['E-mail à utiliser'], sal, att, r['Prénom'], r['Nom'], r['Entreprise'], r['Poste'], r['LinkedIn'], r['Téléphone'],
                        r['Accroche (1er message)'], r['Score'], r["Type d'e-mail"], r['À vérifier avant envoi']])
cnt = collections.Counter((r['Campagne'], r["Type d'e-mail"]) for r in rows)
for k, v in sorted(cnt.items()): print(k, v)
print(len(rows), 'contacts,', len(EX), 'écartés')
