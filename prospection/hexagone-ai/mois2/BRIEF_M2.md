# Brief mois 2 — Hexagone AI (recherche du 2026-12-15)

Lis d'abord ../work/SPEC.md (règles absolues : ne JAMAIS inventer une personne, un poste, un e-mail, une URL ; une source réelle par ligne) et ../work/BRIEF_PERSO.md (champs de personnalisation).

## Ce que le mois 1 a appris (à appliquer)
- La cible qui répond : **avocats d'affaires, cabinets de 10 à 50 avocats, associés M&A / corporate / private equity / fiscal / PI-IT**. 2 démos sur cette cible.
- Ce qui fait répondre : une accroche tirée d'un **signal réel** (post, article, conférence) ET **l'exemple concret propre à la spécialité** (ex. M&A : « votre pacte d'associés, Claude ne le voit qu'en "Société A, Client B" »).
- Les grands groupes répondent « déjà équipés (Copilot / outil interne) » → pour eux l'angle est **l'anonymisation on-premise / hors ligne**, en complément de Copilot.
- Experts-comptables : en pause (ne pas en chercher).

## Exclusion OBLIGATOIRE (avant d'écrire une ligne)
`python3 -I /tmp/claude-0/s/099381151136/scratchpad/scripts/check.py "Prénom Nom" adresse@domaine.fr`
→ si « EXCLU » (déjà contacté au mois 1, déjà en échange avec Mariia, déjà client / utilisateur / en test d'Hexagone, ou cabinet client), n'ajoute pas la personne. Ne copie jamais la liste d'exclusion ailleurs. Vérifie aussi que la personne n'est pas déjà dans un autre fichier ../mois2/work/*.json.
Exclusions SPEC : Centrius, Cyplom, Ramure, Parallel Avocats, IntentIA (+ Axiome), éditeurs legaltech et concurrents (Anonym-IA, Lexanon, LexTandem, Sosie, Nonimo, Anoni, LaGomme, AnonymFiles, Docult, JurIAdoc, Jimini, Ordalie, Doctrine, Legaia, LAWXER, Zevra/Lexform), institutions.

## Méthode
- Sites publics (curl `-sL -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120"`, WebFetch pour le JavaScript). Pas de fetch LinkedIn, pas d'enrichisseur.
- WebSearch : interdit de chercher une PERSONNE par son nom (l'outil refuse) ; cherche des sujets, classements, entreprises, événements. Max 25 WebSearch par agent.
- Avocats parisiens : API publique du Barreau de Paris (`https://www.avocatparis.org/api/annuaire/recherche?nom=NOM` puis `.../api/annuaire/avocat?cnbf=<identifiant url-encodé>`), ≤ 1 requête / s. Ignore les adresses @avocat-conseil.fr numérotées et les gmail/hotmail.
- **E-mail obligatoire** sauf mention contraire de ta mission : publié > déduit d'un motif RÉELLEMENT observé sur le domaine (adresse observée + URL citées) > générique publié.

## Sortie
Le fichier JSON indiqué dans ta mission (tableau d'objets), avec EXACTEMENT les clés de SPEC.md + : campagne, maturite_ia, outils_ia_cites, douleur_confidentialite, perso_faits (faits datés + URL, séparés par " ‖ "), accroche (≤ 45 mots, vouvoiement, fondée sur un fait réel OU sur l'exemple concret de la spécialité — jamais de généralité non prouvable ni de « nos clients »), qualif_commentaire, score_revu (= score_priorite ; A = signal IA nominatif + décideur ; B = signal du cabinet/de l'entreprise ou exemple de spécialité fort ; C = décideur vérifié sans signal), telephone (seulement s'il est publié sur le site officiel, sinon ""). date_recherche "2026-12-15". Réécris le fichier toutes les ~5 lignes. Pas de commit.
Réponse finale (< 150 mots) : nb ajoutés, A/B/C, e-mails publiés / déduits / génériques, 3 meilleures accroches, problèmes.
