import json, glob, sys, os, csv, openpyxl, unicodedata
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
P, SRC, OUT, CSVDIR = sys.argv[1:5]
def key(a, b): 
    n = lambda x: unicodedata.normalize("NFKD", str(x or "")).encode("ascii", "ignore").decode().lower().strip()
    return (n(a), n(b))
perso = {}
for f in glob.glob(P + "/out_contacts_*.json"):
    for d in json.load(open(f)):
        perso[key(d.get("prenom"), d.get("nom"))] = d
wb = openpyxl.load_workbook(SRC)
ws = wb["Contacts (1 ligne = 1 personne)"]
H = [c.value for c in ws[1]]
NEW = ["Fait (accroche)", "URL du fait", "Date du fait / relevé", "Type de signal", "Force (1-3)", "Objet e-mail",
       "Accroche e-mail", "Question", "Note LinkedIn", "Angle de relance"]
F = ["fait", "fait_url", "fait_date", "type_signal", "force", "objet_email", "accroche_email", "question", "note_linkedin", "relance_angle"]
base = len(H); fill = PatternFill("solid", fgColor="FCE4D6")
for i, n in enumerate(NEW):
    c = ws.cell(1, base + 1 + i, n); c.font = Font(bold=True); c.fill = fill
    ws.column_dimensions[get_column_letter(base + 1 + i)].width = 60 if n in ("Accroche e-mail", "Note LinkedIn", "Fait (accroche)") else 22
hit = 0; rows_out = {}
for r in range(2, ws.max_row + 1):
    pr, no = ws.cell(r, 2).value, ws.cell(r, 3).value
    d = perso.get(key(pr, no))
    if not d or "NE PAS" in str(ws.cell(r, 8).value): continue
    hit += 1
    for i, f in enumerate(F):
        v = d.get(f)
        if v not in (None, ""): ws.cell(r, base + 1 + i, v).alignment = Alignment(wrap_text=True, vertical="top")
    row = {h: ws.cell(r, j + 1).value for j, h in enumerate(H)}
    g = row["Groupe"]
    rows_out.setdefault(g, []).append({
        "firstName": pr, "lastName": no, "companyName": g, "jobTitle": row.get("Fonction"), "email": row.get("E-mail à utiliser"),
        "emailType": row.get("Type d'e-mail"), "linkedinUrl": row.get("LinkedIn"), "site": d.get("site_principal") or row.get("Sites rattachés"),
        "objet": d.get("objet_email"), "accroche": d.get("accroche_email"), "question": d.get("question"), "noteLinkedin": d.get("note_linkedin"),
        "relance": d.get("relance_angle"), "fait": d.get("fait"), "faitUrl": d.get("fait_url"), "force": d.get("force")})
ws.freeze_panes = "D2"
wb.save(OUT)
os.makedirs(CSVDIR, exist_ok=True)
for g, rows in rows_out.items():
    fn = os.path.join(CSVDIR, "lemlist_" + g.split()[0].lower().replace("-", "_") + ".csv")
    with open(fn, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
print("contacts personnalisés", hit, "/", ws.max_row - 1, "perso dispo", len(perso))
print(Counter(str(d.get("force")) for d in perso.values()), Counter(d.get("type_signal") for d in perso.values()))
