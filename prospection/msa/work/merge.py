import json, os, sys, re, openpyxl
from collections import defaultdict, Counter
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
S = sys.argv[1]; OUT = sys.argv[2]; O = S + "/out/"
G = {"jean": "Jean Lain Mobilités", "amplitude": "Amplitude Automobile", "mary": "Groupe Mary", "tressol": "Tressol-Chabrier + PAROT"}
def load(f):
    p = O + f
    return json.load(open(p)) if os.path.exists(p) else []
people, siteweb, formats = [], {}, {}
for k in G:
    for f in (f"{k}_people.json", f"{k}2_people.json", f"{k}3_people.json"):
        for p in load(f):
            p["_g"] = G[k]; people.append(p)
    for f in (f"{k}_sites_web.json", f"{k}2_sites_web.json", f"{k}3_sites_web.json"):
        for s in load(f):
            r = int(s["row"]); cur = siteweb.get(r, {})
            # keep the richest: pass 2 overrides only non-empty values
            for kk, v in s.items():
                if v not in ("", None) or kk not in cur: cur[kk] = v
            siteweb[r] = cur
    fm = load(f"{k}_format_email.json")
    for suf in ("2", "3"):
        fm2 = load(f"{k}_format_email{suf}.json")
        if fm2: fm = dict(fm or {}, **fm2)
    if fm: formats[G[k]] = fm
# dedupe people by (groupe, prenom, nom)
seen = {}; 
for p in people:
    key = (p["_g"], (p.get("prenom") or "").strip().lower(), (p.get("nom") or "").strip().lower())
    if key in seen:
        q = seen[key]; q["rows"] = sorted(set(q.get("rows") or []) | set(p.get("rows") or []))
        q["rows_probables"] = sorted(set(q.get("rows_probables") or []) | set(p.get("rows_probables") or []))
        for kk, v in p.items():
            if v not in ("", None, []) and kk not in ("rows", "rows_probables"): q[kk] = v   # later pass overrides
    else: seen[key] = p
people = list(seen.values())
def left(p):
    n = (str(p.get("note") or "") + " " + str(p.get("fiabilite_rattachement") or "")).lower()
    return ("quitt" in n and "pas quitt" not in n) or bool(p.get("hors_cible"))
def prio(c):
    p, fia_r = c
    t = (p.get("titre") or "").lower()
    lvl = {"site": 0, "plaque": 1, "groupe": 2}.get(p.get("niveau"), 3)
    apv = 0 if re.search(r"apr[eè]s.?vente|apv|atelier|carrosserie|sav|service", t) else 1
    fia = {"sûr": 0, "probable": 1, "incertain": 2}.get(fia_r, 3)
    em = 0 if p.get("email_publie") else 1
    return (lvl, apv, fia, em)
by_row = defaultdict(list)
for p in people:
    if left(p): continue
    for r in p.get("rows") or []:
        by_row[int(r)].append((p, p.get("fiabilite_rattachement")))
    for r in p.get("rows_probables") or []:
        if r not in (p.get("rows") or []): by_row[int(r)].append((p, "probable"))
wb = openpyxl.load_workbook(S + "/base.xlsx"); ws = wb.active
H = [c.value for c in ws[1]]
NEW = ["[Enrichi] Contact APV / site", "[Enrichi] Fonction", "[Enrichi] Niveau", "[Enrichi] LinkedIn", "[Enrichi] E-mail à utiliser",
       "[Enrichi] Type d'e-mail", "[Enrichi] Fiabilité rattachement", "[Enrichi] Source contact",
       "[Enrichi] Contact 2", "[Enrichi] Fonction contact 2", "[Enrichi] E-mail contact 2", "[Enrichi] LinkedIn contact 2",
       "[Enrichi] Directeur publié (site groupe)", "[Enrichi] E-mail site / atelier publié", "[Enrichi] E-mail générique site",
       "[Enrichi] Tél. site publié", "[Enrichi] Tél. atelier publié", "[Enrichi] Tél. carrosserie publié", "[Enrichi] Source site",
       "[Enrichi] E-mail candidat à tester",
       "[Enrichi] DNS MX", "[Enrichi] SPF", "[Enrichi] DMARC", "[Enrichi] Verdict DNS", "[Enrichi] Statut enrichissement"]
