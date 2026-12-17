# Brief enrichissement — Mon Spécialiste Auto (MSA) × Cely — 2026-12-17

## Contexte
MSA est une plateforme qui fournit des techniciens/mécaniciens indépendants vérifiés aux concessions automobiles
(renfort atelier : départs en formation, congés, postes non pourvus). On prospecte 4 groupes de distribution
(Jean Lain Mobilités, Amplitude Automobile, Groupe Mary, Tressol-Chabrier + PAROT). Cibles : Responsable
après-vente (RAV), Directeur après-vente (de plaque ou groupe), Chef d'atelier, Responsable carrosserie,
Directeur de site / de concession / de plaque. Pas de vendeurs, pas de commerciaux VN/VO, pas de réceptionnaires,
pas d'apprentis, pas de techniciens.

## Outils
1. FullEnrich `search_people` (GRATUIT, 10 résultats max/appel, champ metadata.total = nb total). Charge-le via
   ToolSearch "select:mcp__fullenrich__search_people". Découpe les requêtes pour tout récupérer :
   current_company_names (variantes du nom du groupe ET des sociétés titulaires) × current_position_titles
   (après-vente, apres vente, APV, SAV, atelier, carrosserie, directeur de site, directeur de concession,
   directeur de plaque, chef de site, responsable de site, service) × person_locations (villes/départements des
   sites). Continue jusqu'à avoir couvert le total ou que les requêtes ne renvoient plus de nouveaux profils.
   INTERDIT : export_contacts, enrich_bulk, enrich_search_contact (payants, 3 crédits seulement).
2. Sites web publics (curl -sL -A "Mozilla/5.0" ou l'agent web-fetch) : pages concessions / "notre équipe" /
   "contact" des sites du groupe et des sites de marque (ex. concessions.renault.fr, peugeot), pour trouver
   noms de chefs d'atelier/RAV/directeurs, e-mails publiés (nominatifs ou génériques type atelier@, apv@,
   sav.xxx@) et téléphones atelier. Vérifie aussi le FORMAT d'e-mail nominatif réellement utilisé par le groupe
   (cherche au moins un e-mail nominatif publié sur le domaine : mentions légales, communiqués, PDF, offres
   d'emploi). Note l'URL de preuve.
3. Ne JAMAIS inventer un nom, un poste, un e-mail, une URL. LinkedIn = uniquement l'URL renvoyée par FullEnrich
   ou trouvée sur une page. Le profil FullEnrich peut être daté : garde le titre tel quel.

## Rattachement
Pour chaque personne, essaie de la rattacher à un ou plusieurs sites du fichier sites_<groupe>.json (champ "row")
via la ville / la marque / la plaque citées dans son titre ou sa localisation. Si le rattachement est incertain,
laisse rows=[] et mets la plaque/ville dans "perimetre".

## Sortie (JSON, tableau) au chemin indiqué — réécris le fichier régulièrement
{groupe, prenom, nom, titre, niveau ("groupe"|"plaque"|"site"), perimetre (ville/plaque/marques), rows (liste
d'entiers), linkedin_url, localisation, source ("fullenrich" | URL), email_publie (ou ""), email_source (URL),
telephone_publie (ou ""), fiabilite_rattachement ("sûr"|"probable"|"incertain")}
Écris aussi au même endroit un fichier <groupe>_sites_web.json : [{row, email_site_publie, tel_atelier_publie,
email_generique_atelier, source}] pour les sites où tu trouves des coordonnées publiques par site.
Et <groupe>_format_email.json : {domaines:[...], format_observe, exemple, source_url} ou format_observe="" si non prouvé.

Réponse finale < 150 mots : nb de personnes, par niveau, nb de sites couverts, format e-mail prouvé ou non, problèmes.

## ⚠ CHANGEMENT DE MÉTHODE (demande de l'utilisateur) — PRIORITAIRE SUR CE QUI PRÉCÈDE
- N'appelle PLUS aucun outil FullEnrich. Les profils déjà récupérés peuvent rester, avec source "fullenrich".
- Méthode = navigateur / web public uniquement : curl -sL -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120"
  sur les sites du groupe (pages concessions, équipe, contact, mentions légales, recrutement), sites constructeurs
  (fiches distributeurs Renault/Peugeot/VW/Toyota… qui listent souvent le chef d'atelier ou le RAV), PagesJaunes,
  offres d'emploi (Indeed, HelloWork, Welcome to the Jungle : le recruteur ou le manager y est parfois nommé),
  presse régionale (nominations), WebSearch (sujets/entreprises, pas de recherche "personne par son nom" en boucle).
  LinkedIn : uniquement des URL vues dans des résultats de recherche ou sur une page (jamais construites).
- E-mails : publié > déduit d'un format RÉELLEMENT observé sur le même domaine (exemple + URL) > générique publié
  du site (atelier@, apv@, contact.ville@…). Note le type dans "email_type".
- Délivrabilité DNS : pour chaque domaine e-mail utilisé, vérifie MX, SPF, DMARC via
  curl -s "https://dns.google/resolve?name=DOMAINE&type=MX" (puis type=TXT pour SPF, name=_dmarc.DOMAINE&type=TXT).
  Ajoute dans chaque ligne : dns_mx, dns_spf (oui/non), dns_dmarc (oui/non), dns_verdict ("OK" / "PAS DE MX").
- Ajoute aussi "email_a_utiliser" et "email_type" (publié / déduit (motif observé sur X) / générique) dans *_people.json,
  et pour chaque site de *_sites_web.json.
