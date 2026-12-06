#!/usr/bin/env python3
"""Semaine du 7 au 13 décembre 2026 : posts JBKT, Radar VTC, Ride Radar (+ 1 Facebook Gloova à valider).
python3 outil/semaines/2026-12-07/semaine.py specs   -> écrit les JSON de rendu
"""
import json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RAW = 'https://raw.githubusercontent.com/wnd5ww6g5b-a11y/visuels-jbkt/main/images/2026/12/'
IND_FR = "Radar VTC est une app indépendante, sans lien avec les plateformes citées."
IND_UK = "Ride Radar is an independent app, not affiliated with any of the platforms mentioned."
H_RADAR = ["#ChauffeurVTC", "#VTC", "#VTCFrance", "#ChauffeurIndependant"]
H_UK = ["#PHVDriver", "#PrivateHireDriver", "#RideshareUK", "#UberDriverUK", "#BoltDriver", "#DriverTips"]
APP_FR = "https://apps.apple.com/fr/app/id6829886766"

P = []  # chaque entrée : id, nom image, script, spec, doc

def add(doc_id, img, script, spec, **doc):
    P.append({'id': doc_id, 'img': img, 'script': script, 'spec': spec, 'doc': doc})

# ---------------- JBKT Instagram 09:00 ----------------
add('eng-jbkt-20261207-post', 'ig-jbkt-1207', 'photo',
    {"brand": "jbkt", "photo": "banque/photos-unsplash/bureau-cuir-sombre.jpg", "ton": "sombre",
     "title": "Message d'absence : 4&nbsp;infos à&nbsp;mettre.", "subtitle": "Vos dates, un contact en cas d'urgence, le jour de retour, un lien utile.",
     "cta": "Enregistrez ce post", "ia": False, "size": 78},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-07T09:00', format='Photo', visual={'bg': 'nuit'},
    title="Message d'absence : 4 infos à mettre.",
    caption="Vous fermez pendant les fêtes ? Votre message d'absence peut répondre à votre place.\n\n4 infos à y mettre :\n1. Vos dates de fermeture, en entier.\n2. Qui contacter en cas d'urgence.\n3. Le jour où vous lirez à nouveau vos messages.\n4. Un lien utile : votre site, vos horaires ou votre page de commande.\n\nEnregistrez ce post pour le jour où vous l'activez.\nDémo gratuite de 30 minutes : lien en bio.",
    hashtags=["#PME", "#Entrepreneur", "#Organisation", "#Commerce"],
    checks=["DA 23/11", "Vraie photo Unsplash libre de droits", "Utile (70/30)"])

add('eng-jbkt-20261208-post', 'ig-jbkt-1208', 'mockup',
    {"brand": "jbkt", "fond": "clair", "title": "Le stock à jour, sans&nbsp;tout&nbsp;recompter.",
     "subtitle": "Exemple d'outil : alertes de stock bas, scan au téléphone, sorties en trois touches.",
     "cta": "Démo gratuite de 30 min", "mention": "Démo · données fictives", "size": 70,
     "devices": [{"type": "laptop", "src": "banque/jbkt/outils-metier/outils-metier-stock-1-ordinateur.jpg", "x": 36, "y": 600, "w": 860, "rot": 0, "z": 1},
                 {"type": "phone", "src": "banque/jbkt/outils-metier/outils-metier-stock-3-telephone.jpg", "x": 760, "y": 620, "w": 290, "rot": 0, "z": 2}]},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-08T09:00', format='Mockup', visual={'bg': 'clair'},
    title="Le stock à jour, sans tout recompter.",
    caption="Votre stock, vous le connaissez vraiment, ou vous le découvrez quand il manque ?\n\nExemple d'outil de stock que nous construisons :\n· les alertes de stock bas bien visibles\n· le scan d'un article avec le téléphone\n· les sorties enregistrées en trois touches\n· la commande fournisseur préparée à partir des alertes\n\nDémo réalisée avec des données fictives.\n\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.",
    hashtags=["#GestionDeStock", "#PME", "#Commerce", "#GrandEst"],
    checks=["Démo · données fictives", "Jamais de prix", "Mot-clé DEMO"], demo='outils-metier-stock')

