"""Construit m2_seminaire.json à partir de l'export de la campagne Lemlist « Transformation du droit ».
Usage : python3 -I make_seminaire.py <seminaire_emails.txt>  (format email|prénom|nom|entreprise|poste|tél)"""
import sys, json, re, subprocess
SRC = sys.argv[1]
CHECK = '/tmp/claude-0/s/099381151136/scratchpad/scripts/check.py'
PERSO = {'gmail.com','hotmail.com','hotmail.fr','outlook.fr','orange.fr','wanadoo.fr','protonmail.ch','yahoo.fr'}
# Hors cible : étudiants, administration, étranger hors cible, éditeurs / legaltech (concurrents ou fournisseurs), EC (en pause)
DROP_DOM = {'eleve-efb.fr','uit.ac.ma','justice.gouv.fr','madaef.ma','lefebvre-dalloz.fr','juripredis.com',
            'juristiadata.com','shiftlegal.co','juridilab.com','kalliope-law.com','regorus.com','implid.com'}
DROP_MAIL = {'servisoft@servisoft.be','fotobymira@gmail.com','peaceandcharity01@gmail.com'}
CONSEIL = {'venturisconsulting.com','vaduoconsulting.com','servisoft.be','magellan-network.com','fides-solutions.fr',
           'mysoft.fr','xelya.com','prudo.fr'}
ENTREPRISE = {'vetoquinol.com','framatome','logitrade.fr','fr.christianlouboutin.com','ekimetrics.com','assurance-outremer.fr','aacc.fr'}
def cap(s): return '-'.join(p.capitalize() for p in s.split('-'))
out = []
for line in open(SRC, encoding='utf-8'):
    f = (line.rstrip('\n').split('|') + ['']*6)[:6]
    email, pr, nm, ent, poste, tel = [x.strip() for x in f]
    email = email.lower()
    if not email or email in DROP_MAIL: continue
    dom = email.split('@')[1]
    if dom in DROP_DOM: continue
    perso = dom in PERSO
    deduit_nom = False
    if not (pr and nm):
        m = re.fullmatch(r'([a-z]+(?:-[a-z]+)?)[._]([a-z]+(?:-[a-z]+)?)', email.split('@')[0])
        if m and not perso and len(m.group(1)) > 1:
            pr, nm = cap(m.group(1)), cap(m.group(2)); deduit_nom = True
    chk = subprocess.run(['python3','-I',CHECK] + ([f'{pr} {nm}'] if pr and nm else []) + [email],
                         capture_output=True, text=True).stdout
    if 'EXCLU' in chk: continue
    if not ent and not perso: ent = dom.rsplit('.',1)[0]
    txt = f'{dom} {ent} {poste}'.lower()
    if dom in CONSEIL: typ = 'conseil'
    elif 'avocat' in txt or 'law' in txt or dom.endswith('-avocats.com') or 'avocats' in dom: typ = 'avocat'
    elif any(dom.endswith(d) or d in txt for d in ENTREPRISE) or 'legal counsel' in txt: typ = 'entreprise'
    else: typ = 'inconnu'
    intro = 'Vous faisiez partie des inscrits au séminaire Transformations du droit. '
    acc = {
     'avocat': intro + "Avec Hexagone AI, un pacte d'associés passe dans ChatGPT ou Claude en « Société A, Client B » : la pseudonymisation se fait sur votre poste, rien d'identifiant ne sort. Voulez-vous le voir sur un de vos dossiers ?",
     'entreprise': intro + "En complément de Copilot, Hexagone AI pseudonymise localement contrats et données clients avant tout envoi à un LLM, sans rien installer côté cloud. Est-ce un sujet chez vous ?",
     'conseil': intro + "Hexagone AI est une brique de pseudonymisation locale et réversible pour utiliser ChatGPT, Claude ou Copilot sur des données confidentielles. Cela pourrait-il compléter vos missions auprès de clients réglementés ?",
     'inconnu': intro + "Hexagone AI permet d'utiliser ChatGPT, Claude ou Copilot sur des documents confidentiels : les noms deviennent « Société A, Client B » sur votre poste avant l'envoi. Est-ce un usage qui vous parle ?",
    }[typ]
    score = 'A' if typ in ('avocat','entreprise') and pr else 'B' if pr or not perso else 'C'
    out.append({
     'cible': {'avocat':1,'entreprise':4,'conseil':3,'inconnu':0}[typ], 'entreprise': ent, 'site_web': '' if perso else f'https://{dom}',
     'taille':'', 'ville':'', 'specialite_secteur': poste, 'prenom': pr, 'nom': nm, 'poste': poste,
     'linkedin_url':'', 'email': email, 'email_generique':'', 'format_email_suppose':'',
     'signal': 'Inscrit(e) au séminaire Transformations du droit (liste Hexagone AI).',
     'source_signal': 'Lemlist Hexagone AI, campagne « Transformation du droit »',
     'source_contact': 'Inscription au séminaire (e-mail fourni par le participant)',
     'perso_angle':'', 'score_priorite': score,
     'statut_verification': 'vérifié' if not deduit_nom else 'déduit',
     'date_recherche':'2026-12-15', 'campagne':'Séminaire Transformations du droit',
     'maturite_ia':'', 'outils_ia_cites':'', 'douleur_confidentialite':'', 'perso_faits':'',
     'accroche': acc,
     'qualif_commentaire': ('Adresse personnelle, nom inconnu : message sans prénom. ' if perso and not pr else '')
        + ('Prénom et nom lus dans l\'adresse e-mail. ' if deduit_nom else '') + f'Profil : {typ}.',
     'score_revu': score, 'telephone': tel})
json.dump(out, open('m2_seminaire.json','w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(out), Counter(o['score_revu'] for o in out), Counter(o['qualif_commentaire'].split('Profil : ')[1] for o in out))
