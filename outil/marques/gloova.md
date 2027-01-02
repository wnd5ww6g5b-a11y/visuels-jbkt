# Fiche marque : Gloova

Site : https://gloova.fr
Accroche : L'agenda des pros de la beauté.

## Identité
- **Accroche** : L'agenda des pros de la beauté.
- **Ce que fait l'appli** : Agenda en ligne, réservation, site vitrine, gestion des clientes
- **Zone** : Toute la France
- **Appel à l'action** : Essai gratuit sur gloova.fr · sans engagement, sans carte bancaire
- **Prix publiés** : Pro 9,99 € · Pro+ 13,99 € · Ultra 15,99 € par mois · zéro commission · option équipe 2,99 € par utilisateur

## Ton
Doux, Élégant, Chaleureux, Simple, Concret

## On écrit
- Vouvoiement
- Phrases courtes et concrètes
- « Vos clientes », au féminin
- Titres courts qui finissent par un point

## On n’écrit JAMAIS
- Jargon technique
- Faux avis, chiffres inventés
- D'autres prix que ceux publiés
- Violet ou orange vif

## Cibles
- Instituts de beauté
- Esthéticiennes à domicile
- Coiffeurs et barbiers
- Ongleries, prothésistes ongulaires
- Spas et masseuses
- Bars à cils

Surtout les indépendantes et les petites équipes (1 à 5 personnes).

## Recherches Google à faire monter
- agenda en ligne institut de beauté
- logiciel réservation salon de coiffure
- agenda esthéticienne à domicile
- logiciel rendez-vous onglerie
- réservation en ligne spa
- logiciel rendez-vous bar à cils

## Garde-fous
- Publications : depuis le 17/11/2026, Karim a délégué la validation (« valide tout automatiquement, si ça ne va pas on te dira après ») : les posts Gloova sont programmés directement, en respectant toutes les règles de cette fiche. Karim corrige après coup si besoin.
- Aucun faux avis, aucun chiffre inventé.
- Visuels : uniquement la DA des posts existants, à la lettre.
- Écrans avec du violet (Équipe, carte Corps) écartés des posts.

## Pages du site (liens internes autorisés)
- Site internet institut de beauté : /site-internet-institut-beaute
- Site web esthéticienne : /site-web-estheticienne
- Réservation en ligne institut : /reservation-en-ligne-institut-beaute
- Agenda en ligne esthéticienne : /agenda-en-ligne-estheticienne
- Agenda en ligne institut de beauté : /agenda-en-ligne-institut-de-beaute
- Logiciel institut de beauté : /logiciel-institut-de-beaute
- Alternative à Booksy : /alternative-booksy

## Catégories du blog
Marketing, Gestion, Digital, Croissance, Fidélisation


## Nouveautés de novembre 2026
Voir `outil/marques/gloova-nouveautes-2026-11.md` (fiche de Karim du 16/11). Respecter sa partie « À savoir avant de communiquer » :
nouveautés de l'app (statistiques, réglages parrainage, bons cadeaux dans l'app) = pas de date annoncée avant validation Apple ;
bons cadeaux et acompte = paiement en ligne activé (via Stripe) ; parrainage clientes désactivé par défaut.
Formule de chaque nouveauté : indiquée dans la fiche (tableau « En bref »). Toujours la préciser (« dès Pro+ », « avec Ultra »).

## Nouvelle DA « Pop » (depuis le 18/11/2026 — carte blanche de Karim : « il faut qu'on soit vendeur »)

L'ancienne DA (crème, noir, petites cartes) n'est plus utilisée pour les nouveaux posts Gloova. Script : `outil/gloova_pop.py`.
- Couleurs : noir #141012, rose bonbon #FF5C93, blush #FFE1EA, crème #FFF7F2.
- Typo : Bricolage Grotesque 800 (titres énormes et serrés), Instrument Serif italique (la phrase émotion), Inter (texte).
- 3 mises en page : `offre` (grand titre + vrai écran de l'app dans un iPhone + 3 coches + prix), `messages` (photo Higgsfield + bulles
  de messages de clientes + bandeau noir « Elles réservent seules. »), `avant_apres` (deux colonnes Avant / Avec Gloova).
- Toujours un vrai écran de l'app (dossier gloomy-site/public/images/app), une offre claire (essai 30 jours, prix TTC réels), un bouton.
- Photos : Higgsfield gpt_image_2_6 (0,25 crédit), sans texte ni logo ; « Image générée par IA » dès qu'une personne (même des mains) est générée.
- Règles qui restent : « sans commission sur vos rendez-vous » (jamais « 0 % commission »), aucune fonction qui n'existe pas, aucun avis inventé.

