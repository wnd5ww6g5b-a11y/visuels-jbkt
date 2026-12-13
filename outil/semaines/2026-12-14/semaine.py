#!/usr/bin/env python3
"""Semaine du 14 au 20 décembre 2026 : posts JBKT, Radar VTC, Ride Radar (+ 1 Facebook Gloova à valider, lundi).
python3 outil/semaines/2026-12-14/semaine.py   -> écrit les JSON de rendu et semaine.json
Gloova : semaine déjà remplie (rangées de la grille 16, 18 et 20/12 à valider, stories) ; seul le Facebook du lundi 14 était vide.
"""
import json, os

ICI = os.path.dirname(os.path.abspath(__file__))
IND_FR = "Radar VTC est une app indépendante, sans lien avec les plateformes citées."
IND_UK = "Ride Radar is an independent app, not affiliated with any of the platforms mentioned."
H_RADAR = ["#ChauffeurVTC", "#VTC", "#VTCFrance", "#ChauffeurIndependant"]
H_UK = ["#PHVDriver", "#PrivateHireDriver", "#RideshareUK", "#UberDriverUK", "#BoltDriver", "#DriverTips"]
APP_FR = "https://apps.apple.com/fr/app/id6829886766"
U = "banque/photos-unsplash/"
IA = "banque/photos-ia/"

P = []


def add(doc_id, img, script, spec, **doc):
    P.append({'id': doc_id, 'img': img, 'script': script, 'spec': spec, 'doc': doc})


# ---------------- JBKT Instagram 09:00 (vouvoiement, 5 utiles + 2 démos) ----------------
add('eng-jbkt-20261214-post', 'ig-jbkt-1214', 'photo',
    {"brand": "jbkt", "photo": U + "carnet-cafe.jpg", "ton": "clair",
     "title": "Les congés de l'équipe, vous&nbsp;les&nbsp;notez&nbsp;où&nbsp;?", "subtitle": "A : un carnet ou un tableau au mur · B : un fichier partagé.",
     "cta": "Répondez A ou B", "ia": False, "size": 76},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-14T09:00', format='Ce ou ça', visual={'bg': 'clair'},
    title="Les congés de l'équipe, vous les notez où ?",
    caption="Les congés de fin d'année arrivent. Chez vous, ils sont notés où ?\n\nA : sur un carnet ou un tableau au mur\nB : dans un fichier partagé (Excel, Google Sheets…)\n\nRépondez A ou B en commentaire. Et si c'est « un peu des deux », dites-le aussi : c'est souvent le cas.",
    hashtags=["#PME", "#Organisation", "#Entrepreneur", "#GrandEst"],
    checks=["DA 23/11", "Vraie photo Unsplash libre de droits", "Question facile (70/30)"])

add('eng-jbkt-20261215-post', 'ig-jbkt-1215', 'mockup',
    {"brand": "jbkt", "fond": "clair", "title": "Où en est la commande&nbsp;? Sans&nbsp;descendre à&nbsp;l'atelier.",
     "subtitle": "Exemple d'outil : chaque poste saisit sur tablette, le bureau voit l'avancement.",
     "cta": "Démo gratuite de 30 min", "mention": "Démo · données fictives", "size": 66,
     "devices": [{"type": "laptop", "src": "banque/jbkt/outils-metier/outils-metier-production-2-ordinateur.jpg", "x": 36, "y": 610, "w": 840, "rot": 0, "z": 1},
                 {"type": "tablet", "src": "banque/jbkt/outils-metier/outils-metier-production-1-tablette.jpg", "x": 600, "y": 830, "w": 450, "rot": 0, "z": 2}]},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-15T09:00', format='Mockup', visual={'bg': 'clair'},
    title="Où en est la commande ? Sans descendre à l'atelier.",
    caption="« Elle en est où, cette commande ? » D'habitude, la réponse demande un aller-retour à l'atelier.\n\nCe qu'on peut construire : chaque poste note sur une tablette ce qui est lancé, terminé ou bloqué. Au bureau, vous voyez l'avancement de chaque commande, sans ressaisie.\n\nDémo réalisée avec des données fictives (marque inventée).\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.",
    hashtags=["#SuiviDeProduction", "#Industrie", "#Atelier", "#PME", "#GrandEst"],
    checks=["Démo · données fictives", "Jamais de prix", "Mot-clé DEMO"], demo='outils-metier-production')

