# Hexagone AI · Séquences du mois 2

Expéditrice : **Mariia Zameshina, cofondatrice d'Hexagone AI**. Un CSV par campagne dans ce dossier.

Variables des CSV :
- `{{salutation}}` : « Maître Nom » pour les avocats, sinon « Bonjour Prénom ».
- `{{ligne_attention}}` : rempli seulement quand l'adresse est générique (dpo@, contact@…).
- `{{accroche}}` : phrase personnalisée, fondée sur un fait réel ou sur l'exemple concret de la spécialité.
- `{{companyName}}`, `{{firstName}}`.
- Colonne `a_verifier` : à traiter avant l'envoi. Les lignes concernées peuvent être mises en pause dans Lemlist.

Pied de chaque e-mail : « Si vous ne souhaitez plus recevoir de messages de ma part, répondez simplement "stop". »

## Ce qui change par rapport au mois 1 (revue M1)

1. **LinkedIn d'abord.** Une visite du profil et une invitation passent avant le premier e-mail : le nom de Mariia est déjà vu quand l'e-mail arrive.
2. **L'exemple concret dès le premier message.** Par exemple « votre pacte d'associés, Claude ne le voit qu'en "Société A, Client B" ». C'est ce qui a fait répondre au mois 1.
3. **Un paragraphe « pourquoi nous »** :
   - 100 % local ;
   - fonctionne hors ligne ;
   - 97,9 % de rappel sur le benchmark PII-IndexBench ;
   - possible sur les serveurs du client.
4. **Une preuve remplace l'e-mail 3 de clôture** : le chiffre du benchmark et une démonstration courte (vidéo de 2 minutes, `{{lien_demo}}` à fournir par Mariia).
5. **Une offre simple pour dire oui : pilote de 3 licences à 99 €.**
6. **Grands comptes : « en complément de Copilot »**, avec l'angle on-premise et hors ligne. On ne se présente jamais en remplacement de leur outil.
7. **Experts-comptables : en pause.**

| Campagne | Fichier | Contacts | Séquence |
|---|---|---|---|
| 1 · Avocats d'affaires | 1_avocats_affaires.csv | 189 | J0 visite LinkedIn + invitation · J1 e-mail 1 · J4 e-mail 2 (pourquoi nous + pilote) · J9 e-mail 3 (preuve) |
| 2 · Directions juridiques · réseau FLIT | 2_dj_reseau_flit.csv | 337 | J0 visite LinkedIn + invitation · J1 e-mail 1 (FLIT) · J5 e-mail 2 · J11 e-mail 3 (preuve) |
| 3 · Directions juridiques (nos listes) | 3_dj_nos_listes.csv | 51 | même séquence que la 2, sans la mention FLIT |
| 4 · Grands comptes on-premise | 4_grands_comptes.csv | 78 | J0 visite + invitation · J2 message LinkedIn (si acceptée) · J3 e-mail 1 · J8 e-mail 2 · J15 e-mail 3 (preuve) |
| 5 · Intégrateurs IA (partenaires) | 5_integrateurs_ia.csv | 46 | J0 invitation · J1 e-mail 1 (partenariat) · J6 e-mail 2 · J13 e-mail 3 |
| 6 · Séminaire Transformations du droit | 6_seminaire.csv | 72 | J0 e-mail 1 · J4 e-mail 2 (preuve + pilote) · J10 dernier message |
| 7 · Warm LinkedIn | 7_warm_linkedin.csv | 32 | J0 message LinkedIn direct (déjà en relation) · J5 relance LinkedIn |

Les contacts sans e-mail des campagnes 3 à 5 ont seulement un profil LinkedIn. Lemlist leur envoie uniquement les étapes LinkedIn.

---

## Campagne 1 · Avocats d'affaires

**J0 · LinkedIn** : visite du profil, puis invitation sans note.

**J1 · E-mail 1**
Objet : `{{companyName}} : Claude sur vos dossiers, sans le nom de vos clients`