base = len(H)
hdr_fill = PatternFill("solid", fgColor="E2EFDA")
for i, n in enumerate(NEW):
    c = ws.cell(1, base + 1 + i, n); c.font = Font(bold=True); c.fill = hdr_fill
stats = defaultdict(Counter)
for r in range(2, ws.max_row + 1):
    if not ws.cell(r, 4).value: continue
    grp = ws.cell(r, 4).value; grp = "Tressol-Chabrier + PAROT" if "Tressol" in grp else grp
    cc = sorted(by_row.get(r, []), key=prio); cands = [c[0] for c in cc]; fias = [c[1] for c in cc]; sw = siteweb.get(r, {})
    v = {}
    if cands:
        p = cands[0]
        v.update({0: f"{p.get('prenom','')} {p.get('nom','')}".strip(), 1: p.get("titre"), 2: p.get("niveau"), 3: p.get("linkedin_url"),
                  4: p.get("email_publie") or p.get("email_a_utiliser"), 5: "publié" if p.get("email_publie") else p.get("email_type"),
                  6: fias[0], 7: p.get("source") if str(p.get("source","")).startswith("http") or p.get("source")=="fullenrich" else p.get("source")})
        if len(cands) > 1:
            q = cands[1]
            v.update({8: f"{q.get('prenom','')} {q.get('nom','')}".strip(), 9: q.get("titre"), 10: q.get("email_publie") or q.get("email_a_utiliser"), 11: q.get("linkedin_url")})
    if sw:
        d = sw.get("directeur_publie")
        if d: v[12] = f"{d} ({sw.get('directeur_titre_publie','')})".replace(" ()", "")
        v[13] = sw.get("email_site_publie") or ""
        v[14] = sw.get("email_generique_atelier") or ("" if v.get(13) else (sw.get("email_a_utiliser") or ""))
        v[15] = sw.get("tel_site_publie") or sw.get("tel_concession_publie") or ""
        v[16] = sw.get("tel_atelier_publie") or ""; v[17] = sw.get("tel_carrosserie_publie") or ""
        v[18] = sw.get("source") or ""
        if not v.get(4):  # no named person: fall back to site e-mail
            pass
    dsrc = (cands[0] if cands else sw) or {}
    if cands and cands[0].get("email_deduit_candidat"): v[19] = cands[0]["email_deduit_candidat"]
    v[20] = dsrc.get("dns_mx", ""); v[21] = dsrc.get("dns_spf", ""); v[22] = dsrc.get("dns_dmarc", ""); v[23] = dsrc.get("dns_verdict", "")
    named = bool(cands) or bool(v.get(12)); nomin = bool(v.get(4)) and str(v.get(5) or "").startswith(("publié","déduit")); site_mail = bool(v.get(13) or v.get(14) or (v.get(4) and not nomin))
    v[24] = ("Contact nommé + e-mail nominatif" if nomin else "Contact nommé, e-mail générique" if named and site_mail
             else "Contact nommé sans e-mail" if named else "E-mail/tél. site seulement" if (site_mail or v.get(15) or v.get(16)) else "Rien trouvé")
    for i, val in v.items():
        if val not in (None, ""): ws.cell(r, base + 1 + i, val)
    st = stats[grp]; st["sites"] += 1; st["nommé"] += named; st["e-mail nominatif"] += nomin
    st["e-mail site/générique"] += site_mail; st["tél atelier"] += bool(v.get(16)); st["linkedin"] += bool(v.get(3))
    st[v[24]] += 1
    st["contact du site (sûr)"] += bool(cands) and v.get(2) == "site" and v.get(6) == "sûr"
for i in range(len(NEW)): ws.column_dimensions[get_column_letter(base + 1 + i)].width = 24
ws.title = "Base enrichie"
# Contacts sheet
site_name = {r: ws.cell(r, 5).value for r in range(2, ws.max_row + 1)}
wc = wb.create_sheet("Contacts (1 ligne = 1 personne)")
CH = ["Groupe", "Prénom", "Nom", "Fonction", "Niveau", "Périmètre", "Sites rattachés", "Fiabilité rattachement", "LinkedIn",
      "E-mail à utiliser", "Type d'e-mail", "E-mail publié", "Source e-mail", "Téléphone publié", "Source", "Localisation", "Verdict DNS", "Faits pour personnalisation", "Remarque", "E-mail candidat à tester"]
