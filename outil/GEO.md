# Test GEO de la semaine (JBKT et Gloova)

Décidé par Karim le 13/11/2026 : chaque lundi, l'outil mesure si les IA citent JBKT et Gloova sur les questions des clients,
puis oriente les contenus automatiques de la semaine vers les questions où la marque est absente.
On ne publie pas plus : on publie mieux ciblé.

Base de l'outil : artifact `215e6505-5f68-4a59-8694-595b631af2eb`, document `geo/<marque>` (marque = `jbkt` ou `gloova`).
Questions : `outil/geo/questions.json` (ne pas les changer d'une semaine à l'autre : c'est ce qui rend l'évolution lisible ;
on peut en ajouter, jamais en retirer sans l'accord de Karim).

## 1. Poser chaque question

Pour chaque question de chaque marque :
1. Lancer une recherche web (WebSearch, mode `standard`) avec la question telle qu'elle est écrite.
2. Lire les résultats comme un assistant IA qui doit répondre au client, et noter :
   - `cite` : une page du site de la marque (`site` dans questions.json) fait partie des résultats ;
     noter l'adresse de la page dans `page` ;
   - `mention` : le site n'apparaît pas, mais la marque est nommée dans un résultat d'un autre site (annuaire, comparatif, article) ;
   - `absent` : ni l'un ni l'autre.
3. `others` : les 3 à 5 entreprises, logiciels ou sites qui ressortent à la place (noms courts, ex. « Planity », « Booksy »,
   « agence X »). Ne pas mettre de sites génériques (Wikipédia, Pages Jaunes) sauf s'ils répondent vraiment.
4. Ne rien deviner : uniquement ce que montrent les résultats de la recherche.

## 2. Choisir les sujets prioritaires

Par marque, marquer `priority: true` sur **2 questions** au plus, parmi les `absent` (sinon les `mention`) :
- celles qu'un contenu du site peut vraiment couvrir sans rien inventer (pas de prix JBKT, pas de fonction Gloova qui n'existe pas) ;
- pas une question déjà choisie lors des 3 semaines précédentes (voir `outil/geo/priorites.md`), sauf si plus aucune autre n'est possible.

Écrire ensuite `outil/geo/priorites.md` (remplacer le fichier) :
```
# Priorités GEO de la semaine du <lundi>
## jbkt
1. « <question> » : absent · cités à la place : … · angle conseillé : <ce que la page doit répondre, en une phrase>
2. …
## gloova
…
## Historique
- <lundi> · jbkt : « … », « … » · gloova : « … », « … »
(garder les 8 dernières semaines)
```
Ces priorités sont lues par la tâche « Contenu SEO automatique » (outil/CONTENU-AUTO.md) le lundi et le jeudi.

## 3. Enregistrer dans l'outil

1. Lire `geo/<marque>` (db_get) pour garder `history` et `refreshed`.
2. Écrire (db_write `set`) :
```json
{
  "brand_id": "jbkt",
  "updated_at": "<maintenant, ISO>",
  "engine": "Claude avec recherche web",
  "questions": [{"q": "…", "result": "absent", "page": "…", "others": ["…"], "priority": true}],
  "history": [{"date": "AAAA-MM-JJ", "cite": 2, "mention": 1, "total": 12}],
  "notes": ["1 ou 2 phrases simples : ce qui a changé depuis la semaine dernière et ce que les contenus de la semaine vont viser."],
  "refreshed": [/* conservé tel quel */]
}
```
`history` : ajouter la ligne du jour à la fin, garder les 26 dernières.
3. Commit et push de `outil/geo/priorites.md`.
4. Résumé court : score par marque (cité ou nommé / total), et les 2 sujets prioritaires de chaque marque.

## 4. Corriger tout seul (décidé par Karim le 16/11/2026)

Le test ne sert à rien s'il ne fait que constater. Après l'étape 3, l'outil **agit lui-même** sur ce qu'il a vu, dans ces limites :
au plus **2 pages corrigées par marque et par semaine** (les 2 questions `priority: true`), rien d'inventé, jamais changer l'adresse d'une page,
jamais dénigrer un concurrent, jamais de prix JBKT. Si la construction du site échoue : annuler la modification de cette page.

