# DA des posts (validée par Karim le 23/11/2026 : « top, garde cette DA, continue à poster »)

Cette DA remplace les anciens rendus (rendre.py, texte.py, demo.py, carrousel.py, gloova_pop.py) pour **tous les nouveaux posts image** Instagram et Facebook des 3 marques. Les reels déjà prévus restent comme ils sont.

Les 3 scripts tournent depuis la racine du dépôt (polices, logos et écrans Gloova sont dans `outil/assets/`) :

```
python3 outil/gloova_post.py <post.json> <sortie.jpg>   # Gloova, sans photo
python3 outil/photo_post.py  <post.json> <sortie.jpg>   # photo + texte, 3 marques
python3 outil/mockup_post.py <post.json> <sortie.jpg>   # écrans dans des appareils, JBKT et Radar
```

Exemples JSON qui marchent, à copier : `outil/exemples-da/`. Tous les formats font 1080 × 1350.
Planches de référence : `images/nouveaux-1911-planche.jpg`, `images/gloova-epoque/`, `images/gloova-pro/`, `images/gloova-facebook/`, `images/mockups/`.

## Gloova (charte d'origine : crème #F6F2EE, rose poudré #F3E2E0, noir #1D1F20, Plus Jakarta Sans)

- `gloova_post.py`, layouts :
  - `liste` : grand titre + 3 ou 4 cartes blanches (`numeros: true` pour 1-2-3, `lettres: true` pour un sondage A-B-C, sinon coches) ; `fond` creme, rose ou noir.
  - `chiffre` : un très grand chiffre (« 24 h/24 », « 1 mois », « 9,99 € »), une phrase, un bouton.
  - `ecran` : vrai écran de l'app dans un iPhone (iphone-agenda, accueil, reservation, finances ; **pas** iphone-cliente : la fiche beauté n'est pas encore à mettre en avant) + 3 coches.
  - `prix` : les 3 formules réelles. `import` : illustration de l'import du fichier clientes.