add('eng-jbkt-20261209-post', 'ig-jbkt-1209', 'photo',
    {"brand": "jbkt", "photo": "banque/photos-ia/atelier.jpg", "ton": "clair",
     "title": "Fin de journée à l'atelier : 4&nbsp;points à&nbsp;cocher.", "subtitle": "Machines, commandes du lendemain, problèmes notés, poste rangé.",
     "cta": "Enregistrez ce post", "ia": True, "size": 76},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-09T09:00', format='Photo', visual={'bg': 'clair'},
    title="Fin de journée à l'atelier : 4 points à cocher.",
    caption="Le lendemain matin commence la veille au soir.\n\n4 points à cocher avant de partir :\n1. Les machines arrêtées et nettoyées.\n2. Les commandes du lendemain prêtes ou lancées.\n3. Les problèmes du jour notés, au même endroit pour tout le monde.\n4. Le poste rangé pour l'équipe du matin.\n\nEnregistrez ce post et envoyez-le à votre chef d'atelier.\n\nImage générée par IA.",
    hashtags=["#Atelier", "#Industrie", "#PME", "#Production"],
    checks=["DA 23/11", "Image générée par IA", "Utile (70/30)"])

add('eng-jbkt-20261210-post', 'ig-jbkt-1210', 'photo',
    {"brand": "jbkt", "photo": "banque/photos-ia/boulangerie.jpg", "ton": "clair",
     "title": "Un client appelle. 3&nbsp;infos à noter tout&nbsp;de&nbsp;suite.", "subtitle": "Son nom et son numéro, ce qu'il demande, et quand le rappeler.",
     "cta": "Enregistrez ce post", "ia": True, "size": 74},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-10T09:00', format='Photo', visual={'bg': 'clair'},
    title="Un client appelle. 3 infos à noter tout de suite.",
    caption="Un appel pris entre deux clients, et l'info finit sur un coin de papier.\n\n3 infos à noter à chaque appel, toujours au même endroit :\n1. Son nom et son numéro.\n2. Ce qu'il demande, en une phrase.\n3. Quand le rappeler, avec une date.\n\nUn cahier, un tableau partagé ou un outil : l'important, c'est que toute l'équipe le retrouve.\n\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.\n\nImage générée par IA.",
    hashtags=["#Commerce", "#Artisan", "#PME", "#Organisation"],
    checks=["DA 23/11", "Image générée par IA", "Utile (70/30)", "Mot-clé DEMO"])

add('eng-jbkt-20261211-post', 'ig-jbkt-1211', 'photo',
    {"brand": "jbkt", "photo": "banque/photos-unsplash/outils-mur-sombre.jpg", "ton": "sombre",
     "title": "Quel papier aimeriez-vous ne plus jamais remplir&nbsp;?", "subtitle": "Bon, fiche, carnet, tableau : dites-le en un mot.",
     "cta": "Répondez en commentaire", "ia": False, "size": 78},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-11T09:00', format='Question ouverte', visual={'bg': 'nuit'},
    title="Quel papier aimeriez-vous ne plus jamais remplir ?",
    caption="Quel papier aimeriez-vous ne plus jamais remplir ?\n\nLe bon d'intervention, la fiche de pointage, le carnet de commandes, le tableau recopié chaque semaine… Dites-le en un mot en commentaire.\n\nOn lit toutes les réponses : elles nous donnent nos prochains conseils.",
    hashtags=["#PME", "#Artisan", "#Entrepreneur", "#GrandEst"],
    checks=["DA 23/11", "Vraie photo Unsplash libre de droits", "Question facile"])