### 4.1 Rendre la page facile à citer par une IA
Pour chaque question prioritaire, ouvrir la page indiquée dans `questions.json` (Gloova : dépôt `gloomy-site` ; JBKT : dépôt `site-jbkt`).
Si aucune page n'existe, en créer une en suivant `outil/CONTENU-AUTO.md`. Sinon, l'améliorer :
1. **Réponse directe** : les 2 premières phrases sous le titre répondent à la question telle qu'elle est posée, en nommant la marque
   (« Gloova est un agenda en ligne pour… »). Pas d'introduction générale avant.
2. **« En bref »** : 3 à 5 puces factuelles juste après (pour qui, ce que ça fait, formule et prix TTC pour Gloova, sans commission sur les rendez-vous).
3. **Comparaison honnête** si la question compare des outils (« alternative à… », « … ou … ») : seulement des faits lus le jour même sur le site
   officiel de chaque outil (avec la date de vérification écrite sous le tableau) ; si un fait n'est pas vérifiable, ne pas le mettre.
4. **FAQ visible + JSON-LD `FAQPage`** qui reprend la question exacte et 2 ou 3 questions voisines.
5. **« Mis à jour le <date> »** visible, et `dateModified` dans le JSON-LD.
6. **Liens** : 2 liens internes depuis des pages proches vers cette page, et un lien vers chaque fiche d'annuaire déjà publique (liste plus bas).
7. Construire le site (Gloova : `npm ci` puis `npm run build`), commit, push (IndexNow part tout seul au déploiement), vérifier que l'adresse répond.

### 4.2 Se faire inscrire là où les IA vont chercher
Dans `others`, repérer les annuaires et comparatifs cités au moins 2 semaines de suite (ex. Capterra, GetApp, AlternativeTo, Hackceleration, Tool-Advisor) :
- **annuaire** où la marque n'est pas inscrite : l'ajouter à la liste « Fiches annuaires » ci-dessous avec l'adresse d'inscription gratuite
  (ne jamais cocher une offre payante). L'inscription demande un compte : action pour Karim (`statut: "karim"`).
- **article ou comparatif** : relever le contact de l'auteur sur sa page contact (jamais deviner une adresse) et préparer un e-mail court
  (3 phrases, sans flatterie, sans lien de suivi) proposant d'ajouter la marque, enregistré avec `statut: "to_validate"`. Ne jamais l'envoyer.

### 4.3 Noter ce qui a été fait
Dans `geo/<marque>`, champ `actions` (garder les 30 dernières) :
`{"date": "AAAA-MM-JJ", "type": "page" | "annuaire" | "contact", "cible": "<question ou site>", "fait": "<1 phrase>", "url": "…", "statut": "fait" | "karim" | "to_validate"}`.
Le résumé final liste ces actions. La page SEO de l'outil les affiche sous « Ce que l'outil a corrigé ».


## Mise à jour du 15/12/2026 : viser aussi la longue traîne (demandée par Karim : « améliore »)

