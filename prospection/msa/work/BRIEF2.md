# Brief enrichissement PASSE 2 — MSA — objectif 100 % des sites (2026-12-17)
Lis d'abord BRIEF.md (contexte, cibles, format de sortie). Cette passe le COMPLÈTE.

## Objectif
Pour CHAQUE site (row) du fichier sites_<groupe>.json : au moins 1 décideur nommé (RAV / directeur APV /
chef d'atelier / resp. carrosserie / directeur de site), son URL LinkedIn, et le meilleur e-mail possible.
Commence par les sites encore sans contact : lis out/<groupe>_people.json (+ *2_people.json) et ne refais pas
ce qui existe (pas de doublon). Un même directeur de plaque peut couvrir plusieurs sites (rows multiples) si sa
plaque/ville le justifie.

## Outils autorisés
1. FullEnrich `search_people` UNIQUEMENT (gratuit, ToolSearch "select:mcp__fullenrich__search_people").
   INTERDITS : export_contacts, enrich_bulk, enrich_search_contact, export_companies (payants).
   Fais beaucoup d'appels découpés : variantes de nom d'entreprise (groupe, sociétés titulaires du fichier, noms
   de concessions ex. "Ford Troyes", "Renault Caen") × titres (après-vente, apres vente, APV, SAV, service,
   atelier, carrosserie, directeur, responsable de site, chef de site, concession) × person_locations (chaque
   ville/département de sites). Utilise metadata.total pour savoir combien il reste. Profils ex-salariés : vérifie
   que current company = le groupe.
   Pour un nom déjà connu SANS LinkedIn (ex. directeurs publiés sur maryautomobiles.fr), cherche-le par
   person_names + current_company_names pour récupérer son LinkedIn.
2. Web public (curl, WebSearch, agent web-fetch) : fiches constructeurs, pages équipe, offres d'emploi, presse.
   LinkedIn : uniquement URL renvoyée par FullEnrich ou vue sur une page/résultat. Jamais construite.

## E-mails
- Publié > déduit d'un format PROUVÉ sur le domaine (exemple nominatif réel + URL) > générique du site.
- Formats déjà prouvés : jeanlain.com = {initiale}{nom} (gdufosse@) ; tressol-chabrier.com = prenom.nom.
- Amplitude (amplitude-auto.com) et Mary (mary.fr / groupemary.fr / maryautomobiles.fr) : format NON prouvé →
  cherche activement une adresse nominative réelle : WebSearch "@amplitude-auto.com", "@mary.fr",
  "@groupemary.fr", PDF (tarifs, plaquettes, règlements de jeux-concours, mentions légales, CGV), communiqués,
  offres d'emploi, annuaires d'associations / clubs sportifs sponsorisés, marchés publics (BOAMP), comptes rendus
  de conseils municipaux. Si trouvé : note exemple + URL dans <groupe>_format_email2.json et applique-le.
- DNS : dns.google pour tout nouveau domaine.

## Sortie
out/<groupe>2_people.json (nouvelles personnes ET mises à jour : pour une personne existante, réécris-la avec les
champs complétés, même prenom/nom) — mêmes clés que BRIEF.md + email_a_utiliser, email_type, dns_*.
Facultatif mais utile pour la personnalisation à venir : "perso_faits" (faits datés + URL : nomination,
ancienneté, post, presse) — seulement si vu, sinon "".
Réécris le fichier tous les ~10 contacts. Réponse finale < 120 mots : sites couverts / total, LinkedIn trouvés,
format prouvé ou non, sites restant sans personne et pourquoi.