add('eng-jbkt-20261212-post', 'ig-jbkt-1212', 'mockup',
    {"brand": "jbkt", "fond": "sombre", "title": "Le devis signé devient facture, sans&nbsp;ressaisie.",
     "subtitle": "Exemple d'outil : devis en 3 étapes, signature sur téléphone, suivi des factures.",
     "cta": "Démo gratuite de 30 min", "mention": "Démo · données fictives", "size": 68,
     "devices": [{"type": "laptop", "src": "banque/jbkt/outils-metier/outils-metier-devis-factures-1-ordinateur.jpg", "x": 36, "y": 600, "w": 860, "rot": 0, "z": 1},
                 {"type": "phone", "src": "banque/jbkt/outils-metier/outils-metier-devis-factures-2-telephone.jpg", "x": 760, "y": 620, "w": 290, "rot": 0, "z": 2}]},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-12T09:00', format='Mockup', visual={'bg': 'nuit'},
    title="Le devis signé devient facture, sans ressaisie.",
    caption="Le devis tapé le soir, puis la facture retapée une semaine plus tard ?\n\nExemple d'outil devis et factures que nous construisons :\n· le devis en 3 étapes, total calculé tout seul\n· signé par le client sur son téléphone\n· la facture créée depuis le devis, sans ressaisie\n· le suivi des factures payées et en retard\n\nDémo réalisée avec des données fictives.\n\nDémo gratuite de 30 minutes : lien en bio.",
    hashtags=["#Artisan", "#Devis", "#Facturation", "#PME"],
    checks=["Démo · données fictives", "Jamais de prix"], demo='outils-metier-devis-factures')

add('eng-jbkt-20261213-post', 'ig-jbkt-1213', 'photo',
    {"brand": "jbkt", "photo": "banque/photos-ia/bureau.jpg", "ton": "clair",
     "title": "Janvier se prépare maintenant : 4&nbsp;choses à&nbsp;planifier.", "subtitle": "Congés de l'équipe, commandes, entretien des machines, objectifs du trimestre.",
     "cta": "Enregistrez ce post", "ia": True, "size": 72},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-13T09:00', format='Photo', visual={'bg': 'clair'},
    title="Janvier se prépare maintenant : 4 choses à planifier.",
    caption="La rentrée de janvier se joue avant les fêtes.\n\n4 choses à planifier dès cette semaine :\n1. Les congés de l'équipe, écrits quelque part où tout le monde les voit.\n2. Les commandes fournisseurs de début janvier.\n3. L'entretien des machines ou des véhicules pendant la fermeture.\n4. 2 ou 3 objectifs simples pour le premier trimestre.\n\nEnregistrez ce post et partagez-le avec votre associé.\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.\n\nImage générée par IA.",
    hashtags=["#PME", "#Organisation", "#Entrepreneur", "#GrandEst"],
    checks=["DA 23/11", "Image générée par IA", "Utile (70/30)", "Mot-clé DEMO"])

# ---------------- JBKT Facebook ----------------
add('fb-jbkt-20261207', 'fb-jbkt-1207', 'photo',
    {"brand": "jbkt", "photo": "banque/photos-ia/bureau.jpg", "ton": "clair",
     "title": "Suivi des devis : un tableau en 5&nbsp;colonnes.", "subtitle": "Date d'envoi, client, objet, date de relance, réponse.",
     "cta": "À garder", "ia": True, "size": 76},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-07T12:30', format='image',
    title="Facebook : suivi des devis en 5 colonnes",
    caption="Un devis envoyé, puis plus de nouvelles ? Le plus souvent, ce n'est pas un non : c'est un oubli, des deux côtés.\n\nUn tableau tout simple suffit pour ne plus en perdre, avec 5 colonnes :\n1. La date d'envoi\n2. Le client\n3. L'objet du devis\n4. La date de relance (par exemple 7 jours après l'envoi)\n5. La réponse : oui, non ou en attente\n\nChaque lundi, vous filtrez sur « en attente » et vous relancez ceux dont la date est passée.\n\nQuand les devis se comptent par dizaines, un outil peut vous dire tout seul qui relancer, et quand. C'est ce que nous construisons pour les PME d'Alsace et du Grand Est.\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Conseil à garder", "Image générée par IA", "Jamais de prix"])

