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
bons cadeaux et acompte = paiement en ligne activé (1,5 % prélevé) ; parrainage clientes désactivé par défaut.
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
