# PASSE 3 — MSA — combler les trous restants (2026-12-17)
Lis BRIEF.md puis BRIEF2.md : mêmes règles (rien inventé, FullEnrich search_people seul autorisé = gratuit,
tout autre outil FullEnrich INTERDIT, LinkedIn jamais construit, DNS via dns.google).
Ton fichier gaps_<groupe>.json liste chaque site encore imparfait et ses "besoins" :
- "aucun contact" → trouver un décideur du site (RAV, chef d'atelier, resp. carrosserie, directeur de site).
- "contact seulement niveau plaque/groupe" ou "rattachement probable/incertain" → trouver la personne DU SITE
  (même ville + même marque) et la rattacher en "sûr" ; preuve : titre LinkedIn citant ville/marque, page du site,
  annuaire lesgarages.fr, fiche constructeur, presse.
- "pas de LinkedIn" → retrouver le profil (search_people par nom + entreprise).
- "e-mail générique" → e-mail publié, ou format prouvé (voir *_format_email*.json), ou nom complet manquant.
Sources utiles : FullEnrich search_people découpé finement (person_locations = la ville exacte du site,
current_position_titles variés, current_company_names = nom de la concession/marque/société titulaire du fichier
sites_<groupe>.json), lesgarages.fr, idgarages, fiches constructeurs, Google Maps/PagesJaunes, presse régionale.
Pour la personnalisation à venir, remplis "perso_faits" quand tu vois un fait daté (nomination, ancienneté,
offre d'emploi atelier du site, post, presse) avec URL.
Sortie : out/<groupe>3_people.json (nouvelles personnes + mises à jour avec mêmes prenom/nom ; mets rows et
fiabilite_rattachement à jour), et out/<groupe>3_sites_web.json si nouvelles coordonnées site.
Réponse finale < 120 mots : besoins résolus / total, sites encore sans personne et pourquoi.