add('fb-jbkt-20261209', 'fb-jbkt-1209', 'photo',
    {"brand": "jbkt", "photo": "banque/photos-unsplash/entrepot.jpg", "ton": "clair",
     "title": "Vos commandes fournisseurs, vous les passez&nbsp;comment&nbsp;?", "subtitle": "A : téléphone · B : e-mail · C : site du fournisseur · D : un outil.",
     "cta": "Répondez en commentaire", "ia": False, "size": 72},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-09T12:30', format='image',
    title="Facebook : commandes fournisseurs (A, B, C, D)",
    caption="Petite question pour les patrons d'atelier, de commerce ou de chantier : vos commandes fournisseurs, vous les passez comment ?\n\nA : par téléphone\nB : par e-mail\nC : sur le site du fournisseur\nD : avec un outil qui prépare la commande quand le stock baisse\n\nRépondez juste par une lettre en commentaire. Et si vous faites un peu de tout, dites-nous ce qui vous prend le plus de temps.",
    checks=["Écrit pour Facebook", "Question facile", "Vraie photo Unsplash libre de droits"])

add('fb-jbkt-20261211', 'fb-jbkt-1211', 'photo',
    {"brand": "jbkt", "photo": "banque/photos-ia/atelier.jpg", "ton": "clair",
     "title": "La production, suivie en direct depuis le&nbsp;bureau.", "subtitle": "Exemple d'outil que nous construisons : chaque poste saisit, le bureau voit l'avancement.",
     "cta": "Démo gratuite de 30 min", "ia": True, "size": 72},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-11T19:30', format='image',
    link='https://www.jbktsolutionsdigitales.fr/logiciel-suivi-de-production',
    title="Facebook : suivi de production (lien du site)",
    caption="Où en est la commande ? Pour le savoir, il faut souvent descendre à l'atelier, ou appeler quelqu'un.\n\nUn logiciel de suivi de production simple, c'est :\n· chaque poste note ce qui est fait, sur une tablette\n· le bureau voit l'avancement en direct\n· les retards se voient avant qu'il ne soit trop tard\n\nOn construit ce type d'outil sur mesure pour les ateliers et les PME industrielles du Grand Est. Tout est expliqué ici :\nhttps://www.jbktsolutionsdigitales.fr/logiciel-suivi-de-production\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Lien du site en entier", "Image générée par IA", "Jamais de prix"])

# ---------------- Radar VTC Instagram 18:00 ----------------
add('eng-radar-20261207-post', 'ig-radar-1207', 'photo',
    {"brand": "radar", "photo": "banque/photos-ia/autoroute.jpg", "ton": "sombre",
     "title": "26,50 € pour 37&nbsp;minutes. Tu la&nbsp;prends&nbsp;?", "subtitle": "Exemple : 19 km de course, plus 4 km et 9 minutes d'approche.",
     "cta": "Réponds OUI ou NON", "ia": True, "size": 80},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-07T18:00', format='Tu la prends ?', visual={'bg': 'encre'},
    offre={"prix": "26,50 €", "km": "19 km", "min": "28 min", "approche": "4 km · 9 min"},
    title="26,50 € pour 37 minutes. Tu la prends ?",
    caption="26,50 € pour 37 minutes : tu la prends ?\n\nOffre d'exemple : 19 km et 28 minutes de course, plus 4 km et 9 minutes d'approche.\nApproche comprise :\n→ 26,50 ÷ (19 + 4 km) = 1,15 €/km\n→ 26,50 ÷ (28 + 9 min) × 60 = 42,97 €/h\n\nAvec ton seuil à toi, c'est OUI ou NON ? Réponds en commentaire. Le verdict demain.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Offre d'exemple", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261208-post', 'ig-radar-1208', 'photo',
    {"brand": "radar", "photo": "banque/photos-ia/volant.jpg", "ton": "sombre",
     "title": "1,15 €/km. Le verdict dépend de&nbsp;ton&nbsp;seuil.", "subtitle": "L'offre d'hier : sans compter l'approche, tu aurais cru 1,39 €/km.",
     "cta": "Essai gratuit 7 jours", "ia": True, "size": 80},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-08T18:00', format='Le verdict', visual={'bg': 'encre'},
    title="1,15 €/km. Le verdict dépend de ton seuil.",
    caption="Le verdict de l'offre d'hier : 26,50 € pour 19 km de course, plus 4 km et 9 minutes d'approche.\n\nSans l'approche, on se dit :\n→ 26,50 ÷ 19 km = 1,39 €/km\n→ 26,50 ÷ 28 min × 60 = 56,79 €/h\nAvec l'approche, la vraie valeur :\n→ 26,50 ÷ (19 + 4 km) = 1,15 €/km\n→ 26,50 ÷ (28 + 9 min) × 60 = 42,97 €/h\n\nAvec un seuil à 1,20 €/km, c'est non. Avec un seuil à 1,10 €/km, c'est oui. Dans Radar VTC, tu règles ton seuil et le verdict suit.\n\nEt toi, tu l'avais prise ?\nEssai gratuit 7 jours sur l'App Store.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Suite du post de lundi", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261209-post', 'ig-radar-1209', 'photo',
    {"brand": "radar", "photo": "banque/photos-ia/pluie.jpg", "ton": "sombre",
     "title": "Après une longue course, tu&nbsp;fais&nbsp;quoi&nbsp;?", "subtitle": "A : tu attends une offre sur place · B : tu reviens vers ta zone.",
     "cta": "Réponds A ou B", "ia": True, "size": 82},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-09T18:00', format='A ou B', visual={'bg': 'encre'},
    title="Après une longue course, tu fais quoi ?",
    caption="Une longue course te pose loin de ta zone. Tu fais quoi ?\n\nA : tu attends une offre sur place\nB : tu reviens vers ta zone habituelle\n\nRéponds A ou B en commentaire, et dis pourquoi.\nCommente RADAR et je t'envoie le lien de l'essai gratuit en privé.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question facile", "Mot-clé RADAR", "Image générée par IA"])

