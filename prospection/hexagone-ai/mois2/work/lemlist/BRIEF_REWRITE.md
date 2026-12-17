# Réécriture des messages « juristes d'entreprise » (retours de Mariia, 17/12/2026)

Tu réécris les messages Lemlist de juristes d'entreprise (directions juridiques, DPO, compliance) pour Hexagone AI.
Hexagone AI : les documents sont **pseudonymisés** sur le poste (ou on-premise) avant ChatGPT, Claude ou Copilot, puis les vrais noms sont réinsérés dans la réponse. L'expéditrice est Mariia Zameshina, cofondatrice (elle écrit à la 1re personne, au féminin : « Curieuse : … »).

## Les 3 retours de Mariia à appliquer
1. **Albéric** : on le désigne par son titre. Formule exacte pour la campagne `2_dj_reseau_flit` : « Albéric Sakon, notre directeur des affaires juridiques, est au FLIT comme vous. » (jamais « head of legal »). Pas de mention d'Albéric ni du FLIT hors campagne 2.
2. **Angle** : pour un juriste d'entreprise, on parle de **SON utilisation de l'IA en interne** (lui, son équipe juridique, son entreprise en tant qu'utilisatrice : Copilot ou ChatGPT Enterprise déployé, charte IA, IA interne, politique d'usage) et de **sa façon de gérer ses documents** (contrats fournisseurs/clients, NDA, DPA, précontentieux, dossiers RH, demandes RGPD, selon son poste). On ne parle **PAS des produits ou services IA que l'entreprise vend à ses clients** (ex. « PlayPlay propose avatars et voix IA » est à proscrire). Le secteur peut seulement servir à nommer le type de contrats qu'il gère (ex. contrats avec des laboratoires), toujours relié à son rôle.
3. **Vocabulaire** : jamais « anonymiser / anonymisé / anonymisation ». Toujours « pseudonymiser / pseudonymisé / pseudonymisation ».

## Règles de fond
- N'invente rien. Un fait cité (outil IA déployé en interne, charte, chiffre, partenariat) doit figurer dans `faits_sources`, `signal`, `autres_signaux`, `outils_ia_cites` ou dans le message `actuel`. Ne reprends un fait que s'il concerne l'usage INTERNE de l'IA (ex. « CGI a 4 000 utilisateurs ChatGPT Enterprise » : OK ; « BNP a prolongé son partenariat Mistral » : OK, usage interne).
- Si aucun fait d'usage interne n'existe, n'en fabrique pas : pars de son poste et des documents qu'il manipule, et pose la question sur l'usage de l'IA dans son équipe.
- Garde ce qui était déjà bon dans `actuel` (si le message parlait déjà de l'usage interne, ne change que le vocabulaire et le titre d'Albéric).
- Ton : simple, curieux, sans argumentaire, sans prix, sans lien, sans démo. Français correct, vouvoiement.
- Ne mets jamais de `{{...}}` dans les textes. N'écris pas de salutation (« Bonjour X, » et « Merci pour la connexion ! » sont ajoutés par le modèle Lemlist).

## Champs à produire
- `noteCorps` : note d'invitation LinkedIn, **≤ `note_max` caractères** (strict). Campagne 2 : commence par la phrase Albéric exacte, puis une question courte « Curieuse : … ? » sur son usage de l'IA. Campagnes 3 et 7 : un fait (usage interne) ou son rôle, puis « Curieuse : … ? ».
- `vqCorps` : message après acceptation, ≤ 420 caractères. Commence par « Vraie question : » puis une question concrète sur la façon dont lui/son équipe utilise (ou évite) l'IA sur ses documents sensibles, et finit par « J'essaie de comprendre comment [les directions juridiques / les DPO / les équipes conformité…] gèrent ça en vrai. »
- `accrocheEmail` : 1 à 3 phrases, ≤ 330 caractères : le fait interne ou son rôle, puis le cas d'usage (ses documents pseudonymisés sur son poste avant l'IA qu'il utilise, vrais noms réinsérés), puis une question.
- `objetEmail` : ≤ 60 caractères, sans majuscules partout, sans point d'exclamation, centré sur lui/ses documents/son usage de l'IA (pas sur les produits de l'entreprise).

## Sortie
Écris un fichier JSON (liste) : `[{"key": "...", "noteCorps": "...", "vqCorps": "...", "accrocheEmail": "...", "objetEmail": "..."}]`, une entrée par `key` d'entrée, toutes les clés présentes. Vérifie toi-même avec un petit script Python : longueurs (noteCorps ≤ note_max), absence de « anonymis » (insensible à la casse), absence de « head of legal » et de « {{ », phrase Albéric exacte en campagne 2.