## Rythme et ligne éditoriale (décision de Karim, 01/12/2026)

- **3 posts par semaine maximum** dans le fil Instagram (reels compris ; les stories ne comptent pas).
- **4 sur 5 utiles ou drôles pour une pro de la beauté**, **1 sur 5 sur l'app**. Un post utile ou drôle ne parle pas de l'app (pas de prix, pas de fonction) : conseil à garder, phrase à copier, situation que toutes les pros reconnaissent. Les posts concours ne comptent pas dans le « 1 sur 5 app » mais ne s'ajoutent pas au-delà de 3 par semaine.
- **Reels avec un visage** : Karim, Julien, ou L'Instant Cocon **seulement si elle a donné son accord** (à confirmer par Karim avant de l'écrire dans un script comme acquis). Une **phrase forte dès la première seconde**, dite et écrite à l'écran, sans intro ni logo. Les reels « app » sans visage déjà montés sont en réserve (`status: "reserve"`) et peuvent servir de post « app » de temps en temps.
- **15 minutes par jour** pour suivre et commenter des pros de la beauté (liste du jour du relevé du matin).
- Exemples dans la DA : `outil/exemples-da/gu-*.json` (layout `liste` de `gloova_post.py`, bouton « Enregistrez ce post » ou « Taguez une collègue »).

## Formule Gratuit (confirmée par Karim le 01/12/2026)

- Il existe maintenant une **formule Gratuit** : « Gratuit pour commencer » est autorisé. Le rappel par e-mail est inclus dans la formule Gratuit (texte de Karim).
- Seul autre prix à écrire : « dès 9,99 € TTC par mois ». Jamais de nombre de clientes ou de salons inventé, jamais le nom d'un concurrent.
- Reels « tutoiement » (brief du 01/12) : ton proche, la pro est tutoyée ; l'écran final garde « Votre page de réservation en 5 minutes. gloova.fr ».

## RÈGLES DE PUBLICATION GLOOVA (Karim, 01/12/2026, 23 h 31) : elles remplacent tout ce qui précède en cas de conflit

**Cible** : pros de la beauté en France, Belgique, Luxembourg et Suisse (prothésistes ongulaires, techniciennes cils, esthéticiennes en institut ou à domicile, coiffeuses). **« tu » partout, Instagram ET Facebook (Karim, 04/12 : « reste sur tu et pas vous »).**

**L'offre, toujours dite pareil**
- « Gratuit pour commencer. »
- Formule Gratuit : page de réservation à son nom, agenda sur iPhone, iPad et ordinateur, rappel par e-mail la veille, jusqu'à 5 rendez-vous par mois et 10 fiches clientes.
- Les 14 premiers jours : Gloova Pro complet offert, sans carte bancaire.
- Pro dès 9,99 € TTC par mois, sans engagement, sans commission sur les rendez-vous (Pro = sans limite, avec rappels SMS : texte du carrousel validé par Karim le 01/12).
- « On vous installe tout » : Julien crée la page avec la pro en 10 minutes.
- INTERDIT : « 30 jours d'essai », « premier mois offert » (INSTITUT1 seulement si quelqu'un le demande), inventer un prix, un chiffre de clientes ou de salons, citer un concurrent, inventer un avis ou une cliente.

**Rythme** : 3 publications par semaine maximum, **lundi, mercredi, vendredi** (19:00), + 1 story par jour. Sur 5 publications : 4 utiles ou drôles (astuces, modèles de messages, mèmes du métier, sondages, coulisses), 1 seule sur l'appli. **Jamais deux posts le même jour.**

**Format** : priorité aux Reels (9:16, 8 à 15 s, phrase forte dès la 1re seconde, texte très gros, coupes rapides, sous-titres, musique). Mains au travail, vraies scènes de salon, visages (Karim, Julien, ou clientes avec la mention « partenariat »). Captures de l'appli seulement en soutien, jamais seules. Carrousels : 3 à 7 images, la 1re donne envie de glisser.

**Texte sous le post** : 1re ligne = accroche courte ; 3 à 6 lignes max, phrases simples ; **1 seul appel à l'action** (« Écris GRATUIT en commentaire », ou « Lien en bio », ou une question) ; 4 à 7 hashtags parmi #prothesisteongulaire #extensiondecils #estheticienne #institutdebeaute #onglerie #coiffeuse #gloova.