add('eng-jbkt-20261216-post', 'ig-jbkt-1216', 'photo',
    {"brand": "jbkt", "photo": IA + "bureau.jpg", "ton": "clair",
     "title": "Avant d'envoyer un fichier Excel : 4&nbsp;vérifications.", "subtitle": "En-têtes figés, onglets inutiles retirés, date dans le nom, PDF si besoin.",
     "cta": "Enregistrez ce post", "ia": True, "size": 72},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-16T09:00', format='Astuce', visual={'bg': 'clair'},
    title="Avant d'envoyer un fichier Excel : 4 vérifications.",
    caption="Avant d'envoyer un fichier Excel à un client ou à l'équipe, 4 vérifications :\n\n1. Figez la ligne d'en-tête (Affichage > Figer les volets) : on garde les titres en faisant défiler.\n2. Supprimez ou masquez les onglets de brouillon.\n3. Mettez la date dans le nom du fichier (ex. 2026-12-16), pour savoir quelle version est la bonne.\n4. Si le fichier ne doit pas être modifié, envoyez-le en PDF.\n\nEnregistrez ce post et envoyez-le à la personne qui gère vos fichiers.\n\nImage générée par IA.",
    hashtags=["#Excel", "#AstuceExcel", "#PME", "#Organisation"],
    checks=["DA 23/11", "Image générée par IA", "Utile (70/30)", "Astuce Excel (demande de Karim)"])

add('eng-jbkt-20261217-post', 'ig-jbkt-1217', 'photo',
    {"brand": "jbkt", "photo": U + "outils-table.jpg", "ton": "clair",
     "title": "En 2027, quelle tâche aimeriez-vous ne&nbsp;plus&nbsp;faire&nbsp;?", "subtitle": "Une seule. Dites-la en un mot ou une phrase.",
     "cta": "Répondez en commentaire", "ia": False, "size": 74},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-17T09:00', format='Question ouverte', visual={'bg': 'clair'},
    title="En 2027, quelle tâche aimeriez-vous ne plus faire ?",
    caption="Une seule tâche que vous aimeriez ne plus faire en 2027. Laquelle ?\n\nRecopier un bon, relancer un devis, refaire le planning, chercher un fichier… Dites-la en commentaire, en un mot ou une phrase.\n\nOn lira toutes les réponses.",
    hashtags=["#PME", "#Artisan", "#Entrepreneur", "#GrandEst"],
    checks=["DA 23/11", "Vraie photo Unsplash libre de droits", "Question facile"])

add('eng-jbkt-20261218-post', 'ig-jbkt-1218', 'mockup',
    {"brand": "jbkt", "fond": "sombre", "title": "Les réservations arrivent, même service&nbsp;fermé.",
     "subtitle": "Exemple d'outil : réservation sur téléphone, tableau des tables sur tablette.",
     "cta": "Démo gratuite de 30 min", "mention": "Démo · données fictives", "size": 68,
     "devices": [{"type": "tablet", "src": "banque/jbkt/apps/apps-restaurant-4-tablette.jpg", "x": 40, "y": 640, "w": 780, "rot": 0, "z": 1},
                 {"type": "phone", "src": "banque/jbkt/apps/apps-restaurant-1-telephone.jpg", "x": 750, "y": 600, "w": 290, "rot": 0, "z": 2}]},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-18T09:00', format='Mockup', visual={'bg': 'nuit'},
    title="Les réservations arrivent, même service fermé.",
    caption="Le téléphone sonne en plein service, et la réservation est notée sur un coin de papier.\n\nCe qu'on peut construire pour un restaurant : vos clients réservent depuis leur téléphone, à toute heure, et la salle voit les tables du soir sur une tablette.\n\nDémo réalisée avec des données fictives (restaurant inventé).\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.",
    hashtags=["#Restaurant", "#Restaurateur", "#Reservation", "#PME"],
    checks=["Démo · données fictives", "Jamais de prix", "Mot-clé DEMO"], demo='apps-restaurant')