add('eng-radar-20261210-post', 'ig-radar-1210', 'photo',
    {"brand": "radar", "photo": "banque/photos-ia/telephone-nuit.jpg", "ton": "sombre",
     "title": "9,40 € et 3,5&nbsp;km d'approche. Tu&nbsp;la&nbsp;prends&nbsp;?", "subtitle": "Exemple : 3,8 km de course. L'approche, c'est presque la moitié du trajet.",
     "cta": "Réponds OUI ou NON", "ia": True, "size": 76},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-10T18:00', format='Tu la prends ?', visual={'bg': 'encre'},
    offre={"prix": "9,40 €", "km": "3,8 km", "min": "11 min", "approche": "3,5 km · 8 min"},
    title="9,40 € et 3,5 km d'approche. Tu la prends ?",
    caption="9,40 € pour une petite course, mais une approche presque aussi longue. Tu la prends ?\n\nOffre d'exemple : 3,8 km et 11 minutes de course, plus 3,5 km et 8 minutes d'approche.\nSans l'approche : 9,40 ÷ 3,8 km = 2,47 €/km.\nApproche comprise :\n→ 9,40 ÷ (3,8 + 3,5 km) = 1,29 €/km\n→ 9,40 ÷ (11 + 8 min) × 60 = 29,68 €/h\n\nOUI ou NON ? Réponds en commentaire.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Offre d'exemple", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261211-post', 'ig-radar-1211', 'photo',
    {"brand": "radar", "photo": "banque/photos-ia/cafe.jpg", "ton": "sombre",
     "title": "Soirées de fêtes : 4&nbsp;réflexes avant de&nbsp;partir.", "subtitle": "Plein ou recharge, eau et chargeur, pauses prévues, chaque course notée.",
     "cta": "Enregistre ce post", "ia": True, "size": 80},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-11T18:00', format='Astuce', visual={'bg': 'encre'},
    title="Soirées de fêtes : 4 réflexes avant de partir.",
    caption="Décembre, ce sont des soirées longues. 4 réflexes avant de partir :\n\n1. Le plein ou la recharge, avant de te connecter.\n2. De l'eau et un chargeur dans la voiture.\n3. Tes pauses prévues à l'avance : la fatigue arrive sans prévenir.\n4. Chaque course notée (prix, km, minutes), pour savoir ce que ta soirée t'a vraiment rapporté.\n\nEnregistre ce post et envoie-le à un collègue chauffeur.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Utile (70/30)", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261212-post', 'ig-radar-1212', 'photo',
    {"brand": "radar", "photo": "banque/photos-ia/route.jpg", "ton": "sombre",
     "title": "Le plein, tu le fais&nbsp;quand&nbsp;?", "subtitle": "A : avant de commencer · B : quand le voyant s'allume.",
     "cta": "Réponds A ou B", "ia": True, "size": 86},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-12T18:00', format='A ou B', visual={'bg': 'encre'},
    title="Le plein, tu le fais quand ?",
    caption="Le plein (ou la recharge), tu le fais quand ?\n\nA : avant de commencer ta journée\nB : quand le voyant s'allume\n\nRéponds A ou B en commentaire. Tague un collègue chauffeur qui fait toujours B.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question facile", "Image générée par IA"])