- `photo_post.py` avec `brand: gloova`, `ton: clair`, `ia: true`, une photo de `banque/photos-ia/` (cils, comptoir, gloova-soir, gloova-cadeau, gloova-acompte) ou une nouvelle photo Higgsfield.
- **Règles complètes du 01/12 (23 h 31) dans outil/marques/gloova.md, partie « RÈGLES DE PUBLICATION GLOOVA » : elles priment.** Depuis le 01/12 : 3 posts par semaine maximum, 4 sur 5 utiles ou drôles pour une pro (layout `liste`, bouton « Enregistrez ce post » ou « Taguez une collègue », sans parler de l'app), 1 sur 5 sur l'app** (bouton « Essai gratuit sur gloova.fr »). Voir outil/marques/gloova.md.
- Fonctions citées : uniquement celles du brief (page et QR code de réservation, réservation 24 h/24, agenda, fichier clientes, rappels **par e-mail**, acompte en ligne, bons cadeaux (dès Pro+), liste d'attente, parrainage (dès Pro+), statistiques, équipe (Ultra), import des clientes). Rappels SMS : seulement dans Gloova Pro (jamais dans la formule Gratuit). Jamais caisse.
- « sans commission sur vos rendez-vous », prix TTC 9,99 / 13,99 / 15,99 €, « Gratuit pour commencer », 14 premiers jours Gloova Pro offerts sans carte bancaire (plus jamais « premier mois offert » ni « 30 jours d'essai »). Indépendantes : on pousse l'abonnement ; l'annuaire gratuit est pour les pros qui ont déjà un logiciel.

## JBKT (fond #F3F7FF ou #0B1533, Manrope 800)

- `mockup_post.py` avec des écrans de `banque/jbkt/` (sites, apps, crm, outils-metier, tableaux-de-bord) : laptop + téléphone, mention « Démo · données fictives », bouton « Démo gratuite de 30 min ».
- `photo_post.py` avec `brand: jbkt`, `ia: true`, une photo de `banque/photos-ia/` (atelier, boulangerie, bureau) : présenté comme « Exemple d'outil que nous construisons ».
- Alterner mockup et photo. Jamais de prix.

## Radar VTC (fond #111418 ou #EEF0F3, Manrope 800)

- `mockup_post.py` avec une **vraie capture** de l'app Radar (`devices[].src`, voir outil/marques/radar.md) ; les écrans redessinés en HTML ne sont plus utilisés (décision de Karim du 23/11).
- `photo_post.py` avec `brand: radar`, `ton: sombre`, `ia: true`, une photo de `banque/photos-ia/` (pluie, route, volant, cafe, support).
- Calculs toujours justes et écrits dans la légende : €/km = prix ÷ (km course + km approche) ; €/h = prix ÷ (min course + min approche) × 60. Aucune promesse de gain. Noms de plateformes et lieux : seulement tels qu'ils apparaissent sur les vraies captures de Radar, avec la mention d'indépendance (outil/marques/radar.md). Jamais une capture d'une appli de plateforme, jamais de logo.

## Photos Higgsfield

- Si l'outil Higgsfield est disponible : `generate_image_batch`, modèle `gpt_image_2_6`, format `4:5` (0,25 crédit l'image), **sans personne ni mains**, sans logo, sans texte, sans lieu reconnaissable, « large calm empty area in the top half ». Enregistrer la photo dans `banque/photos-ia/` (JPEG) pour la réutiliser.
- Sinon : réutiliser une photo de `banque/photos-ia/`, en évitant celle utilisée la semaine précédente pour la même marque.
- Chaque post photo porte « Image générée par IA » (`ia: true`).

## Facebook

Même DA, mais posts pensés pour Facebook (outil/RESEAUX.md) : image unique, texte plus long, question ou conseil à garder, vrai lien écrit en entier, pas de hashtags, jamais « lien en bio ».

## Contrôle avant de programmer

Regarder chaque image (titre lisible, rien de coupé, pas de mot seul sur une ligne : utiliser `&nbsp;`), vérifier l'adresse raw (200), puis créer le document `contents` comme d'habitude.

## Damier Gloova : règles de la grille (validées par Karim, 29/12/2026 et 02/01/2027)

- Alternance stricte : une photo, une image écrite, un post de grille par jour. Les reels sont hors grille (`share_to_feed` false).
- Janvier 2027 : photo les jours impairs, image écrite les jours pairs. Janvier a 31 jours, donc en février les images écrites tombent les jours impairs. Toujours repartir du dernier post programmé pour continuer l'alternance.
- Images écrites en rose ou en noir : seulement un jour sur six, toujours sur des jours qui tombent dans la même colonne (janvier : 2, 8, 14, 20, 26 ; février : 1, 7, 13, 19, 25), en alternant beige, rose, noir. Toutes les autres images écrites sont beiges. Ainsi les couleurs bougent d'un seul bloc quand la grille se décale, jamais éparpillées.
- Écriture fine (graisse 400). Textes : « tu », « clients », « pros » (jamais « clientes »).
- Chaque 1er du mois, une tâche programmée envoie à Karim la maquette du feed du mois suivant pour qu'il corrige ce qui ne va pas (images, ordre, couleurs) avant toute programmation.
- Remarques de Karim à reprendre : match de février prévu le 22/02, il n'aime pas la personne à gauche (à remplacer).
- Raccord entre deux mois (demande de Karim du 02/01/2027) : avant de construire un nouveau mois, relire les 9 derniers posts de grille du mois précédent tels qu'ils sont réellement programmés ou publiés (date, photo ou image écrite, couleur). Le nouveau mois continue exactement l'alternance et garde les images de couleur dans la même colonne. La maquette montrée à Karim contient toujours ces 9 derniers posts sous le nouveau mois. Si un post a sauté ou a été déplacé, le dire à Karim avant toute chose.