add('eng-jbkt-20261219-post', 'ig-jbkt-1219', 'photo',
    {"brand": "jbkt", "photo": U + "bureau-cuir-sombre.jpg", "ton": "sombre",
     "title": "Votre fichier clients : 4&nbsp;règles pour un tableau&nbsp;propre.", "subtitle": "Une ligne par client, une info par colonne, un seul format de date, pas de cellules fusionnées.",
     "cta": "Enregistrez ce post", "ia": False, "size": 70},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-19T09:00', format='Astuce', visual={'bg': 'nuit'},
    title="Votre fichier clients : 4 règles pour un tableau propre.",
    caption="Un fichier clients dans Excel ou Google Sheets ? 4 règles pour qu'il reste utilisable :\n\n1. Une ligne par client, jamais deux.\n2. Une seule info par colonne (le nom d'un côté, le téléphone de l'autre).\n3. Les dates toutes au même format (16/12/2026).\n4. Pas de cellules fusionnées : elles bloquent les tris et les filtres.\n\nEnregistrez ce post pour votre prochain nettoyage de fichier.\nDémo gratuite de 30 minutes : lien en bio.",
    hashtags=["#Excel", "#GoogleSheets", "#PME", "#Commerce"],
    checks=["DA 23/11", "Vraie photo Unsplash libre de droits", "Utile (70/30)", "Astuce Excel / Google"])

add('eng-jbkt-20261220-post', 'ig-jbkt-1220', 'photo',
    {"brand": "jbkt", "photo": IA + "atelier.jpg", "ton": "clair",
     "title": "Fin d'année : 3&nbsp;questions à poser à votre&nbsp;équipe.", "subtitle": "Ce qui prend trop de temps, l'erreur qui revient, ce qui est encore sur papier.",
     "cta": "Enregistrez ce post", "ia": True, "size": 74},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-20T09:00', format='Astuce', visual={'bg': 'clair'},
    title="Fin d'année : 3 questions à poser à votre équipe.",
    caption="Avant de fermer l'année, 3 questions à poser à votre équipe (10 minutes suffisent) :\n\n1. Quelle tâche nous a pris le plus de temps cette année ?\n2. Quelle erreur est revenue plusieurs fois ?\n3. Qu'est-ce qu'on fait encore sur papier ou en double ?\n\nLes réponses donnent souvent la première chose à simplifier en janvier.\nEnregistrez ce post pour votre dernière réunion de l'année.\n\nImage générée par IA.",
    hashtags=["#PME", "#Management", "#Organisation", "#GrandEst"],
    checks=["DA 23/11", "Image générée par IA", "Utile (70/30)"])

# ---------------- JBKT Facebook ----------------
add('fb-jbkt-20261214', 'fb-jbkt-1214', 'photo',
    {"brand": "jbkt", "photo": IA + "boulangerie.jpg", "ton": "clair",
     "title": "Relancer un devis : 3&nbsp;étapes, sans&nbsp;insister.", "subtitle": "Un appel à 3 jours, un e-mail court à 7 jours, une dernière relance à 15 jours.",
     "cta": "À garder", "ia": True, "size": 76},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-14T12:30', format='image',
    title="Facebook : relancer un devis en 3 étapes",
    caption="Un devis envoyé, puis plus de nouvelles. Que faire sans avoir l'air d'insister ?\n\nUne méthode simple en 3 étapes :\n1. À 3 jours : un appel rapide. « Vous avez bien reçu le devis ? Vous avez des questions ? »\n2. À 7 jours : un e-mail court, avec le devis en pièce jointe et une date de démarrage possible.\n3. À 15 jours : une dernière relance. « Je garde le créneau jusqu'à vendredi, ensuite je le libère. »\n\nLe plus important : noter chaque date de relance quelque part, pour ne rien oublier.\n\nEt vous, vous relancez au bout de combien de jours ?\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Conseil à garder", "Image générée par IA", "Jamais de prix"])

