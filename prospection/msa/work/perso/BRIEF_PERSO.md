# Personnalisation ultra-précise — MSA (Mon Spécialiste Auto) — 2026-12-17

## Ce que vend MSA (à utiliser sobrement)
MSA Staff met à disposition des concessions des TECHNICIENS INDÉPENDANTS VÉRIFIÉS en renfort atelier
(mécanique, carrosserie, diagnostic, préparation…), pour quelques jours à plusieurs mois : poste non pourvu,
départ en formation constructeur, congés, pic de charge (campagnes de rappel), ouverture d'une nouvelle marque.
Faits publics (presse, à citer avec prudence, jamais comme argument principal) : travaille avec des concessions
Stellantis, Emil Frey France, groupe GCA ; soutien des ateliers sur le rappel airbags Takata ; ouvert Belgique,
Luxembourg, Corse, Martinique (sources : auto-infos.fr, journalauto.com, j2rauto.com, largus.fr).
N'invente AUCUN chiffre MSA (nb de techniciens, délais, prix).

## Objectif
Pour CHAQUE contact de ton fichier contacts_*.json : une accroche qui fait dire « wow, c'est précis, personne ne
fait ça ». Elle doit reposer sur UN FAIT RÉEL, VÉRIFIABLE, RÉCENT, propre à SON site / SA plaque / SON poste, que tu
as vu toi-même (URL + date). 100 % des contacts doivent avoir une accroche ; si aucun fait personnel n'existe,
descends au fait du site, puis de la plaque — jamais une généralité.

## Signaux à chercher (du plus fort au plus faible) — vérifie qu'ils sont ACTUELS (déc. 2026)
1. Offre d'emploi atelier OUVERTE sur SON site : intitulé exact, date de mise en ligne, nb de jours en ligne,
   republications (sites carrières du groupe : jeanlain.com/recrutement, amplitude (Softy), mary.fr/emploi,
   tressol-chabrier ; Indeed, HelloWork, Welcome to the Jungle, France Travail). Ex. « votre annonce de technicien
   confirmé à Troyes est en ligne depuis le 19 octobre ».
2. Délai du prochain créneau atelier en ligne (prise de RDV du site ou idgarages.com / fiche constructeur) :
   ex. « premier créneau révision dispo à Cluses : 9 janvier ». Note la date du relevé. Ultra-fort si long.
3. Changement récent : nouvelle marque sur le site (XPENG, Leapmotor, BYD, MG, Omoda/Jaecoo, Geely…), reprise
   (PAROT → Tressol, JFC, Volvo Rouen), déménagement, agrandissement d'atelier, nouvelle carrosserie, certification
   (VE/haute tension), campagne de rappel touchant SES marques (Takata pour Citroën/DS, etc.).
4. La personne : nomination/arrivée récente (date), ancienneté, périmètre (nb de sites/marques qu'il couvre),
   intervention presse, prix/challenge constructeur, post public visible dans un résultat de recherche.
5. Structure du site : nb de marques sous le même toit (formations constructeur distinctes), effectif.
Les champs du fichier (Offres atelier [date], Signal retenu, Actualités du site, perso_faits…) sont des PISTES à
re-vérifier, pas des preuves : ne réutilise un fait que si tu l'as revu en ligne ou s'il a une URL source.

## Règles d'écriture
- Vouvoiement. Pas de flatterie creuse, pas de « j'ai vu votre profil », pas de « nos clients » sans preuve.
- Rien de personnel/privé (famille, adresse, santé). Uniquement du professionnel public.
- Lien fait → conséquence atelier → MSA, en une phrase naturelle. Termine par UNE question fermée et simple.
- Varie les formulations (pas le même moule pour 50 personnes). Évite les tics IA (« en tant que », tirets
  cadratins en série, « je me permets »).

## Sortie : out_<fichier>.json (tableau, même ordre que l'entrée) — réécris tous les ~5 contacts
{prenom, nom, groupe, site_principal, fait (1 phrase), fait_url, fait_date (date du fait ou du relevé),
 type_signal (offre_emploi | creneau_atelier | changement_site | personne | structure),
 force (1 = générique site, 2 = précis site, 3 = précis personne ou chiffre vérifié),
 objet_email (≤ 7 mots, sans majuscules excessives),
 accroche_email (1re phrase + 1 phrase de pont, ≤ 45 mots),
 question (≤ 15 mots),
 note_linkedin (≤ 280 caractères, sans lien, prête à coller),
 relance_angle (autre fait ou angle pour la relance, 1 phrase)}
Réponse finale < 120 mots : nb traités, répartition des forces 1/2/3, 3 meilleures accroches, problèmes.