> {{ligne_attention}}
>
> {{salutation}},
>
> {{accroche}}
>
> Concrètement : vous déposez le pacte, l'outil remplace sur votre poste chaque nom, montant et adresse par « Société A, Client B », Claude travaille sur cette version, et vous récupérez la réponse avec les vrais noms. Rien d'identifiant ne quitte le cabinet.
>
> Puis-je vous le montrer en 20 minutes sur un document de votre choix ?
>
> Mariia Zameshina
> Cofondatrice, Hexagone AI

**J4 · E-mail 2 (même fil) : pourquoi nous + pilote**

> {{salutation}},
>
> Ce qui nous distingue des outils d'IA juridique :
> - tout se passe sur votre poste, et cela fonctionne même hors ligne ;
> - vous gardez ChatGPT, Claude ou Copilot : nous ne remplaçons pas votre modèle ;
> - 97,9 % des données personnelles détectées sur le benchmark public PII-IndexBench.
>
> Pour essayer sans engagement lourd : un pilote de 3 licences à 99 €, sur vos vrais dossiers.
>
> Un créneau de 20 minutes cette semaine ou la suivante ?
>
> Mariia

**J9 · E-mail 3 (même fil) : la preuve**

> {{salutation}},
>
> Plutôt qu'un long message, voici 2 minutes de démonstration sur un pacte d'associés : {{lien_demo}}
>
> Vous y verrez ce que Claude reçoit réellement, et ce que vous récupérez. Si cela vous parle, le pilote de 3 licences à 99 € reste ouvert.
>
> Mariia

---

## Campagne 2 · Directions juridiques · réseau FLIT

L'accroche du CSV est 100 % personnalisée. La mention du FLIT est écrite dans le corps de l'e-mail.

**J0 · LinkedIn** : visite du profil, puis invitation sans note.

**J1 · E-mail 1**
Objet : `FLIT : vos contrats dans Copilot ou Claude, sans les données de vos clients`

> {{salutation}},
>
> {{accroche}}
>
> Albéric Sakon, notre directeur des affaires juridiques, fait partie du FLIT network comme vous. Hexagone AI s'installe en complément de l'IA que vous utilisez déjà (Copilot, ChatGPT Enterprise, Claude) : chaque document est pseudonymisé localement avant l'envoi, puis les vrais noms sont réinsérés dans la réponse.
>
> Seriez-vous d'accord pour un échange de 20 minutes, entre membres du FLIT ?
>
> Mariia Zameshina
> Cofondatrice, Hexagone AI

**J5 · E-mail 2 (même fil)**

> {{salutation}},
>
> Ce qui intéresse d'abord les directions juridiques :
> - rien ne sort du poste, et cela fonctionne hors ligne ;
> - déploiement possible sur vos propres serveurs ;
> - 97,9 % de rappel sur le benchmark PII-IndexBench.
>
> Un pilote de 3 licences à 99 € permet de le tester sur vos contrats en quelques jours.
>
> Mariia

**J11 · E-mail 3 (même fil) : la preuve**

> {{salutation}},
>
> 2 minutes pour voir ce que Copilot ou Claude reçoit d'un contrat après Hexagone AI : {{lien_demo}}
>
> Albéric reste aussi disponible pour en parler entre juristes, si vous préférez.
>
> Mariia

## Campagne 3 · Directions juridiques (nos listes)

Même séquence que la campagne 2, sans aucune mention du FLIT ni d'Albéric. Objet de l'e-mail 1 : `{{companyName}} : vos contrats dans Copilot ou Claude, sans les données clients`. Dernière phrase de l'e-mail 1 : « Seriez-vous d'accord pour un échange de 20 minutes ? »

---

## Campagne 4 · Grands comptes on-premise

**J0 · LinkedIn** : visite du profil, puis invitation sans note.