**Liens** : Instagram « lien en bio » (la bio mène à gloova.fr) ; Facebook : « gloova.fr » à la fin du texte.

**Validation** : chaque post est envoyé à Karim avant publication → les posts Gloova sont créés en `status: "to_validate"` (jamais `scheduled`), et on lui envoie la liste à valider.

## Fonction « SMS promo » (Karim, 10/12/2026)
- Le salon envoie une offre, une nouveauté ou ses dispos de dernière minute par SMS à ses clients, en quelques clics depuis son espace Gloova (rubrique SMS promo).
- Seuls les clients qui ont donné leur accord reçoivent les SMS (case à cocher en réservant, ou accord donné au salon).
- Nom du salon et mention STOP ajoutés automatiquement ; envois bloqués le dimanche, les jours fériés et en dehors de 8 h – 20 h.
- SMS achetés par packs, sans abonnement, sans expiration. Jamais de prix des packs, jamais de chiffres de résultats. Écrire « vos/tes clients » (pas « clientes »).
- Visuel de référence : images/gloova-sms/sms-promo.jpg (outil/gloova_sms_promo.py). Annonce publiée le 10/12.

## Série « nouveautés » (validée par Karim le 10/12 à 15 h)
- Exception au rythme : 1 post par jour du 11 au 19/12 à 19 h (8 posts + carrousel récap), Instagram et Facebook. Après le 19/12, retour à 3 posts par semaine.
- Story chaque jour : interactive les 11, 12 et 16/12 (Karim la poste avec le sticker, status manual), sinon le post en story à 19 h 30.
- Hashtags : 4 à 7, pas plus (confirmé par Karim le 10/12).
- Ne pas parler des SMS promo : l'offre n'est pas encore lancée (brief du 10/12).
- Nouveautés réelles : zéro commission (seuls les frais Stripe), boutique click & collect (Pro+ et Ultra), forfaits et cures, bons cadeaux validité 3 mois à 3 ans, liens et QR codes de paiement, prix heures creuses et dernière minute, rendez-vous dans le calendrier du téléphone, export comptable Excel, kit réseaux sociaux, notifications sur le téléphone.

## Audit Instagram du 12/12 (fichier gloova-audit-instagram-1212.md) — en attente des choix de Karim
- Ligne à appliquer : douleur → démonstration (écran) → bénéfice concret → appel à l'action. Commencer par la situation vécue par la pro, pas par l'outil.
- Points qui contredisent les règles actuelles, à trancher par Karim avant application : aucun face caméra (règle du 01/12 : reels avec Karim/Julien) ; rythme 4 reels + 2 carrousels par semaine (règle : 3 posts max) ; horaires à tester 12 h 30 et 19 h.
- Toujours interdit malgré l'audit : prix d'un concurrent non vérifié (« plus de 80 € par mois »), témoignage ou avis inventé.

## Grille Instagram : beauté visuelle (validée par Karim le 12/12 19h42)
- Couleurs de base seulement : noir #1D1F20, rose poudré #F3E2E0, crème #F6F2EE. Rose vif #F4B6C2 uniquement pour surligner quelques mots. Pas de rose vif ni de vert en fond.
- Police : Plus Jakarta Sans fine (500) pour les titres, comme les posts actuels.
- Motif en diagonales : chaque ligne de 3 suit noir → rose poudré → crème, décalé d'une case par ligne (couleur = (ligne + colonne) modulo 3). Chaque nouveau post prend la couleur de la case qu'il va occuper.
- Mélange : reels (souvent sur noir), carrousels, images de l'app, du site, de l'iPad et de l'ordinateur, et posts texte seul. Pas trop d'écrans d'iPhone à la suite.
- Grille de départ (v5) : images/grille-proposition-gloova-v5.jpg. Ambassadrice et 0 % gardés.

