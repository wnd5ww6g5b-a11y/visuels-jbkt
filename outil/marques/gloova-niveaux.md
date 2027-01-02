# Gloova : les 5 niveaux (consignes pour l'outil, Instagram et Facebook)

Décision de Karim du 02/01/2027, après l'audit du « prompt master » Instagram et Facebook.
Version complète pour les conversations : document du projet `claude/prompt-instagram-facebook-gloova.md`.
Exemples de visuels : https://claude.ai/artifact/4zJPYyNgqHRA8GdtGgjrZn

## Ce qui ne change pas (demande expresse de Karim)

**On ne modifie rien de ce qui est déjà prévu.** Tendances du mois, focus tendance, matchs, phrases, bingo,
questions, conseils, posts Gloova, reels : tout reste, aux mêmes dates, avec la même DA et le même damier.
Les niveaux s'ajoutent, ils ne remplacent rien. Aucun post déjà `scheduled` n'est déplacé, réécrit ou supprimé
à cause de ce fichier.

**Le feed reste celui de la maquette « Le feed Gloova fin janvier » validée par Karim** (rappel du 02/01/2027) :
damier, c'est-à-dire une image écrite puis une photo, en alternance ; reels hors grille, dans l'onglet Réels seulement ;
tendances de janvier, focus tendance, matchs et conseils aux dates prévues.

Les règles existantes gardent la priorité : `outil/marques/gloova.md`, `outil/PUBLIER.md`, `outil/DA-POSTS.md`,
`outil/RESEAUX.md`, `outil/TENDANCES.md`.

## À quoi servent les niveaux

Chaque post parle à une pro plus ou moins avancée. On le note pour garder un bon équilibre.

| Niveau | Où en est la pro | De quoi on parle | But | Séries qui y sont déjà |
|---|---|---|---|---|
| 1 | Ne se pose pas la question | Quotidien, humour du métier, tendances | Se reconnaître, partager | tendances, focus, matchs, phrases, bingo, reels d'humour, reels « Si j'étais… » |
| 2 | Connaît ses galères | Annulations, lapins, messages partout | Répondre en commentaire | questions |
| 3 | Cherche une solution | Rappels, acompte, réservation en ligne, sans vanter Gloova | Découvrir ce qui existe, enregistrer | conseils |
| 4 | Connaît Gloova | Fonctions, écrans, nouveautés | Donner confiance | posts « Avec Gloova », nouveautés |
| 5 | Hésite à s'inscrire | Gratuit pour commencer, prix, 0 % de commission, « on t'installe tout » | L'inscription | « Gratuit pour commencer », « 0 % de commission » |

## Consignes pour chaque NOUVEAU contenu Gloova (Instagram, Facebook)

1. Ajouter deux champs au document `contents` : `niveau` (1 à 5) et `objectif`
   (« faire réagir en commentaire », « faire partager », « faire enregistrer », « amener sur le site » ou « faire s'inscrire »).
   Ne pas les ajouter après coup sur les documents déjà programmés : ce n'est pas nécessaire.
2. Garder la répartition : environ 4 posts sur 5 aux niveaux 1 à 3, 1 sur 5 aux niveaux 4 et 5.
3. Au bilan du lundi (`outil/BILAN-LUNDI.md`), compter les posts du mois par niveau et le dire en une ligne.
   Repère au 02/01/2027, grille de janvier (31 posts) : 16 au niveau 1, 1 au niveau 2, 4 au niveau 3, 9 au niveau 4,
   1 au niveau 5. Il manque surtout des questions (niveau 2).
4. Regarder d'abord les inscriptions (source d'inscription dans Supabase), puis les clics vers le site et les visites
   du profil, puis partages, enregistrements et commentaires, puis les vues. Aucun chiffre inventé.

## Textes (rappel des règles qui comptent ici)

- « Tu » partout, Facebook compris. Textes neutres : « pros », « clients ».
- Positionnement : « ta page reste à toi ». Ne pas écrire « Gloova n'est pas un annuaire ».
- Offre : Gratuit pour commencer (page de réservation à son nom, agenda iPhone, iPad et ordinateur, rappel par e-mail
  la veille, 5 rendez-vous par mois et 10 fiches clients) · 14 premiers jours Gloova Pro offerts, sans carte bancaire ·
  Pro dès 9,99 € TTC par mois · sans commission sur tes rendez-vous · « on t'installe tout ».
- Jamais « 30 jours d'essai », « premier mois offert », « RCS ». Jamais de faux avis ni de chiffre inventé.
- Peu de conseils, espacés. Pas de sticker à ajouter à la main en story.
- Facebook : jamais la copie du post Instagram (`outil/RESEAUX.md`). Les questions peuvent aussi servir dans le groupe
  Facebook « Remplir son agenda sans galérer ».

## Posts en réserve (série `niveaux-2027`)

Validés par Karim le 02/01/2027. Statut `reserve`, sans date ni image. Le texte de l'image est dans `texte_image`
(les mots entre crochets sont surlignés).

| Document | Niveau | Titre |
|---|---|---|
| `niv1-liberte-22h30` | 1 | Tu voulais plus de liberté. Pas répondre aux messages à 22 h 30. |
| `niv2-rdv-par-ou` | 2 | Tes rendez-vous arrivent par où ? |
| `niv3-reserver-sans-ecrire` | 3 | Et si tes clients réservaient sans t'écrire ? |
| `niv4-agenda-se-remplit` | 4 | Pendant ta pose, ton agenda se remplit. |
| `jv-g4` (déjà en réserve) | 5 | Gratuit pour commencer. |

Pour en placer un :
1. Prendre une case libre du damier. Ce sont des images écrites : elles ne vont que dans une case « image écrite »,
   jamais à la place d'une photo. Ne déplacer aucun post déjà prévu.
   Janvier 2027 est complet (un post par jour du 01 au 31) : pas avant février.
2. Dessiner le visuel avec le rendu habituel de l'outil (DA du moment, écriture fine), en s'aidant du modèle du lien ci-dessus.
3. Regarder l'image, puis donner `scheduled_at`, `feed_seq`, `image_url` et passer le document en `scheduled`,
   comme pour les autres posts (`outil/PUBLIER.md`).
4. `niv3-reserver-sans-ecrire` : à plus de deux semaines de `jv-g1` et `jv-g5` (sujets proches).

## Participation des pros

- Questions simples avec réponse en commentaire.
- Rubrique « Gloova, c'est aussi toi » : portraits de vrais salons clients, avec leur accord écrit avant de publier.
  Pas de portrait tant qu'aucun salon n'a dit oui.

## Publicité Meta

Rien n'est lancé. Trois temps prévus (découverte, considération, conversion). Le budget se décide avec Karim et Julien :
l'outil ne crée aucune campagne et ne propose aucun budget.

## Écarté à l'audit

Stratégie refaite sur 30 jours · comparaison chiffrée avec les concurrents · conseils comme pilier · sondages en story ·
coulisses filmées et témoignages (tant qu'il n'y en a pas de vrais) · fiche en 10 points par post.