add('fb-jbkt-20261216', 'fb-jbkt-1216', 'photo',
    {"brand": "jbkt", "photo": U + "outils-mur-sombre.jpg", "ton": "sombre",
     "title": "Vos rendez-vous clients, vous les notez&nbsp;où&nbsp;?", "subtitle": "A : agenda papier · B : téléphone · C : Excel · D : un logiciel.",
     "cta": "Répondez en commentaire", "ia": False, "size": 74},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-16T12:30', format='image',
    title="Facebook : vos rendez-vous clients (A, B, C, D)",
    caption="Question rapide pour les artisans, commerçants et patrons de PME : vos rendez-vous clients, vous les notez où ?\n\nA : dans un agenda papier\nB : dans le calendrier du téléphone\nC : dans un fichier Excel\nD : dans un logiciel\n\nRépondez juste A, B, C ou D en commentaire. Et si toute l'équipe ne note pas au même endroit, dites-le aussi.",
    checks=["Écrit pour Facebook", "Question facile", "Vraie photo Unsplash libre de droits"])

add('fb-jbkt-20261218', 'fb-jbkt-1218', 'photo',
    {"brand": "jbkt", "photo": U + "entrepot.jpg", "ton": "clair",
     "title": "Un logiciel fait pour votre métier, pas&nbsp;l'inverse.", "subtitle": "Exemple d'outil que nous construisons : vos étapes, vos documents, vos mots.",
     "cta": "Démo gratuite de 30 min", "ia": False, "size": 74},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-18T19:30', format='image',
    link='https://www.jbktsolutionsdigitales.fr/logiciel-metier-sur-mesure',
    title="Facebook : logiciel métier sur mesure (lien du site)",
    caption="Beaucoup d'entreprises adaptent leur façon de travailler au logiciel qu'elles ont acheté. On peut faire l'inverse.\n\nUn logiciel métier sur mesure reprend vos étapes, vos documents et vos mots : bons, commandes, suivi, planning. Rien de plus que ce dont vous avez besoin.\n\nOn commence toujours par une démo gratuite de 30 minutes et une visite. Nos tarifs sont sur devis, après cette première visite.\n\nTout est expliqué ici :\nhttps://www.jbktsolutionsdigitales.fr/logiciel-metier-sur-mesure",
    checks=["Écrit pour Facebook", "Lien du site en entier", "Vraie photo Unsplash libre de droits", "Jamais de prix"])

# ---------------- Radar VTC Instagram 18:00 (tutoiement) ----------------
add('eng-radar-20261214-post', 'ig-radar-1214', 'photo',
    {"brand": "radar", "photo": IA + "autoroute.jpg", "ton": "sombre",
     "title": "31,20 € et 6&nbsp;km d'approche. Tu&nbsp;la&nbsp;prends&nbsp;?", "subtitle": "Exemple : 24 km et 26 minutes de course, plus 6 km et 11 minutes d'approche.",
     "cta": "Réponds OUI ou NON", "ia": True, "size": 78},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-14T18:00', format='Tu la prends ?', visual={'bg': 'encre'},
    offre={"prix": "31,20 €", "km": "24 km", "min": "26 min", "approche": "6 km · 11 min"},
    title="31,20 € et 6 km d'approche. Tu la prends ?",
    caption="31,20 € pour une belle course, mais 6 km d'approche. Tu la prends ?\n\nOffre d'exemple : 24 km et 26 minutes de course, plus 6 km et 11 minutes d'approche.\nApproche comprise :\n→ 31,20 ÷ (24 + 6 km) = 1,04 €/km\n→ 31,20 ÷ (26 + 11 min) × 60 = 50,59 €/h\n\nAvec ton seuil à toi, c'est OUI ou NON ? Réponds en commentaire. Le verdict demain.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Offre d'exemple", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261215-post', 'ig-radar-1215', 'photo',
    {"brand": "radar", "photo": IA + "support.jpg", "ton": "sombre",
     "title": "1,04 €/km mais 50,59&nbsp;€/h. Alors, oui ou&nbsp;non&nbsp;?", "subtitle": "L'offre d'hier : tout dépend de ce que tu regardes en premier.",
     "cta": "Essai gratuit 7 jours", "ia": True, "size": 74},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-15T18:00', format='Le verdict', visual={'bg': 'encre'},
    title="1,04 €/km mais 50,59 €/h. Alors, oui ou non ?",
    caption="Le verdict de l'offre d'hier : 31,20 € pour 24 km de course, plus 6 km et 11 minutes d'approche.\n\nSans l'approche, on se dit :\n→ 31,20 ÷ 24 km = 1,30 €/km\n→ 31,20 ÷ 26 min × 60 = 72,00 €/h\nAvec l'approche, la vraie valeur :\n→ 31,20 ÷ (24 + 6 km) = 1,04 €/km\n→ 31,20 ÷ (26 + 11 min) × 60 = 50,59 €/h\n\nUne course rapide (beaucoup d'autoroute) : le €/km est bas, le €/h reste correct. Si ton seuil est en €/km, c'est souvent non ; s'il est en €/h, ça peut être oui. Dans Radar VTC, tu règles tes seuils et le verdict suit.\n\nEt toi, tu l'avais prise ?\nEssai gratuit 7 jours sur l'App Store.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Suite du post de lundi", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261216-post', 'ig-radar-1216', 'photo',
    {"brand": "radar", "photo": IA + "telephone-nuit.jpg", "ton": "sombre",
     "title": "Ton seuil, tu le regardes en €/km ou&nbsp;en&nbsp;€/h&nbsp;?", "subtitle": "A : en €/km · B : en €/h.",
     "cta": "Réponds A ou B", "ia": True, "size": 78},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-16T18:00', format='A ou B', visual={'bg': 'encre'},
    title="Ton seuil, tu le regardes en €/km ou en €/h ?",
    caption="Une offre arrive. Pour décider, tu regardes surtout quoi ?\n\nA : le €/km\nB : le €/h\n\nRéponds A ou B en commentaire, et dis pourquoi.\nCommente RADAR et je t'envoie le lien de l'essai gratuit en privé.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question facile", "Mot-clé RADAR", "Image générée par IA"])