add('eng-radar-20261213-post', 'ig-radar-1213', 'mockup',
    {"brand": "radar", "fond": "clair", "title": "Rentable ou pas, en&nbsp;un&nbsp;toucher.",
     "subtitle": "Capture réelle de l'app : « Analyser une offre », tout en haut de l'accueil.",
     "cta": "Essai gratuit 7 jours", "mention": "Capture réelle", "mention_pos": "haut", "size": 72,
     "devices": [{"type": "phone", "src": "banque/radar/radar-accueil.jpg", "x": 500, "y": 450, "w": 500, "rot": 4, "z": 2}]},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-13T18:00', format='Mockup (vraie capture)', visual={'bg': 'gris'},
    title="Rentable ou pas, en un toucher.",
    caption="Une offre arrive. Tu fais une capture, tu touches « Analyser une offre ».\n\nRadar VTC te donne le €/km et le €/h, approche comprise, et un verdict par rapport à ton seuil. Sur l'accueil, tu vois aussi ta journée et les avions qui arrivent dans l'heure. L'image est une vraie capture de l'app.\n\nCommente RADAR et je t'envoie le lien de l'essai gratuit en privé. 7 jours, sans engagement, sur iPhone.",
    hashtags=H_RADAR, checks=["Vraie capture", "Aucune promesse", "Mot-clé RADAR"])

# ---------------- Radar VTC Facebook ----------------
add('fb-radar-20261208', 'fb-radar-1208', 'photo',
    {"brand": "radar", "photo": "banque/photos-ia/pluie.jpg", "ton": "sombre",
     "title": "En décembre, tu roules plus le&nbsp;soir&nbsp;?", "subtitle": "A : oui, plus le soir · B : pareil · C : moins, je lève le pied.",
     "cta": "Réponds en commentaire", "ia": True, "size": 82},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-08T12:30', format='image',
    title="Facebook : en décembre, tu roules plus le soir ? (A, B, C)",
    caption="Question du jour pour les chauffeurs : en décembre, tu changes tes horaires ?\n\nA : oui, je roule plus le soir\nB : pareil que d'habitude\nC : moins, je lève le pied pour les fêtes\n\nRéponds juste A, B ou C en commentaire. Et si tu as une astuce pour tenir les soirées de décembre, partage-la : elle servira à d'autres.\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Question facile", "Image générée par IA"])

add('fb-radar-20261210', 'fb-radar-1210', 'photo',
    {"brand": "radar", "photo": "banque/photos-ia/support.jpg", "ton": "sombre",
     "title": "Tes frais de décembre : 4&nbsp;reçus à&nbsp;garder.", "subtitle": "Carburant ou recharge, péages et parkings, lavages, entretien.",
     "cta": "À garder", "ia": True, "size": 80},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-10T12:30', format='image',
    title="Facebook : 4 reçus à garder",
    caption="Fin d'année : le bon moment pour ranger tes reçus avant qu'ils ne disparaissent.\n\n4 reçus à garder chaque mois :\n1. Carburant ou recharge\n2. Péages et parkings\n3. Lavages de la voiture\n4. Entretien et réparations\n\nLe plus simple : une photo de chaque reçu, dans un dossier par mois sur ton téléphone. Ce qui est déductible ou non, c'est ton comptable qui te le dira.\n\nEt avec tes frais du mois divisés par tes km, tu connais ton vrai coût par km : c'est la base pour régler ton seuil.\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Conseil à garder", "Aucune promesse", "Image générée par IA"])

