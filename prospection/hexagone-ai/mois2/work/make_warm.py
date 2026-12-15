"""Construit m2_flit.json (réseau FLIT) et m2_warm.json (relations LinkedIn de Mariia jamais contactées, hors profils tech traités par les agents).
Entrées confidentielles lues dans le scratchpad (non versionnées)."""
import json, re, unicodedata, sys
S = sys.argv[1]
lo = lambda x: unicodedata.normalize("NFKD", x or "").encode("ascii", "ignore").decode().lower()
def base(**k):
    d = {"cible": 4, "entreprise": "", "site_web": "", "taille": "", "ville": "", "specialite_secteur": "", "prenom": "", "nom": "", "poste": "", "linkedin_url": "", "email": "", "email_generique": "", "format_email_suppose": "", "signal": "", "source_signal": "", "source_contact": "", "perso_angle": "", "score_priorite": "B", "statut_verification": "déduit", "date_recherche": "2026-12-15",
         "campagne": "", "relation_linkedin": "", "maturite_ia": "", "outils_ia_cites": "", "douleur_confidentialite": "", "perso_faits": "", "accroche": "", "qualif_commentaire": "", "score_revu": "B", "telephone": ""}
    d.update(k); return d
def angle(m, co):
    m = lo(m)
    if re.search(r"donnee|rgpd|privacy|eprivacy|dpo|sante", m):
        return ("Un prompt qui contient des données personnelles, c'est déjà un traitement : Hexagone les pseudonymise sur le poste avant ChatGPT, Claude ou Copilot, puis les remet dans la réponse. Les équipes de {co} gardent leurs outils, sans transfert.",
                "Données personnelles transmises à un LLM (RGPD, transferts hors UE).")
    if re.search(r"social|travail|rh", m):
        return ("Un dossier disciplinaire ou une rupture conventionnelle passés dans ChatGPT, ce sont des noms de salariés qui sortent : Hexagone les pseudonymise en local avant l'envoi, puis les réinsère dans la réponse. Utile chez {co} ?",
                "Données de salariés dans les prompts.")
    if re.search(r"propriete|pi |marque|brevet|ip", m + " "):
        return ("Un contrat de licence ou un dossier de contrefaçon soumis à Claude : avec Hexagone, le modèle ne voit que « Société A / Licencié B », la pseudonymisation se fait sur le poste. Est-ce un usage que vous encadrez chez {co} ?",
                "Secrets d'affaires et actifs de PI dans les prompts.")
    if re.search(r"compliance|conformite|penal|ethique", m):
        return ("Une enquête interne analysée avec un LLM, ce sont des noms et des témoignages : Hexagone les pseudonymise localement avant l'envoi à ChatGPT, Claude ou Copilot. Comment {co} encadre-t-il ces usages ?",
                "Enquêtes internes et données sensibles de conformité.")
    return ("Vos contrats passent-ils déjà par Copilot ou ChatGPT ? Avec Hexagone, le modèle ne voit qu'une version pseudonymisée sur le poste (« Société A, Client B »), puis les vrais noms reviennent dans la réponse. En complément de vos outils chez {co}.",
            "Contrats et données clients confidentielles envoyés aux LLM.")
F = json.load(open(S + "/flit/flit_selection.json"))
out = []
for o in F:
    co = o["entreprise"].strip().title() if o["entreprise"].isupper() else o["entreprise"].strip()
    acc, dl = angle((o["matiere1"] or "") + " " + (o["matiere2"] or "") + " " + o["poste"], co)
    recent = bool(re.search(r"2025|2026", o["inscription"] or ""))
    out.append(base(entreprise=co, site_web=o["email"].split("@")[1] if o["email"] else "", ville=o["ville"], specialite_secteur=", ".join(x for x in [o["matiere1"], o["matiere2"]] if x),
        prenom=o["prenom"].strip().title(), nom=o["nom"].strip().title(), poste=o["poste"], email=o["email"], telephone=o["telephone"],
        signal="Membre du FLIT network (juristes de la tech), comme Albéric Sakon, head of legal d'Hexagone AI.", source_signal="Annuaire FLIT network 2025 (transmis par Hexagone AI)",
        source_contact="Annuaire FLIT network 2025 (transmis par Hexagone AI), inscription : " + (o["inscription"] or "non datée"),
        statut_verification="vérifié" if recent else "déduit", campagne="Directions juridiques · réseau FLIT", relation_linkedin="Réseau FLIT (Albéric Sakon, head of legal d'Hexagone, en est membre)",
        maturite_ia="", douleur_confidentialite=dl, accroche="Albéric Sakon, notre head of legal, fait partie du FLIT network comme vous. " + acc.format(co=co),
        qualif_commentaire=("Poste déclaré dans l'annuaire FLIT ; inscription antérieure à 2025 : vérifier qu'il est toujours en poste. " if not recent else "") + ("Juriste unique de l'entreprise. " if lo(o["juriste_unique"]).startswith("oui") else ""),
        score_priorite="A" if o["priorite"] in (0, 1) else "B", score_revu="A" if o["priorite"] in (0, 1) else "B"))
json.dump(out, open("m2_flit.json", "w"), ensure_ascii=False, indent=1)
W = [w for w in json.load(open(S + "/excl/warm_pool.json")) if w["type"] != "grand compte tech"]
ACC = {"direction juridique": "Nous sommes en relation sur LinkedIn : je travaille sur Hexagone AI, qui permet aux juristes d'utiliser ChatGPT, Claude ou Copilot sur des contrats confidentiels, pseudonymisés en local avant l'envoi. Est-ce un sujet chez {co} ?",
       "avocat associé": "Nous sommes en relation sur LinkedIn : avec Hexagone AI, un pacte d'associés passe dans Claude en « Société A, Client B », la pseudonymisation se fait sur votre poste. Est-ce que l'IA est un sujet chez {co} ?",
       "intégrateur IA": "Nous sommes en relation sur LinkedIn : Hexagone AI est une brique de pseudonymisation locale et réversible pour les projets d'IA générative chez des clients réglementés. Un partenariat aurait-il du sens pour {co} ?"}
CIB = {"direction juridique": 4, "avocat associé": 1, "intégrateur IA": 3}
wout = [base(cible=CIB[w["type"]], entreprise=w["entreprise"], prenom=w["prenom"], nom=w["nom"], poste=w["poste"], linkedin_url=w["linkedin_url"],
        email=w["email_relation"] if w["email_relation"] and not re.search(r"@(gmail|hotmail|yahoo|outlook|icloud|me|orange|free|wanadoo)\.", w["email_relation"]) else "",
        source_contact="Profil LinkedIn (relation de Mariia, jamais contactée)", signal="Relation LinkedIn directe de Mariia (cofondatrice d'Hexagone AI).",
        campagne="Warm LinkedIn", relation_linkedin="Relation LinkedIn de Mariia, jamais contactée → message LinkedIn direct", accroche=ACC[w["type"]].format(co=w["entreprise"]),
        qualif_commentaire="Poste déclaré sur LinkedIn, non vérifié sur une source officielle.", score_priorite="B", score_revu="B") for w in W]
json.dump(wout, open("m2_warm.json", "w"), ensure_ascii=False, indent=1)
import collections
print("FLIT", len(out), collections.Counter(o["score_priorite"] for o in out), collections.Counter(o["statut_verification"] for o in out), "| warm", len(wout), collections.Counter(w["cible"] for w in wout))
print("ex:", out[0]["accroche"])