Constat : Gloova est à 0/12 depuis 6 semaines sur les 12 questions générales. Ces questions sont tenues par de gros sites
(Booksy, Zenoti, Capterra, comparatifs) et un site jeune ne les gagne pas en quelques semaines, même avec de bonnes pages.
On garde les 12 questions (pour suivre l'évolution), mais on ajoute des questions plus précises que Gloova peut gagner vite :
`longue_traine` dans `outil/geo/questions.json` (nouvelles fonctions, Belgique / Suisse, iPad, acompte, lien en bio).

Ce qui change dans le test du lundi :
1. Poser AUSSI chaque question `longue_traine` (mêmes règles que l'étape 1). Dans `geo/gloova`, les noter avec `"type": "longue_traine"`.
2. Score : deux nombres dans `history` → `{"date", "cite", "mention", "total", "lt_cite", "lt_mention", "lt_total"}`.
   Le résumé dit « générales x/12, longue traîne y/8 ».
3. Priorités Gloova (étape 2) : **1 question générale + 1 question longue traîne** (au lieu de 2 générales).
   La question longue traîne choisie n'a pas encore de page dédiée de préférence ; la page est créée le mercredi
   (voir `outil/CONTENU-AUTO.md`, « Gloova — page réponse du mercredi »).
4. Annuaires : si une action `karim` attend depuis 2 semaines ou plus, la remettre EN PREMIER dans le résumé avec le texte prêt
   (kit `claude/kit-annuaires-geo.md` du projet), en une ligne par action : c'est le vrai frein (les IA citent surtout les annuaires).

## Fiches annuaires à relier aux sites (depuis le 16/11/2026)

Inscriptions faites le 16/11 : à chaque test GEO du lundi, chercher si la fiche est en ligne (recherche web sur le nom + l'annuaire).
Dès qu'une fiche est publique, ajouter son adresse dans le `sameAs` du JSON-LD de la page d'accueil (site-jbkt : `index.html`,
bloc `ProfessionalService` ; gloomy-site : `api/seo.js`), vérifier le build, commit et push, puis cocher ici. Ne jamais ajouter une fiche non publique.

JBKT :
- [x] La Fabrique du Net : https://www.lafabriquedunet.fr/agences/agence/jbkt-solutions-digitales (en ligne au contrôle du 23/11 ; c'est elle qui fait nommer JBKT le 07/12 sur « agence digitale dans le Bas-Rhin pour automatiser »), ajoutée dans `sameAs` et liée depuis /logiciel-metier-sur-mesure et /logiciel-suivi-de-production. À vérifier par Karim : la fiche indique « Basée à Philippsbourg » alors que le site dit Strasbourg (toujours le cas au contrôle du 21/12 : « 17 Rue des Prés, 57230 Philippsbourg »). Le 14/12, elle ne ressortait plus ; le 21/12 elle fait de nouveau nommer JBKT sur « automatiser les tâches ». Liée en plus depuis les articles « automatiser les tâches », « Google et ChatGPT », « bons d'intervention » et la page Mulhouse-Colmar (21/12), et depuis l'article « prix d'un logiciel métier » (28/12). Le 28/12 : la fiche ne ressort sur aucune question et n'a pas pu être relue (lecture refusée par l'outil) ; JBKT n'apparaît dans aucune des 4 listes Strasbourg de La Fabrique du Net relues ce jour-là (logiciel, site internet, marketing digital, application mobile).
- [ ] Pages Jaunes (envoyée le 16/11, en modération ; toujours introuvable aux contrôles du 23/11, du 30/11, du 07/12, du 14/12, du 21/12 et du 28/12)
- [ ] Fiche Google (créée le 16/11, attend la vidéo de validation de Karim ; introuvable aux contrôles du 07/12, du 14/12, du 21/12 et du 28/12) : ajouter le lien Google Maps une fois validée
- [ ] Codeur.com (compte existant : demander à Karim l'adresse du profil public ; ressort sur 4 questions les 30/11 et 07/12, sur 3 le 14/12 : application Alsace, prix logiciel, Mulhouse-Colmar ; sur 4 le 21/12 : logiciel Strasbourg, application Alsace, prix logiciel, Mulhouse-Colmar ; sur 4 le 28/12 : les mêmes)
- [ ] Sortlist (à créer par Karim dans son Chrome ; ressort encore les 23/11, 30/11, 07/12, 14/12, 21/12 et 28/12 sur « logiciel métier Strasbourg » (Talentic) et « site internet PME » (StriQ))
- [ ] Malt (dans le kit annuaires) : ressort 2 semaines de suite (14/12 : application Alsace, Mulhouse-Colmar ; 21/12 : aussi site PME et automatiser ; 28/12 : site PME, automatiser, Mulhouse-Colmar, application Alsace). Vérifier si un profil JBKT est possible ; demande un compte : action pour Karim.
- [ ] France Num (francenum.gouv.fr, agences web Strasbourg référencées) : ressort 2 semaines de suite (site PME ; le 21/12 aussi la page activateur d'Azinove sur « logiciel Strasbourg » et « automatiser » ; encore les deux le 28/12, avec la liste « agences web Strasbourg » sur « site PME »). Vérifier si JBKT peut y être référencée : à décider par Karim.
- [ ] Digitiz, article « Les meilleures agences web en France en 2026 » (digitiz.fr/agences-web, aussi digitiz.fr/annuaire/agences-web le 23/11) : cité le 16/11, le 23/11, le 30/11, le 07/12, le 14/12, le 21/12 et le 28/12 (les 14/12, 21/12 et 28/12 : digitiz.fr/creation-logiciel-sur-mesure sur « prix logiciel »). Pas de formulaire d'inscription ; e-mail à l'auteur préparé dans l'outil (à valider, jamais envoyé automatiquement).

Gloova :
- [ ] AlternativeTo (envoyée le 16/11, file d'attente longue ; alternativeto.net/software/gloova répond encore 404 aux contrôles du 23/11, du 30/11 et du 07/12 ; non vérifiable les 14/12, 21/12 et 28/12, la page n'a pas pu être lue ; ne ressort dans aucune recherche le 28/12)
- [x] G2 : https://www.g2.com/products/gloova/reviews (en ligne le 16/11/2026, compte contact@gloova.fr). Liens G2 retirés du site le 19/11 (commit « liens G2 retirés ») : ne pas les remettre sans l'accord de Karim.
- [ ] Capterra / GetApp / Software Advice : non cochés exprès (Capterra = paiement au clic). Seulement si Karim le décide. Au contrôle du 21/12, des fiches Gloova sont en ligne sur Capterra (capterra.co.uk/software/1344568/Gloova, aussi .ca, .com.au, .in, .co.nz) et GetApp (getapp.com/all-software/a/gloova), éditeur « JBKT Solutions Digitales », 0 avis, sans lien vers gloova.fr : pas ajoutées au `sameAs` tant que Karim n'a pas confirmé. Toujours en ligne le 28/12 (capterra.co.uk, .in, .ca et getapp.com ressortent sur une recherche « Gloova ») ; Gloova absente de la 1re page des listes salon de capterra.fr et getapp.fr.
- [ ] Appvizer (formulaire d'inscription en panne le 16/11 : réessayer)
- [ ] Tool-Advisor, annuaire gratuit (ressort encore sur 4 questions les 07/12 et 14/12, sur 5 le 21/12, sur 5 le 28/12 ; Gloova absente des 14 logiciels de sa liste, relue le 28/12) : sur https://tool-advisor.fr/contact/ choisir « Je souhaite ajouter mon logiciel à l'annuaire (gratuit) ». Ne PAS choisir « être présent sur un comparatif » (payant). Action pour Karim.
- [ ] Hack'celeration, comparatif « Meilleur logiciel institut de beauté et spa » (Romain Cochard, hello@hackceleration.com affiché sur la page) : cité 8 fois de suite (encore le 28/12, 4 questions ; Gloova toujours absente des 6 logiciels du comparatif : Booksy, SumUp, Planity, Fresha, Zenoti, Treatwell) ; e-mail préparé dans l'outil (à valider, jamais envoyé automatiquement).
- [ ] Capterra en fiche gratuite seule (sans campagne au clic) : à vérifier sur digitalmarkets.gartner.com avant d'inscrire, accord de Karim
- [ ] La Fabrique du Net, rubrique logiciels (annuaire gratuit) : citée le 16/11, le 23/11, le 30/11, le 07/12, le 14/12, le 21/12 et le 28/12 (fiches Welcome RDV, Kiute, Kard, guide « site internet institut de beauté »). Inscription gratuite sur https://www.lafabriquedunet.fr/logiciels/inscrire-mon-logiciel (ne pas prendre « Logiciel Certifié » ni les options sponsorisées, payantes). Demande un compte : action pour Karim.