add('fb-radar-20261212', 'fb-radar-1212', 'mockup',
    {"brand": "radar", "fond": "sombre", "title": "Les trains et les avions qui&nbsp;arrivent.",
     "subtitle": "Capture réelle de l'app : les prochaines arrivées, en direct.",
     "cta": "Essai gratuit 7 jours", "mention": "Capture réelle", "mention_pos": "haut", "size": 72,
     "devices": [{"type": "phone", "src": "banque/radar/radar-arrivees.jpg", "x": 500, "y": 450, "w": 500, "rot": -4, "z": 2}]},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-12T19:30', format='image', link=APP_FR,
    title="Facebook : trains et avions qui arrivent (App Store)",
    caption="Un train ou un avion qui arrive, ce sont des clients qui sortent en même temps.\n\nDans Radar VTC, l'écran « Arrivées » montre les prochains trains et avions, en direct, avec l'heure et la distance. L'image est une vraie capture de l'app.\n\nRadar VTC, c'est aussi l'analyse d'une offre en une capture (€/km et €/h, approche comprise), les zones qui paient et ton historique.\nEssai gratuit 7 jours, sans engagement, sur iPhone :\nhttps://apps.apple.com/fr/app/id6829886766",
    checks=["Écrit pour Facebook", "Lien App Store en entier", "Vraie capture", "Aucune promesse"])

# ---------------- Ride Radar Instagram + Facebook 19:00 ----------------
def uk(day, title_html, title, subtitle, photo, cta, caption, checks, size=80, **extra):
    add(f'uk-202612{day:02d}', f'ig-rideradar-12{day:02d}', 'photo',
        {"brand": "rideradar", "photo": f"banque/photos-ia/{photo}.jpg", "ton": "sombre", "title": title_html,
         "subtitle": subtitle, "cta": cta, "ia": True, "size": size},
        brand_id='rideradar', channel='instagram', scheduled_at=f'2026-12-{day:02d}T19:00', format='Photo', visual={'bg': 'encre'},
        title=title, caption=caption + f"\n\n{IND_UK}\nAI-generated image.", hashtags=H_UK,
        checks=["AI photo, no people, no app screen", "No earnings promise", "Independence line"] + checks,
        facebook_page="Rideradar (1410746815462808)", **extra)

uk(7, "Good £/mile. Slow&nbsp;£/hr.", "Good £/mile. Slow £/hr.",
   "£18.60 for 9.4 mi in traffic: £1.77/mile, but £29.37/hr.", "rue-uk", "7-day free trial",
   "A good £/mile can still be a slow job.\n\nExample only: £18.60 for a 9.4-mile trip that takes 32 minutes in traffic, with a 1.1-mile pickup (6 min).\n→ £18.60 ÷ (9.4 + 1.1 mi) = £1.77/mile\n→ £18.60 ÷ (32 + 6 min) × 60 = £29.37/hr\n\nRide Radar shows both numbers for every offer, pickup included.\niPhone · 7-day free trial · link in bio",
   ["Maths checked"])
uk(8, "Your break: fixed time or&nbsp;when&nbsp;it's&nbsp;quiet?", "Your break: fixed time or when it's quiet?",
   "A: same time every shift · B: when the offers slow down.", "cafe-uk-sombre", "Reply A or B",
   "Your break: how do you plan it?\n\nA: same time every shift\nB: when the offers slow down\n\nReply A or B in the comments. Tag a driver mate.",
   ["Easy question"], size=76)
uk(9, "December: 4&nbsp;receipts to&nbsp;keep.", "December: 4 receipts to keep.",
   "Fuel or charging, tolls and parking, car washes, servicing.", "telephone-nuit", "Save this post",
   "End of the year: keep your receipts before they disappear.\n\n1. Fuel or charging\n2. Tolls and parking\n3. Car washes\n4. Servicing and repairs\n\nA photo of each one, in a folder per month on your phone. What you can claim is a question for your accountant.\n\nSave this post and send it to a driver mate.",
   ["Useful post"])
