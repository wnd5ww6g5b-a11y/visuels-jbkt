# Gloova — refonte du site et de l'espace pro (proposition C)

Ce dossier contient la maquette validée du site gloova.fr et de l'espace pro (version web). Le but est de **refaire l'interface** du site gloova.fr et de l'espace pro, **sans changer la logique existante** (comptes, réservations, paiements, base de données, app iPhone).

## Contenu du dossier

- `0-apercus` : les images de présentation (vue d'ensemble et vignettes).

- `1-site/ordinateur` et `1-site/telephone` : une image pleine page par type de page, en version ordinateur (1440 px) et téléphone (390 px).
- `2-espace-pro` : les écrans de l'espace pro une fois connecté, ordinateur et téléphone.
- `3-sources-html` : le HTML de chaque maquette. Les textes exacts, les tailles, les couleurs et les espacements sont dans les styles. **C'est la référence la plus précise** : en cas de doute, lire ce fichier.
- `4-photos` : les photos utilisées (libres de droits Unsplash) et le logo JBKT.

## Style (à respecter partout)

**Couleurs**
| Rôle | Code |
|---|---|
| Fond de page | `#F4F1EE` |
| Texte principal, boutons foncés | `#1D1F20` |
| Texte secondaire | `#5E5A57` |
| Traits, bordures | `#E2DDD8` |
| Rose poudré (sections, fonds doux) | `#F3E2E0` |
| Rose du surligneur, badge rond, pastilles « Pour vous » | `#F4B6C2` |
| Framboise (petits titres, chiffres, fleur du badge) | `#A3455B` |
| Vert « confirmé / disponible » | `#2F9E62` (fond `#E3F1E8`, texte `#22744A`) |
| Cartes | `#FFFFFF` |

**Police** : Plus Jakarta Sans (Google Fonts), graisses 400 à 800.
- Grands titres : 800, interlettrage serré (−0,04 em), 60 à 66 px sur ordinateur, 38 px sur téléphone.
- Titres de section : 800, 44 à 48 px (30 px sur téléphone).
- Petits titres au-dessus (« LOGICIEL DE RÉSERVATION… ») : 12-13 px, 700, majuscules, espacés, en framboise.
- Texte courant : 15 à 18 px, interligne 1,6, gris `#5E5A57`.

**Éléments signatures**
- **Mot surligné** dans les titres : surligneur rose `#F4B6C2` sur la moitié basse du mot (dégradé transparent → rose de 55 % à 92 %).
- **Photo en arche** : coins `999px 999px 22px 22px`.
- **Badge rond rose** « ESSAI GRATUIT · 14 JOURS OFFERTS » : texte en cercle, fleur Gloova framboise au centre avec un rond blanc.
- **Pastille « Prochain créneau libre »** : carte blanche, point vert, ombre douce.
- **Bandeau d'arguments** sous le menu : fond blanc, majuscules 13 px, séparés par une petite fleur framboise.
- Boutons en pilule (rayon = moitié de la hauteur), 46 à 56 px de haut.
- Cartes blanches, rayon 20-24 px, bordure `#E2DDD8`, pas d'ombre lourde.
- Listes en lignes séparées par un trait plutôt qu'en grilles de cartes avec icône.
- **Badge App Store** partout (haut de page, bloc final, pied de page). Utiliser le **badge officiel d'Apple** (celui déjà sur le site actuel), pas le dessin de la maquette.
- Pied de page sombre `#1D1F20` avec, en bas à droite, la mention « Site créé par JBKT Solutions Digitales » + logo (`4-photos/jbkt-logo-site.png`).

## Pages du site

| N° | Page | Modèle pour |
|---|---|---|
| 01 | Accueil | `/` |
| 02 | Tarifs | `/pricing`, `/gloova-prix` |
| 03 | Page métier / ville | toutes les pages `/logiciel-…`, `/site-internet-institut-beaute-…`, `/agenda-…`, `/reservation-en-ligne-…`, villes et pays |
| 04 | Comparatif | `/alternative-…`, `/…-vs-gloova`, `/booksy-ou-planity`, `/comparatif-…`, `/changer-de-logiciel` |
| 05 | Trouver un salon | `/salons`, `/salons/departement/…` |
| 06 | Page d'un salon | `/salon/…` (page publique de réservation) |
| 07 | Blog | `/blog` |
| 08 | Article | `/blog/…` |
| 09 | App iPhone et iPad | `/gloova-app` |
| 10 | Inscription / connexion | `/auth` |
| 11 | Pages légales | `/cgv`, `/cgu`, `/mentions-legales`, `/confidentialite` |

Les contenus SEO actuels (textes, titres, balises, URL) restent : on change la mise en page, pas les URL.

## Espace pro (connecté)

Menu à gauche (ordinateur) ou onglets en bas (téléphone) :
Aujourd'hui · Agenda (vue Jour par pro / vue Semaine) · Clients (liste + fiche avec allergies, notes, historique, fidélité) · Prestations (par catégorie, interrupteur en ligne / masquée) · Ma page (aperçu téléphone + réglages : lien, couleurs, acompte, liste d'attente, question allergies, annulation) · Finances (chiffre d'affaires par mois, répartition, paiements en ligne) · Réglages (formule, SMS restants, équipe, salon).

En haut à droite sur chaque écran : notifications, « Voir ma page », « Nouveau rendez-vous ».

## À compléter (zones laissées volontairement)

- Comparatif : les informations sur les concurrents sont en [À compléter].
- Pages légales : reprendre le texte actuel.
- Page salon : les avis affichent les vrais avis des clients (pas de faux avis).
- Les salons, clients, chiffres et prix des exemples sont fictifs.