**J2 · Message LinkedIn (si l'invitation est acceptée)**

> Merci pour la connexion, {{firstName}}. {{accroche}} Est-ce un sujet chez {{companyName}} ?

**J3 · E-mail 1**
Objet : `{{companyName}} : en complément de Copilot, une pseudonymisation on-premise`

> {{ligne_attention}}
>
> {{salutation}},
>
> {{accroche}}
>
> Hexagone AI ne remplace ni Copilot ni votre IA interne. C'est une brique de pseudonymisation installée sur vos serveurs, hors ligne : les documents sont pseudonymisés avant tout appel à un LLM, puis les vraies données sont réinsérées dans la réponse.
>
> 20 minutes avec votre équipe IA ou sécurité, pour voir si cela ouvre des cas d'usage aujourd'hui bloqués ?
>
> Mariia Zameshina
> Cofondatrice, Hexagone AI

**J8 · E-mail 2 (même fil)**

> {{salutation}},
>
> Ce qui compte pour une DSI ou un RSSI :
> - installation on-premise, aucune connexion externe nécessaire ;
> - pseudonymisation réversible, la réponse revient avec les vraies données ;
> - 97,9 % de rappel sur le benchmark public PII-IndexBench.
>
> Un pilote de 3 licences à 99 € permet de le tester sur un périmètre restreint.
>
> Mariia

**J15 · E-mail 3 (même fil) : la preuve**

> {{salutation}},
>
> 2 minutes pour voir le fonctionnement hors ligne : {{lien_demo}}
>
> Si le sujet n'est pas chez vous, je vous serais reconnaissante de m'indiquer la bonne personne.
>
> Mariia

---

## Campagne 5 · Intégrateurs IA (partenaires)

**J0 · LinkedIn** : invitation sans note.

**J1 · E-mail 1**
Objet : `Partenariat : une brique de pseudonymisation pour vos projets IA réglementés`

> {{ligne_attention}}
>
> {{salutation}},
>
> {{accroche}}
>
> Hexagone AI pseudonymise localement et de façon réversible les documents avant leur envoi à Claude, ChatGPT, Mistral ou Copilot. C'est souvent ce qui manque pour déployer chez les avocats, assureurs ou banques.
>
> Seriez-vous ouvert à 20 minutes pour voir comment l'intégrer à vos projets ?
>
> Mariia Zameshina
> Cofondatrice, Hexagone AI

**J6 · E-mail 2 (même fil)**

> {{salutation}},
>
> Pour vos clients :
> - 100 % local, hors ligne, possible sur leurs serveurs ;
> - 97,9 % de rappel sur PII-IndexBench ;
> - compatible avec le modèle qu'ils ont déjà choisi.
>
> Pour vous : une brique à intégrer plutôt qu'un concurrent. Nous pouvons regarder ensemble un modèle de partenariat.
>
> Mariia

**J13 · E-mail 3 (même fil)**

> {{salutation}},
>
> La démonstration en 2 minutes : {{lien_demo}}
>
> Si un de vos projets bute sur la confidentialité des données, c'est le bon moment pour en parler.
>
> Mariia

---

## Campagne 6 · Séminaire Transformations du droit

Pour les 35 adresses personnelles sans nom, `{{salutation}}` vaut simplement « Bonjour ».

**J0 · E-mail 1**
Objet : `Suite au séminaire Transformations du droit`

> {{salutation}},
>
> {{accroche}}
>
> Mariia Zameshina
> Cofondatrice, Hexagone AI

**J4 · E-mail 2 (même fil)**

> {{salutation}},
>
> En 2 minutes, ce que Claude reçoit d'un document après Hexagone AI : {{lien_demo}}
>
> 100 % local, hors ligne, 97,9 % de rappel sur PII-IndexBench. Un pilote de 3 licences à 99 € est possible pour essayer sur vos propres documents.
>
> Mariia

**J10 · E-mail 3 (même fil, dernier)**

> {{salutation}},
>
> Je clos ce fil. Si la question de l'IA et de la confidentialité revient, il suffit de répondre à ce message.
>
> Mariia

---

## Campagne 7 · Warm LinkedIn

Ces personnes sont déjà en relation avec Mariia sur LinkedIn mais n'ont jamais échangé avec elle. Pas d'e-mail.

**J0 · Message LinkedIn**

> {{accroche}}

**J5 · Relance LinkedIn**

> Je me permets de relancer, {{firstName}} : si c'est plus simple, je peux vous envoyer une démonstration de 2 minutes ({{lien_demo}}), ou vous proposer un pilote de 3 licences à 99 €.
