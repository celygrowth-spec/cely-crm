# Brief enrichissement M2 : trouver la meilleure accroche par contact (2026-12-16)

Lis d'abord ../work/SPEC.md (le client Hexagone AI, règles absolues). Tu reçois un fichier d'entrée `mois2/work/enrich/in_XX_*.json`. Tu ne changes pas la liste : tu ENRICHIS chaque ligne et tu écris `mois2/work/enrich/out_XX.json` (même numéro).

## Hexagone AI en une phrase
Utiliser ChatGPT, Claude ou Copilot sur des documents confidentiels : les noms, montants et adresses sont pseudonymisés sur le poste (ou les serveurs) du client avant l'envoi, puis réinsérés dans la réponse. 100 % local, fonctionne hors ligne, 97,9 % de rappel sur le benchmark PII-IndexBench. Pilote 3 licences à 99 €.

## Ce qui a fait répondre au mois 1 (le modèle à suivre)
Une accroche = **un fait réel et récent sur la personne ou son entreprise** + **le pont concret vers son document sensible**. Exemples qui marchent :
- « Votre page "AI Use" encadre Legora et Copilot avec hébergement UE. En complément, une pseudonymisation locale ferait que ces outils ne voient que "Société A / Client B"… »
- « Vous avez décrypté l'ordonnance Anthropic sur le fair use… pouvez-vous confier la pièce à Claude sans que le nom de la marque sorte ? »
- « Avec Copilot qui arrive dans Outlook et Teams après Secure GPT, les données d'assurés circulent dans plus d'outils. »
- « Sur un dossier de biens à double usage, envoyer la nomenclature et le nom du client à ChatGPT est inenvisageable. »
À éviter : les généralités (« l'IA transforme le droit »), la flatterie, « nos clients », tout chiffre ou fait non sourcé.

## Où chercher (dans cet ordre, 12 derniers mois en priorité)
1. **Ce que la personne a dit ou écrit** : tribune, article signé, interview, podcast, intervention en conférence (Legal Tech Days, Transformations du droit, Assises, VivaTech, Big Data & AI Paris, Cercle Montesquieu, AFJE, ACE, IAPP…), prix ou classement (Leaders League, Décideurs Juridiques, Trophées du Droit, palmarès des DJ), livre, enseignement.
2. **Ce que fait son entreprise ou son cabinet avec l'IA** : charte IA, déploiement de Copilot / ChatGPT Enterprise / Claude / Mistral / outil interne, offre d'emploi « legal ops », « IA », « data », appel d'offres, communiqué 2025-2026, opération récente (deal, levée, acquisition, contentieux médiatisé, nouveau produit).
3. **La douleur confidentialité propre au métier** : données de santé, secret bancaire, défense, données d'assurés, dossiers M&A sous NDA, données RH, secret des affaires, secret professionnel de l'avocat.
Sources : site officiel (pages actualités, presse, carrières, politique de confidentialité, mentions IA), presse pro (village-justice, lemondedudroit, actu-juridique, decideurs-juridiques, LJA, Les Echos, maddyness, journaldunet, usine-digitale, L'Argus, Option Finance), podcasts, programmes de conférences.

## Règles
- Ne JAMAIS inventer un fait, une citation, une date, une URL. Chaque fait = une URL réellement ouverte (curl) ou vue en résultat WebSearch. Citations mot pour mot, entre « », seulement si lues.
- Pas de LinkedIn (ni fetch ni recherche de profil). WebSearch ne cherche pas une personne par son nom seul : combine nom + entreprise + sujet (« Prénom Nom » IA, « Entreprise » Copilot, « Entreprise » intelligence artificielle juridique…). **MAX 20 WebSearch** (quota partagé entre plusieurs agents) : mutualise par entreprise.
- Accès web : `curl -sL -m 25 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120" URL`, HTML lu avec `python3 -I`. Fichiers temporaires dans `/tmp/claude-0/s/099381151136/scratchpad/<ton_nom>/`. Pas de WebFetch disponible : si un site est en JavaScript, passe à une autre source.
- Si rien de nominatif n'est trouvé, un fait sur l'entreprise suffit ; si rien du tout, garde l'exemple concret du métier, mais rends-le plus précis que l'actuel (type de document réel, secteur réel de l'entreprise).
- Réseau FLIT : n'écris PAS la mention FLIT / Albéric dans l'accroche (elle est ajoutée dans le corps de l'e-mail).
- Grands comptes : angle « en complément de Copilot / de votre IA interne », on-premise, hors ligne.
- Intégrateurs : angle partenariat (brique à intégrer dans leurs projets clients réglementés).
- Warm LinkedIn : message LinkedIn, ton direct, ≤ 40 mots, commence par un fait sur la personne ou l'entreprise.
- Si tu découvres que la personne a quitté l'entreprise, ou que l'entreprise est concurrente / éditrice d'outil d'anonymisation, indique-le (« À RETIRER : … »).

## Sortie : `out_XX.json`, tableau d'objets avec EXACTEMENT ces clés (strings)
- `id` (copié tel quel, nombre)
- `perso_faits` : 1 à 4 faits « fait précis (mois année) — URL » séparés par " ‖ ". "" si rien trouvé.
- `signal` : le fait le plus fort, en une phrase.
- `source_signal` : son URL.
- `maturite_ia` : "0" / "1" (parle d'IA) / "2" (utilise un outil nommé) / "3" (déploie / construit une IA), + " — " + justification.
- `outils_ia_cites` : outils IA nommés publiquement ("" sinon).
- `douleur_confidentialite` : la tension concrète IA / confidentialité chez ce prospect (sourcée, sinon « (déduit du métier) »).
- `accroche` : nouvelle accroche, vouvoiement, ≤ 45 mots (≤ 40 pour Warm), fondée uniquement sur perso_faits ou sur l'exemple concret du métier, qui fait le pont vers Hexagone.
- `score_revu` : A (signal IA nominatif ou entreprise fort + décideur + douleur claire) / B (signal entreprise ou exemple métier fort) / C (rien de spécifique).
- `qualif_ajout` : 1 phrase : ce qui a changé, corrections (« Corrigé : … »), ou « À RETIRER : raison ». "" sinon.
Réécris le fichier toutes les ~5 lignes (json.dump ensure_ascii=False, indent=1). N'écris que ton fichier. Pas de git.

## Réponse finale (< 200 mots)
Nb de lignes traitées, nb avec un fait nominatif / un fait entreprise / exemple métier seulement, scores qui montent / descendent, lignes « À RETIRER », et les 5 meilleures accroches (prospect + accroche).