## Feed Instagram : publier par rangées de 3 (règle du 12/12, 23h)
- La page suit le motif en diagonale (noir #1D1F20 / rose poudré #F3E2E0 / crème #F6F2EE). Instagram ajoute chaque post en haut à gauche et décale tout : on publie donc **3 posts d'un coup (une rangée)**, sinon la colonne de gauche se décale.
- Ordre dans une rangée : publier la case de droite en premier, puis le milieu, puis la gauche.
- Couleurs de la prochaine rangée = rangée du haut décalée d'une case vers la droite (ex. haut actuel N R C → prochaine rangée C N R, puis R C N, puis N R C).
- Chaque rangée : 1 case noire (reel ou post texte sombre), 1 rose, 1 crème ; varier app / site / iPad / ordinateur / texte seul / carrousel.
- Plan en cours : outil/gloova_suite.py (7 rangées du 14/12 au 31/12), maquette images/grille-gloova-suite.jpg.

## TikTok (règle du 12/12, 23h30)
- TikTok ≠ Instagram : pas de grille en diagonale, pas de logo ni de bouton « Essai gratuit », pas de look pub.
- Style natif : texte sur photo (encadré blanc façon TikTok), POV, humour et situations du métier, conseils à enregistrer ; l'app seulement à la fin de certains posts (« L'app qu'on utilise : Gloova »), environ 1 post sur 5 centré app.
- Pas de visage filmé ni de voix off pour l'instant (Karim et Julien ne peuvent pas). Photos Unsplash (crédits dans banque/photos-unsplash/tt).
- Son tendance ajouté dans l'app TikTok au moment de poster. 1 à 2 posts par jour. Légende courte + question + 3-5 hashtags.
- Fichiers : tiktok/natif (outil/tiktok_natif.py). L'ancien dossier tiktok/gloova (copie d'Instagram) est abandonné.

## Stories Instagram (règle du 14/12)
- Pas de story qui a besoin d'un sticker ajouté à la main (sondage, question, curseur, quiz) : Karim ne veut pas en ajouter.
- Les stories sont des affirmations, astuces ou annonces qui se suffisent à elles-mêmes. Une question rhétorique dans le texte est OK, pas une question qui attend une réponse par sticker.

## Commission et paiement en ligne (Karim, 16/12/2026, définitif)
- **Gloova ne prend AUCUNE commission**, ni sur les rendez-vous, ni sur les paiements en ligne (acompte, bons cadeaux).
- Les 1,5 % sur les paiements en ligne sont les **frais de Stripe**, pas de Gloova. L'argent arrive directement sur le compte Stripe du salon.
- Ne jamais écrire « Gloova prélève 1,5 % ». Formules autorisées : « sans commission sur tes rendez-vous » ; pour l'acompte : « versé directement sur ton compte Stripe (seuls les frais Stripe s'appliquent) ».
- Faits vérifiés sur gloova.fr le 16/12 : liste d'attente en ligne, Ultra = 30 SMS par mois inclus, rappels SMS en option (packs) sur toutes les formules, acompte sur Pro+ et Ultra.

## Instagram : vues et hashtags (Marc + Karim, 16/12/2026)
- **1 publication par jour maximum** (grille + reels), horaires alternés 12 h 30 / 19 h. Les rangées de 3 du feed sont étalées sur 3 jours (droite, milieu, gauche) ; un post peut prendre la case d'un autre post de la même couleur.
- **Reels d'abord** : 3 à 4 par semaine. Les reels qui ne sont pas dans le motif sont publiés **hors grille** (`share_to_feed` false, onglet Reels seulement).
- **5 hashtags maximum** (limite Instagram), jeu différent à chaque post : métier + réservation/agenda + #gloova. Jeux : A esthétique, B ongles, C cils, D coiffure, E massage, F lancement, G Belgique/Suisse (voir outil/marques/gloova-hashtags.md).
- **1re ligne de la légende = mots-clés de recherche** (« Réservation en ligne… », « Agenda en ligne… »), puis le texte, puis **une question**. La même question va dans `commentaire_epingle` (posté automatiquement, Karim l'épingle).
- Pas de logo en ouverture d'un reel ; accroche = le problème de la pro en 2 secondes.
- Toujours interdit : nom ou prix d'un concurrent (seule formule : « plus de 50 € par mois »), témoignage inventé, « essai gratuit » (dire « Gratuit pour commencer »).
- Série « reels-marc-1612 » : 10 reels (videos/gloova/reels-marc, outil/reels_marc.py), docs `contents/rm-*` en `to_validate`.

## Les 5 niveaux (Karim, 02/01/2027)

Chaque nouveau contenu Gloova pour Instagram ou Facebook porte un `niveau` (1 à 5) et un `objectif`.
Rien de ce qui est déjà prévu n'est modifié (tendances, matchs, conseils, posts Gloova, reels).
Consignes et posts en réserve : `outil/marques/gloova-niveaux.md`.