add('eng-radar-20261217-post', 'ig-radar-1217', 'mockup',
    {"brand": "radar", "fond": "clair", "title": "Chaque course notée. Ta&nbsp;journée en&nbsp;clair.",
     "subtitle": "Capture réelle de l'app : l'historique, avec le €/km et une note pour chaque course.",
     "cta": "Essai gratuit 7 jours", "mention": "Capture réelle", "mention_pos": "haut", "size": 70,
     "devices": [{"type": "phone", "src": "banque/radar/radar-historique.jpg", "x": 500, "y": 450, "w": 500, "rot": 4, "z": 2}]},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-17T18:00', format='Mockup (vraie capture)', visual={'bg': 'gris'},
    title="Chaque course notée. Ta journée en clair.",
    caption="À la fin de la journée, tu sais vraiment ce que chaque course a donné ?\n\nDans Radar VTC, l'historique garde chaque course prise : le prix, les km, le €/km, la durée et une note sur 100. Une offre analysée reste « en attente » jusqu'à ce que tu dises si tu l'as prise ou pas. L'image est une vraie capture de l'app.\n\nCommente RADAR et je t'envoie le lien de l'essai gratuit en privé. 7 jours, sans engagement, sur iPhone.\n\n" + IND_FR,
    hashtags=H_RADAR, checks=["Vraie capture", "Mention d'indépendance", "Aucune promesse", "Mot-clé RADAR"])

add('eng-radar-20261218-post', 'ig-radar-1218', 'photo',
    {"brand": "radar", "photo": IA + "cafe.jpg", "ton": "sombre",
     "title": "Ton année : 4&nbsp;chiffres à&nbsp;connaître.", "subtitle": "Tes km, tes courses, tes frais, tes heures connecté.",
     "cta": "Enregistre ce post", "ia": True, "size": 84},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-18T18:00', format='Astuce', visual={'bg': 'encre'},
    title="Ton année : 4 chiffres à connaître.",
    caption="Avant la fin de l'année, 4 chiffres à sortir :\n\n1. Tes km de l'année (au compteur).\n2. Ton nombre de courses.\n3. Tes frais totaux : carburant ou recharge, entretien, assurance, lavages.\n4. Tes heures connecté.\n\nTes frais divisés par tes km, c'est ton coût par km. C'est la base pour régler ton seuil l'an prochain.\n\nEnregistre ce post et envoie-le à un collègue chauffeur.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Utile (70/30)", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261219-post', 'ig-radar-1219', 'photo',
    {"brand": "radar", "photo": U + "vitre-pluie.jpg", "ton": "sombre",
     "title": "Le 24 au soir, tu&nbsp;roules&nbsp;?", "subtitle": "A : oui, toute la soirée · B : non, en famille · C : juste en fin de soirée.",
     "cta": "Réponds A, B ou C", "ia": False, "size": 86},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-19T18:00', format='A ou B', visual={'bg': 'encre'},
    title="Le 24 au soir, tu roules ?",
    caption="Réveillon de Noël : tu fais quoi le 24 au soir ?\n\nA : je roule toute la soirée\nB : je ne roule pas, soirée en famille\nC : je sors juste en fin de soirée\n\nRéponds A, B ou C en commentaire. Tague un collègue chauffeur qui roule ce soir-là.",
    hashtags=H_RADAR, checks=["Question facile", "Vraie photo Unsplash libre de droits"])