uk(10, "£11.40 with a 2.8-mile pickup. Would&nbsp;you&nbsp;take&nbsp;it?", "£11.40 with a 2.8-mile pickup. Would you take it?",
   "Example only: a 4.2-mile trip. The pickup is 40% of the miles.", "route", "Reply YES or NO",
   "£11.40 for a short trip, with a long pickup. Would you take it?\n\nExample only: a 4.2-mile trip (14 min), with a 2.8-mile pickup (9 min).\nTrip only: £11.40 ÷ 4.2 mi = £2.71/mile.\nPickup included:\n→ £11.40 ÷ (4.2 + 2.8 mi) = £1.63/mile\n→ £11.40 ÷ (14 + 9 min) × 60 = £29.74/hr\n\nYES or NO? Tell us in the comments.",
   ["Maths checked"], size=72)
uk(11, "Party season: 4&nbsp;habits before a&nbsp;late&nbsp;shift.", "Party season: 4 habits before a late shift.",
   "Fuel or charge, water and a charger, planned breaks, every job logged.", "autoroute", "Save this post",
   "December means long nights. 4 habits before a late shift:\n\n1. Fuel up or charge before you log on.\n2. Water and a phone charger in the car.\n3. Plan your breaks: tiredness creeps up.\n4. Log every job (fare, miles, minutes), so you know what the night was really worth.\n\nSave this post and send it to a driver mate.",
   ["Useful post"], size=76)
uk(12, "Longest pickup you'd&nbsp;accept?", "Longest pickup you'd accept?",
   "Reply in miles. There's no wrong answer.", "ville-zones", "Reply in the comments",
   "What's the longest pickup you'd accept?\n\nReply in miles in the comments. Then tell us: does it change at night or when it rains?",
   ["Easy question"], size=86)
uk(13, "One screenshot. £/mile, £/hr and a&nbsp;verdict.", "One screenshot. £/mile, £/hr and a verdict.",
   "Ride Radar counts the pickup, then checks the offer against your own minimum.", "pluie", "7-day free trial",
   "An offer comes in. You take a screenshot.\n\nRide Radar gives you the £/mile and £/hr, pickup included, and a clear verdict against your own minimums. It also shows planes landing near you, the zones that pay, and your history with every ride scored.\n\niPhone · 7-day free trial · link in bio",
   ["Real features only"], size=76)

# ---------------- Gloova Facebook lundi (à valider) ----------------
add('fb-gloova-20261207', 'fb-gloova-1207', 'gloova',
    {"layout": "liste", "fond": "creme", "numeros": True, "title": "Avant les fêtes : 3&nbsp;messages à&nbsp;envoyer.",
     "items": [["Tes derniers créneaux avant Noël", "Envoie-le tôt : on réserve pour le réveillon maintenant."],
               ["Tes dates de fermeture", "Un message et une story : personne n'est surprise."],
               ["Ta date de reprise", "Tes habituées réservent janvier en premier."]],
     "cta": "Enregistre ce post", "size": 86, "top": 520},
    brand_id='gloova', channel='facebook', scheduled_at='2026-12-07T19:30', format='image',
    title="Facebook : avant les fêtes, 3 messages à envoyer",
    caption="Avant les fêtes, 3 messages à envoyer à tes clientes.\n\n1. Tes derniers créneaux avant Noël : celles qui veulent être prêtes pour le réveillon réservent maintenant.\n2. Tes dates de fermeture, en message et en story.\n3. Ta date de reprise, pour que tes habituées réservent janvier en premier.\n\nTu les envoies plutôt par SMS, WhatsApp ou Instagram ?\n\ngloova.fr",
    checks=["Écrit pour Facebook", "Utile pour une pro (pas sur l'app)", "Tutoiement", "gloova.fr à la fin", "Rien d'inventé"])

if __name__ == '__main__':
    os.makedirs(os.path.join(ICI), exist_ok=True)
    for p in P:
        json.dump(p['spec'], open(os.path.join(ICI, p['img'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(P, open(os.path.join(ICI, 'semaine.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(P), 'posts')
