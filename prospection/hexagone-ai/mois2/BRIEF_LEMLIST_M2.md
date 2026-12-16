# Brief : messages ultra-personnalisés pour Lemlist (2026-12-16)

Tu reçois `mois2/work/lemlist/in_N.json` (contacts déjà enrichis : signal, perso_faits, accroche, douleur…). Tu écris `mois2/work/lemlist/out_N.json`. **Aucune recherche web** : tu rédiges uniquement à partir des champs fournis. N'invente aucun fait.

## Ce qui marche chez Hexagone AI (stats Lemlist réelles)
Les campagnes à 22-56 % de réponse sont TOUTES sur LinkedIn, avec un **déclencheur partagé** et une **question curieuse, sans argumentaire**. Modèles qui ont marché (à imiter, ton de Mariia, fondatrice) :
- Invitation : « Bonjour {{firstName}}, j'ai vu votre réaction au post de Jimmy Hababou sur Claude. Curieuse : est-ce que l'anonymisation des données client avant d'utiliser Claude est un sujet pour vous au cabinet ? » (23 % de réponse)
- Invitation : « Bonjour {{firstName}}, merci pour votre intervention à l'European Legal Sovereignty Day. Je suis fondatrice d'Hexagone AI (pseudo-anonymisation pour l'IA) et j'aimerais échanger sur votre vision du sujet ! » (56 %)
- Après acceptation : « Vraie question : quand vous voulez faire tourner Claude ou ChatGPT sur un dossier, l'anonymisation des pièces (noms, montants, identifiants), c'est un problème concret pour vous ? Ou vous évitez tout simplement ces outils sur les docs sensibles ? J'essaie de comprendre comment les avocats gèrent ça en vrai. »
Les e-mails longs avec argumentaire ont fait 4-7 % : on n'en veut plus.

## Ce que tu écris pour CHAQUE contact (clés exactes)
- `id` : copié tel quel.
- `noteLinkedin` : note d'invitation, **≤ 190 caractères espaces compris** (limite LinkedIn 200), commence par « Bonjour {{firstName}}, » (garde ce texte littéral). Structure : 1 fait précis tiré de `signal` / `perso_faits` / `accroche` (le plus personnel possible : ce que la personne a dit/écrit/fait, sinon l'actu IA de son entreprise, sinon le document concret de son métier) + « Curieuse : … ? » (question sur l'anonymisation / la confidentialité des données avant l'IA, adaptée à son contexte). Zéro argumentaire, zéro nom de produit sauf si indispensable.
  - Réseau FLIT : commence par « Bonjour {{firstName}}, Albéric Sakon (head of legal chez nous) est au FLIT comme vous. » puis fait court + question. Toujours ≤ 190 caractères : sois très concis sur le fait.
  - Séminaire : « Bonjour {{firstName}}, nous étions tous deux inscrits à Transformations du droit. » puis question courte. Si `prenom` est vide, écris « Bonjour, » au lieu de « Bonjour {{firstName}}, ».
  - Warm LinkedIn : déjà connectés : écris quand même la note (elle sert de 1er message) ≤ 190 caractères, sans « nous sommes en relation ».
- `vraieQuestion` : message LinkedIn après acceptation, ≤ 450 caractères, commence par « Merci {{firstName}} pour la connexion ! » (ou « Merci pour la connexion ! » si prénom vide). Une « vraie question » ancrée dans SON contexte (son document sensible réel, son outil IA cité, son secteur), puis « J'essaie de comprendre comment [les avocats d'affaires / les directions juridiques / les DSI / les intégrateurs…] gèrent ça en vrai. » Pas de lien, pas de démo, pas de prix.
- `accrocheEmail` : 1er paragraphe d'e-mail (pour ceux qu'on ne joint pas sur LinkedIn), ≤ 45 mots, vouvoiement : le fait le plus fort + le pont concret vers la pseudonymisation locale + finit par une question. Peut reprendre `accroche` en la resserrant et en finissant par une question.
- `objetEmail` : objet d'e-mail ≤ 7 mots, minuscules sauf noms propres, spécifique au contact (ex. « Sogeclair / Akkodis et Claude », « Copilot chez Generali et les sinistres »). Pas de point d'exclamation.

## Règles
- Vouvoiement. Pas de flatterie, pas de « nos clients », pas de chiffre ou fait absent des champs fournis. Une citation n'est reprise que si elle est entre « » dans les champs.
- Ne mentionne jamais un fait marqué « à vérifier », « vu en résultat de recherche » ou incertain dans les champs : prends alors l'actu entreprise ou le métier.
- Compte les caractères avec Python (`len()`) et corrige tout dépassement avant d'écrire.
- Réécris ton fichier toutes les ~20 lignes. N'écris que ton fichier, pas de git.
- Réponse finale (< 120 mots) : nb de contacts, nb de notes avec fait nominatif, et tes 3 meilleures notes.