wc.append(CH)
for c in wc[1]: c.font = Font(bold=True); c.fill = hdr_fill
for p in sorted(people, key=lambda p: (p["_g"], {"groupe": 0, "plaque": 1, "site": 2}.get(p.get("niveau"), 3), p.get("nom") or "")):
    wc.append([p["_g"], p.get("prenom"), p.get("nom"), p.get("titre"), p.get("niveau"), p.get("perimetre"),
               " ; ".join(str(site_name.get(int(r), r)) for r in (p.get("rows") or [])) + ((" | probables : " + " ; ".join(str(site_name.get(int(r), r)) for r in p["rows_probables"])) if p.get("rows_probables") else ""), ("NE PAS UTILISER (hors cible ou a quitté) — " if left(p) else "") + str(p.get("fiabilite_rattachement") or ""),
               p.get("linkedin_url"), p.get("email_publie") or p.get("email_a_utiliser"), "publié" if p.get("email_publie") else p.get("email_type"),
               p.get("email_publie"), p.get("email_source"), p.get("telephone_publie"), p.get("source"), p.get("localisation"), p.get("dns_verdict"), p.get("perso_faits") or "", p.get("note") or p.get("remarque") or "", p.get("email_deduit_candidat") or ""])
for i, w in enumerate([22, 14, 16, 36, 9, 30, 40, 12, 40, 32, 40, 28, 40, 16, 30, 18, 10, 60, 40], 1): wc.column_dimensions[get_column_letter(i)].width = w
wc.freeze_panes = "B2"; wc.auto_filter.ref = wc.dimensions
# Formats sheet
wf = wb.create_sheet("Formats e-mail & DNS")
wf.append(["Groupe", "Domaines", "Format nominatif observé", "Preuve", "Source", "Remarque"])
for c in wf[1]: c.font = Font(bold=True)
for g, fm in formats.items():
    wf.append([g, " | ".join(fm.get("domaines", [])) if isinstance(fm.get("domaines"), list) else fm.get("domaines"),
               fm.get("format_observe") or "NON PROUVÉ → e-mail générique", fm.get("exemple", ""), fm.get("source_url", ""),
               json.dumps({k: v for k, v in fm.items() if k not in ("domaines", "format_observe", "exemple", "source_url")}, ensure_ascii=False)[:600]])
for i, w in enumerate([24, 45, 40, 45, 50, 80], 1): wf.column_dimensions[get_column_letter(i)].width = w
# Synthese
wsy = wb.create_sheet("Synthèse", 0)
wsy.append(["Enrichissement MSA — 4 groupes — 17/12/2026 (web public + DNS, sans enrichisseur payant)"]); wsy["A1"].font = Font(bold=True, size=13)
wsy.append([])
cols = ["sites", "nommé", "contact du site (sûr)", "e-mail nominatif", "e-mail site/générique", "tél atelier", "linkedin"]
wsy.append(["Groupe", "Sites", "Sites avec contact nommé", "dont personne du site, rattachement sûr", "Sites avec e-mail nominatif", "Sites avec e-mail site/générique", "Sites avec tél. atelier", "Sites avec LinkedIn", "Personnes trouvées"])
for c in wsy[3]: c.font = Font(bold=True)
npers = Counter(p["_g"] for p in people)
for g in G.values():
    st = stats[g]; wsy.append([g] + [st[c] for c in cols] + [npers[g]])
tot = Counter(); [tot.update(s) for s in stats.values()]
wsy.append(["TOTAL"] + [tot[c] for c in cols] + [len(people)])
for c in wsy[wsy.max_row]: c.font = Font(bold=True)
wsy.column_dimensions["A"].width = 28
for k in "BCDEFGHI": wsy.column_dimensions[k].width = 18
wb.save(OUT)
print(json.dumps({g: dict(s) for g, s in stats.items()}, ensure_ascii=False, indent=1)); print("people", len(people), dict(npers))