add('eng-radar-20261220-post', 'ig-radar-1220', 'photo',
    {"brand": "radar", "photo": IA + "pluie.jpg", "ton": "sombre",
     "title": "Ta meilleure astuce pour rouler l'hiver&nbsp;?", "subtitle": "Une phrase. Elle servira à d'autres chauffeurs.",
     "cta": "Réponds en commentaire", "ia": True, "size": 82},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-20T18:00', format='Question ouverte', visual={'bg': 'encre'},
    title="Ta meilleure astuce pour rouler l'hiver ?",
    caption="Pluie, froid, nuits longues : quelle est ta meilleure astuce pour rouler l'hiver ?\n\nÉquipement, horaires, pauses, voiture… Une phrase en commentaire suffit. On garde les meilleures pour un post de conseils.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question ouverte", "Image générée par IA"])

# ---------------- Radar VTC Facebook ----------------
add('fb-radar-20261214', 'fb-radar-1214', 'photo',
    {"brand": "radar", "photo": IA + "volant.jpg", "ton": "sombre",
     "title": "Ton coût par km, en 3&nbsp;étapes.", "subtitle": "Tes frais du mois, tes km du mois, une division.",
     "cta": "À garder", "ia": True, "size": 84},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-14T12:30', format='image',
    title="Facebook : ton coût par km en 3 étapes",
    caption="Tu connais ton coût par km ? C'est le chiffre qui dit à partir de quand une course vaut le coup pour toi.\n\nEn 3 étapes :\n1. Additionne tes frais du mois : carburant ou recharge, entretien, assurance, location ou crédit de la voiture, lavages.\n2. Note les km du mois au compteur (courses et approches comprises).\n3. Divise les frais par les km.\n\nExemple (chiffres d'exemple) : 1 450 € de frais ÷ 5 800 km = 0,25 € par km.\n\nCompare ce chiffre au €/km de tes offres, approche comprise : c'est la base pour régler ton seuil.\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Conseil à garder", "Calculs vérifiés", "Aucune promesse", "Image générée par IA"])

add('fb-radar-20261216', 'fb-radar-1216', 'photo',
    {"brand": "radar", "photo": IA + "route.jpg", "ton": "sombre",
     "title": "Tes courses, tu&nbsp;les&nbsp;notes&nbsp;?", "subtitle": "A : dans une appli · B : sur un carnet · C : pas du tout.",
     "cta": "Réponds en commentaire", "ia": True, "size": 86},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-16T12:30', format='image',
    title="Facebook : tes courses, tu les notes ? (A, B, C)",
    caption="Question du jour pour les chauffeurs : tes courses, tu les notes quelque part ?\n\nA : oui, dans une appli\nB : oui, sur un carnet\nC : non, pas du tout\n\nRéponds juste A, B ou C en commentaire. Et si tu as une méthode simple, partage-la : elle servira à d'autres.\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Question facile", "Image générée par IA"])

