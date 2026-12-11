# Gloova — refonte de l'app (proposition F, validée)

Ce dossier contient la maquette validée de la nouvelle app Gloova pour les pros, sur iPhone et sur iPad. Le but est de refaire **l'apparence** de l'app pour qu'elle soit exactement comme ces maquettes, sans rien retirer de ce que l'app sait déjà faire.

## Contenu

- `0-apercus` : tous les écrans sur une seule image (iPhone, iPad), les vignettes, l'accueil dans chaque couleur.
- `1-iphone` : un fichier par écran iPhone (390 × 844), numérotés.
- `2-ipad` : un fichier par écran iPad en paysage (1180 × 820), avec la **même numérotation** que l'iPhone.
- `3-iphone-couleurs` : l'accueil dans chacune des 7 couleurs au choix, et avec l'option « texte rose ».
- `4-sources-html` : le HTML de chaque maquette. C'est la référence exacte pour les textes, tailles, couleurs, arrondis et espacements.
- `5-photos` : les photos utilisées (Unsplash, libres de droits).

## Liste des écrans

| N° | Écran |
|---|---|
| 00 | Bienvenue (premier lancement) : Créer mon salon / J'ai déjà un compte / Mode démo |
| 01 | Connexion : « Ravie de vous revoir. » |
| 01b-01e | Créer mon salon en 3 étapes (vous, votre salon, premières prestations) puis « C'est prêt » |
| 02 | Accueil : phrase résumé, jours, ligne de temps de la journée (passés grisés, en cours, heure actuelle, créneaux libres) |
| 03 | Actions rapides (bouton fleur) |
| 04-06 | Agenda jour (une pro à la fois sur iPhone, une colonne par pro sur iPad), semaine, mois |
| 07-09 | Détail d'un rendez-vous, nouveau rendez-vous, clôturer la journée |
| 10-12 | Clientes, fiche cliente, centre de notifications |
| 13 | Mon institut (page de réservation + tuiles) |
| 14-26 | Ma page, prestations, modifier une prestation, finances, statistiques, équipe, horaires, fermetures, liste d'attente, stock, cartes cadeaux, réglages des notifications, ma formule |
| 27 | Écran verrouillé et widget |
| 28 | Couleurs de l'app (nouveau réglage) |

## Le style F

**Police** : Plus Jakarta Sans (400 à 800). Grands titres 800, interlettrage serré (−0,04 em).

**Couleurs fixes**
| Rôle | Code |
|---|---|
| Fond | `#FFFFFF` |
| Cartes | `#F6F2F0` (sans bordure) |
| Texte | `#1D1F20` |
| Texte secondaire | `#5E5A57` |
| Traits | `#E8E3DE` |
| Rose poudré (bandeaux, pastilles) | `#F3E2E0` |
| Framboise (allergies, alertes, liens « Tout voir ») | `#A3455B` |
| Vert « encaissé / confirmé » | `#22744A` sur `#E3F1E8` |
| Couleurs des pros | `#F3D3D8`, `#F6DCC4`, `#D6E6D3` |

**Couleur principale, au choix de la pro** (réglage « Couleurs de l'app ») :
Bordeaux `#3E1F2A` (par défaut), Noir `#1D1F20`, Bleu nuit `#1E2A44`, Vert sapin `#1E3B30`, Chocolat `#3A2A20`, Prune `#35234A`, Framboise `#8E3A50`.

Elle s'applique à : la barre du bas (iPhone) ou la barre de gauche (iPad), le rond fleur, les boutons principaux, les cartes en vedette (rendez-vous en cours, caisse du jour, page de réservation, carte cadeau, formule…), les petits titres en majuscules, la pro et le jour sélectionnés.
Les teintes dérivées se calculent à partir de cette couleur (mélange avec du blanc) : 12 %, 20 %, 28 % pour les fonds intérieurs des cartes en vedette, 60 % pour les icônes inactives de la barre, 74 % pour le texte secondaire sur la couleur.

**Textes sur la couleur** : blanc par défaut. Option « Rose » (`#F4B6C2`) dans le même réglage.

**Fleurs Gloova** : toujours blanches (sur la couleur principale ou sur le rose poudré).

**Barre iPhone** : pilule de la couleur principale, flottante en bas, 4 onglets (Accueil, Agenda, Clientes, Institut) et le rond fleur **surélevé** au centre (contour blanc), qui ouvre les actions rapides.
**Barre iPad** : barre verticale à gauche de la couleur principale, rond fleur surélevé en haut, avatar de la pro en bas. L'iPad utilise la largeur : liste + détail côte à côte.

## À garder en tête

- Les données des maquettes (noms, montants, avis) sont des exemples : on affiche les vraies données.
- Les prix des formules Gloova affichés sont ceux du site actuel.
- « Continuer avec Apple » : bouton texte, le logo officiel Apple sera ajouté selon les règles d'Apple.
