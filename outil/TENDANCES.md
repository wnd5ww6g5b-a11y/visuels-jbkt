# Carrousels « Tendances du mois » (Gloova)

Décidé avec Karim le 29/12/2026. Trois carrousels Instagram par mois : **ongles**, **maquillage**, **coiffure**.
Premier mois : janvier 2027. Rien n'est publié sans le « ok » de Karim.

## Le format
- 1080 × 1350. Photo plein cadre, dégradé sombre en bas, grand numéro rose (01, 02…), nom de la tendance, une phrase courte.
- Couverture : une photo à part (pas une photo reprise dans le carrousel), « Tendances ongles · <Mois AAAA> », titre « Les 5 demandes de [mois]. »
  (ongles : 5 tendances ; maquillage et coiffure : 4 tendances).
- Dernier visuel : fond rose, « Laquelle on te [demande déjà] ? », « Dis-le en commentaire. Et enregistre ce post… ».
- Script : `outil/gloova_tendances.py` (dictionnaire `S`, variable `MOIS`, préfixe des photos `PH`). Sortie : `images/gloova-tendances/<theme>-<mois>-<n>.jpg`.
- Pas de mention écrite sur l'image (demande de Karim). À la publication, cocher l'étiquette IA d'Instagram si l'outil le permet.

## Les tendances : toujours vraies
- Chercher les tendances du mois visé dans la presse beauté, les blogs beauté et les marques (WebSearch, mode « extended » si besoin).
- Une tendance n'est retenue que si elle est citée par au moins une source datée de moins de 3 mois, deux si possible.
- Ne rien inventer : ni tendance, ni chiffre. Garder la liste des sources (titre + lien) pour Karim.
- Textes : tutoiement, « clients » et « pros », aucun concurrent cité, aucun prix.

## Les photos
- Modèle Higgsfield **Soul 2.0** (`soul_v2`), format 3:4, `use_case: "ugc"`, `use_free_gens: true`.
  Accord permanent de Karim (29/12/2026) pour les images **gratuites** de ce modèle. Ne jamais dépenser de crédits sans lui montrer le prompt et le prix.
- Style commun : « Candid iPhone photo taken by a nail tech / makeup artist / hairdresser in a small studio or salon, natural daylight, slight grain,
  real skin texture, unposed, plain photo with no text, no interface, no overlay, no watermark ».
  Maquillage : ajouter « flattering close-up of a beautiful young woman », un pinceau près du visage, un sourire. C'est le thème où la beauté de la photo compte le plus.
- Ne jamais écrire « instagram story » dans le prompt (le modèle dessine une fausse barre de story).
- **Regarder chaque photo avant de l'utiliser** : la couleur ou la coiffure doit correspondre à la tendance annoncée, mains à cinq doigts, pas de texte ni de filigrane.
  Sinon relancer (c'est gratuit), 3 essais au plus par photo.
- Varier les personnes (âges, couleurs de peau, types de cheveux). Aucune personne réelle, aucune célébrité.
- Ranger les photos retenues dans `banque/photos-ia/tendances-soul/<mmaa>-<theme>-<tendance>.jpg`, les essais non retenus mais jolis dans `banque/photos-ia/essais/`.

## Idées voisines validées
- « Le match du mois » en story : deux tendances face à face, sticker Sondage posé à la main par Karim.

## DA « campagne » (retenue par Karim le 29/12/2026) — à utiliser pour tous les mois
- Photos : Higgsfield `soul_v2`, gratuites (`use_free_gens: true`), `aspect_ratio 3:4`, `use_case: portrait_fashion`.
- Formule qui marche : « Beauty editorial photograph shot on medium format film, [sujet], plain warm beige / soft dusty rose / charcoal black seamless studio backdrop, soft diffused daylight from the left, real skin with visible texture, subtle film grain, calm minimalist composition, plain photo with no text, no interface, no overlay, no watermark ».
- Pièges : les mots « campaign », « full-bleed », « border », « frame » donnent des pages de magazine avec du texte ; « upright vertical » retourne l'image. Le bord de pellicule se retire en rognant 10 % de chaque côté.
- Toujours vérifier : visage non caché par les cheveux, pas de texte, image dans le bon sens.
- Couvertures des 12 mois : `outil/gloova_tendances_2027.py` → `images/gloova-tendances-2027/<mois>-<ongles|maq|coif>-couverture.jpg` (photos dans `banque/photos-ia/tendances-campagne/2027/`).
- Pages intérieures du mois : `outil/gloova_tendances.py` (photos `banque/photos-ia/tendances-campagne/<mois>27-*.jpg`), tendances vraies et sourcées uniquement.