add('fb-radar-20261218', 'fb-radar-1218', 'mockup',
    {"brand": "radar", "fond": "sombre", "title": "Une capture, un&nbsp;verdict.",
     "subtitle": "Capture réelle de l'app : 1,55 €/km et 44,16 €/h, approche comprise.",
     "cta": "Essai gratuit 7 jours", "mention": "Capture réelle", "mention_pos": "haut", "size": 80,
     "devices": [{"type": "phone", "src": "banque/radar/radar-offre.jpg", "x": 500, "y": 450, "w": 500, "rot": -4, "z": 2}]},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-18T19:30', format='image', link=APP_FR,
    title="Facebook : une capture, un verdict (App Store)",
    caption="Une offre arrive : tu as quelques secondes pour décider.\n\nAvec Radar VTC, tu fais une capture d'écran de l'offre. L'app calcule le €/km et le €/h, approche comprise, et te dit si c'est rentable par rapport à ton seuil.\n\nSur cette vraie capture : 18,40 € pour 9,8 km de course, plus 2,1 km et 6 minutes d'approche, 25 minutes en tout (course et approche).\n→ 18,40 ÷ (9,8 + 2,1 km) = 1,55 €/km\n→ 18,40 ÷ 25 min (course et approche) × 60 = 44,16 €/h\n\nEssai gratuit 7 jours, sans engagement, sur iPhone :\nhttps://apps.apple.com/fr/app/id6829886766\n\n" + IND_FR,
    checks=["Écrit pour Facebook", "Lien App Store en entier", "Vraie capture", "Calculs vérifiés", "Mention d'indépendance"])

# ---------------- Ride Radar Instagram + Facebook 19:00 ----------------
def uk(day, title_html, title, subtitle, photo, cta, caption, checks, size=80, ia=True, ton="sombre", **extra):
    src = photo if '/' in photo else f"banque/photos-ia/{photo}.jpg"
    tail = f"\n\n{IND_UK}" + ("\nAI-generated image." if ia else "")
    add(f'uk-202612{day:02d}', f'ig-rideradar-12{day:02d}', 'photo',
        {"brand": "rideradar", "photo": src, "ton": ton, "title": title_html,
         "subtitle": subtitle, "cta": cta, "ia": ia, "size": size},
        brand_id='rideradar', channel='instagram', scheduled_at=f'2026-12-{day:02d}T19:00', format='Photo', visual={'bg': 'encre'},
        title=title, caption=caption + tail, hashtags=H_UK,
        checks=["No people, no app screen", "No earnings promise", "Independence line"] + (["AI-generated image"] if ia else ["Real Unsplash photo"]) + checks,
        facebook_page="Rideradar (1410746815462808)", **extra)


uk(14, "£24.80 with a 4.5-mile pickup. Would&nbsp;you&nbsp;take&nbsp;it?", "£24.80 with a 4.5-mile pickup. Would you take it?",
   "Example only: an 11.6-mile trip (28 min), plus a 4.5-mile pickup (12 min).", U + "vitre-pluie.jpg", "Reply YES or NO",
   "£24.80 for a good trip, but a 4.5-mile pickup. Would you take it?\n\nExample only: an 11.6-mile trip (28 min), with a 4.5-mile pickup (12 min).\nPickup included:\n→ £24.80 ÷ (11.6 + 4.5 mi) = £1.54/mile\n→ £24.80 ÷ (28 + 12 min) × 60 = £37.20/hr\n\nYES or NO? Tell us in the comments. The verdict tomorrow.",
   ["Maths checked"], size=72, ia=False)
uk(15, "£2.14/mile? No: £1.54 with the&nbsp;pickup.", "£2.14/mile? No: £1.54 with the pickup.",
   "Yesterday's offer: the pickup changes both numbers.", "cafe-uk", "7-day free trial",
   "The verdict on yesterday's offer: £24.80 for an 11.6-mile trip, with a 4.5-mile pickup (12 min).\n\nTrip only, it looks like:\n→ £24.80 ÷ 11.6 mi = £2.14/mile\n→ £24.80 ÷ 28 min × 60 = £53.14/hr\nPickup included, the real numbers:\n→ £24.80 ÷ (11.6 + 4.5 mi) = £1.54/mile\n→ £24.80 ÷ (28 + 12 min) × 60 = £37.20/hr\n\nYes or no depends on your own minimums. Ride Radar checks every offer against them, pickup included.\nDid you take it?\niPhone · 7-day free trial · link in bio",
   ["Maths checked", "Follow-up of Monday"], size=74)
uk(16, "Do you have a minimum £/mile?", "Do you have a minimum £/mile?",
   "A: yes, a fixed one · B: it depends on the time · C: no.", "ville-zones", "Reply A, B or C",
   "Do you have a minimum £/mile before you accept an offer?\n\nA: yes, always the same\nB: it depends on the time of day\nC: no, I decide on the spot\n\nReply A, B or C in the comments. Tag a driver mate.",
   ["Easy question"], size=82)
uk(17, "Winter nights: 4&nbsp;checks before you&nbsp;log&nbsp;on.", "Winter nights: 4 checks before you log on.",
   "Tyres, screenwash, lights, phone mount and charger.", U + "pare-brise-pluie.jpg", "Save this post",
   "Cold, dark and wet: 4 quick checks before a winter shift.\n\n1. Tyres: pressure and tread.\n2. Screenwash topped up.\n3. All lights working, front and back.\n4. Phone mount solid and charger in the car.\n\nSave this post and send it to a driver mate.",
   ["Useful post"], size=76, ia=False, ton="clair")
uk(18, "Planes landing near you, before the&nbsp;rush.", "Planes landing near you, before the rush.",
   "Ride Radar shows the arrivals near you, so you can plan your next move.", "aeroport", "7-day free trial",
   "A plane lands, and a lot of passengers come out at the same time.\n\nRide Radar shows the planes landing near you, with the time. It also analyses every offer (£/mile, £/hr and a verdict, pickup included), shows the zones that pay and keeps your history with every ride scored.\n\niPhone · 7-day free trial · link in bio",
   ["Real features only"], size=76)
uk(19, "Christmas Eve: are you&nbsp;driving?", "Christmas Eve: are you driving?",
   "A: all night · B: no, family time · C: only late.", "rue-uk", "Reply A, B or C",
   "Christmas Eve: what's your plan?\n\nA: I'm driving all night\nB: no driving, family time\nC: only late in the evening\n\nReply A, B or C in the comments. Tag a driver mate who'll be out that night.",
   ["Easy question"], size=84)
uk(20, "Your year: 4&nbsp;numbers worth&nbsp;knowing.", "Your year: 4 numbers worth knowing.",
   "Your miles, your jobs, your costs, your hours logged on.", "support", "Save this post",
   "Before the year ends, 4 numbers worth pulling out:\n\n1. Your miles for the year.\n2. Your number of jobs.\n3. Your total costs: fuel or charging, servicing, insurance, washes.\n4. Your hours logged on.\n\nCosts divided by miles = your cost per mile. That's the base for setting your own minimum next year.\n\nSave this post and send it to a driver mate.",
   ["Useful post"], size=80)

# ---------------- Gloova Facebook lundi 14 (à valider) ----------------
add('fb-gloova-20261214', 'fb-gloova-1214', 'gloova',
    {"layout": "liste", "fond": "rose", "numeros": True, "title": "Janvier est calme&nbsp;? 4&nbsp;idées pour ton&nbsp;agenda.",
     "items": [["Annonce tes dispos de janvier", "Dès maintenant, en message et en story."],
               ["Propose un soin « après les fêtes »", "Simple, avec un nom qui donne envie."],
               ["Relance celles que tu n'as pas vues", "Depuis 2 mois ou plus : un petit message suffit."],
               ["Mets en avant tes matinées", "Les créneaux du matin partent moins vite."]],
     "cta": "Ta réponse en commentaire", "size": 82, "top": 500},
    brand_id='gloova', channel='facebook', scheduled_at='2026-12-14T19:30', format='image',
    title="Facebook : janvier calme ? 4 idées pour ton agenda",
    caption="Janvier, c'est souvent plus calme. 4 idées pour remplir ton agenda dès maintenant :\n\n1. Annonce tes dispos de janvier avant les fêtes, en message et en story.\n2. Propose un soin « après les fêtes », simple, avec un nom qui donne envie.\n3. Relance tes clientes que tu n'as pas vues depuis 2 mois ou plus.\n4. Mets en avant tes créneaux du matin.\n\nEt toi, janvier, c'est calme chez toi ?\n\ngloova.fr",
    checks=["Écrit pour Facebook", "Utile pour une pro (pas sur l'app)", "Tutoiement", "1 seul appel (la question)", "gloova.fr à la fin", "Rien d'inventé"])

if __name__ == '__main__':
    for p in P:
        json.dump(p['spec'], open(os.path.join(ICI, p['img'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(P, open(os.path.join(ICI, 'semaine.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(P), 'posts')
