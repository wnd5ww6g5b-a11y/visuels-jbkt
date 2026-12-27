#!/usr/bin/env python3
"""Semaine du 28 décembre 2026 au 3 janvier 2027 : posts JBKT, Radar VTC, Ride Radar.
python3 outil/semaines/2026-12-28/semaine.py   -> écrit les JSON de rendu et semaine.json
Gloova : fil Instagram et Facebook déjà rempli toute la semaine (p5, q-, fs-, fb-) : rien d'ajouté au fil, 6 stories à valider (gloova_stories_2812.py).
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


def d(day):  # 28..31 -> décembre 2026, 1..3 -> janvier 2027
    return f"2026-12-{day:02d}" if day >= 28 else f"2027-01-{day:02d}"


def tag(day):
    return f"12{day:02d}" if day >= 28 else f"01{day:02d}"


# ---------------- JBKT Instagram 09:00 (vouvoiement, 5 utiles/questions + 2 démos) ----------------
add('eng-jbkt-20261228-post', 'ig-jbkt-1228', 'photo',
    {"brand": "jbkt", "photo": IA + "agenda-2027.jpg", "ton": "clair",
     "title": "Vos objectifs 2027, vous&nbsp;les&nbsp;écrivez&nbsp;où&nbsp;?", "subtitle": "A : dans un carnet · B : dans un fichier · C : dans&nbsp;ma&nbsp;tête.",
     "cta": "Répondez A, B ou C", "ia": True, "size": 74},
    brand_id='jbkt', channel='instagram', scheduled_at=d(28) + 'T09:00', format='Ce ou ça', visual={'bg': 'clair'},
    title="Vos objectifs 2027, vous les écrivez où ?",
    caption="Dernière semaine de l'année : vos objectifs pour 2027, vous les écrivez où ?\n\nA : dans un carnet\nB : dans un fichier (Excel, Google Sheets, Notes…)\nC : nulle part, je les ai en tête\n\nRépondez A, B ou C en commentaire. Et si vous avez un seul objectif pour janvier, dites-le nous.\n\nImage générée par IA.",
    hashtags=["#PME", "#Entrepreneur", "#Organisation", "#GrandEst"],
    checks=["DA 23/11", "Image générée par IA", "Question facile (70/30)"])

add('eng-jbkt-20261229-post', 'ig-jbkt-1229', 'mockup',
    {"brand": "jbkt", "fond": "clair", "title": "Le chiffre du mois, sans ouvrir 4&nbsp;fichiers.",
     "subtitle": "Exemple d'outil : chiffre, devis en cours, interventions et chantiers en retard sur un seul écran.",
     "cta": "Démo gratuite de 30 min", "mention": "Démo · données fictives", "size": 66,
     "devices": [{"type": "laptop", "src": "banque/jbkt/tableaux-de-bord/tableaux-de-bord-dirigeant-1-ordinateur.jpg", "x": 36, "y": 600, "w": 860, "rot": 0, "z": 1},
                 {"type": "phone", "src": "banque/jbkt/tableaux-de-bord/tableaux-de-bord-dirigeant-2-telephone.jpg", "x": 760, "y": 640, "w": 290, "rot": 0, "z": 2}]},
    brand_id='jbkt', channel='instagram', scheduled_at=d(29) + 'T09:00', format='Mockup', visual={'bg': 'clair'},
    title="Le chiffre du mois, sans ouvrir 4 fichiers.",
    caption="Fin d'année : pour savoir où en est l'entreprise, combien de fichiers faut-il ouvrir chez vous ?\n\nExemple de tableau de bord que nous pouvons construire pour une dirigeante :\n· le chiffre du mois, d'un coup d'œil\n· les devis en cours\n· les interventions de la semaine\n· les chantiers en retard\n· les mêmes chiffres sur le téléphone, depuis n'importe où\n\nDémo réalisée avec des données fictives (entreprise inventée).\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.",
    hashtags=["#TableauDeBord", "#PME", "#BTP", "#GrandEst"],
    checks=["Démo · données fictives", "Jamais de prix", "Mot-clé DEMO"], demo='tableaux-de-bord-dirigeant')

add('eng-jbkt-20261230-post', 'ig-jbkt-1230', 'photo',
    {"brand": "jbkt", "photo": IA + "etabli-dossiers.jpg", "ton": "clair",
     "title": "Excel : 4&nbsp;réglages qui changent tout.", "subtitle": "Figer la 1re ligne, filtrer, mettre sous forme de tableau, des listes déroulantes.",
     "cta": "Enregistrez ce post", "ia": True, "size": 78},
    brand_id='jbkt', channel='instagram', scheduled_at=d(30) + 'T09:00', format='Astuce', visual={'bg': 'clair'},
    title="Excel : 4 réglages qui changent tout.",
    caption="Votre tableau de suivi repart à zéro en janvier ? 4 réglages Excel à faire dès le départ :\n\n1. Figer la première ligne : Affichage > Figer les volets. Les titres restent visibles quand vous descendez.\n2. Filtrer : Données > Filtrer. Une flèche sur chaque colonne pour trier ou n'afficher qu'un client.\n3. Mettre sous forme de tableau (Ctrl + L) : les nouvelles lignes prennent toutes seules le format et les formules.\n4. Des listes déroulantes : Données > Validation des données > Liste. Tout le monde écrit « En cours » de la même façon.\n\nEnregistrez ce post et envoyez-le à la personne qui tient vos tableaux.\n\nImage générée par IA.",
    hashtags=["#Excel", "#AstuceExcel", "#PME", "#Organisation"],
    checks=["DA 23/11", "Image générée par IA", "Utile (70/30)", "Astuce Excel (demande de Karim)"])

add('eng-jbkt-20261231-post', 'ig-jbkt-1231', 'photo',
    {"brand": "jbkt", "photo": IA + "comptoir-fermeture.jpg", "ton": "clair",
     "title": "En 2026, qu'est-ce qui vous a fait gagner du&nbsp;temps&nbsp;?", "subtitle": "Un outil, une habitude, une personne : dites-le en commentaire.",
     "cta": "Répondez en commentaire", "ia": True, "size": 68},
    brand_id='jbkt', channel='instagram', scheduled_at=d(31) + 'T09:00', format='Question ouverte', visual={'bg': 'clair'},
    title="En 2026, qu'est-ce qui vous a fait gagner du temps ?",
    caption="Dernier jour de l'année, une question simple : en 2026, qu'est-ce qui vous a vraiment fait gagner du temps ?\n\nUn outil, une nouvelle habitude, une personne qui a rejoint l'équipe, une tâche que vous avez arrêtée…\n\nRépondez en commentaire : vos idées serviront à d'autres patrons. Bonne fin d'année à toutes les équipes.\n\nImage générée par IA.",
    hashtags=["#PME", "#Artisan", "#Commerce", "#Entrepreneur"],
    checks=["DA 23/11", "Image générée par IA", "Question ouverte"])

add('eng-jbkt-20270101-post', 'ig-jbkt-0101', 'photo',
    {"brand": "jbkt", "photo": IA + "bureau.jpg", "ton": "clair",
     "title": "Bonne année 2027 à toutes les&nbsp;équipes.", "subtitle": "Patrons, artisans, commerçants, salariés : belle année à vous.",
     "cta": "Bonne année", "ia": True, "size": 74},
    brand_id='jbkt', channel='instagram', scheduled_at=d(1) + 'T09:00', format='Question ouverte', visual={'bg': 'clair'},
    title="Bonne année 2027 à toutes les équipes.",
    caption="Bonne année 2027 à tous les patrons, artisans, commerçants, et à leurs équipes.\n\nQue cette année vous laisse plus de temps pour votre métier, et moins pour la paperasse.\n\nVous reprenez quand ? Dites-nous la date et votre métier en commentaire.\n\nImage générée par IA.",
    hashtags=["#BonneAnnee", "#PME", "#Artisan", "#Commerce"],
    checks=["DA 23/11", "Image générée par IA", "Question facile", "Rien d'inventé"])

add('eng-jbkt-20270102-post', 'ig-jbkt-0102', 'mockup',
    {"brand": "jbkt", "fond": "sombre", "title": "Les devis de décembre, relancés dès&nbsp;janvier.",
     "subtitle": "Exemple d'outil : les relances du jour, et l'e-mail de relance déjà prêt.",
     "cta": "Démo gratuite de 30 min", "mention": "Démo · données fictives", "size": 66,
     "devices": [{"type": "laptop", "src": "banque/jbkt/crm/crm-commercial-4-ordinateur.jpg", "x": 110, "y": 600, "w": 860, "rot": 0, "z": 1}]},
    brand_id='jbkt', channel='instagram', scheduled_at=d(2) + 'T09:00', format='Mockup', visual={'bg': 'nuit'},
    title="Les devis de décembre, relancés dès janvier.",
    caption="Les devis envoyés juste avant les fêtes, vous savez lesquels relancer à la rentrée ?\n\nExemple de suivi commercial que nous pouvons construire :\n· toutes les affaires classées par étape : à contacter, devis envoyé, négociation, signé\n· la fiche client avec l'historique des échanges et la prochaine action\n· chaque matin, la liste des relances du jour\n· l'e-mail de relance déjà prêt à envoyer\n\nDémo réalisée avec des données fictives (entreprise inventée).\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.",
    hashtags=["#Devis", "#PME", "#Commercial", "#GrandEst"],
    checks=["Démo · données fictives", "Jamais de prix", "Mot-clé DEMO"], demo='crm-commercial')

add('eng-jbkt-20270103-post', 'ig-jbkt-0103', 'photo',
    {"brand": "jbkt", "photo": IA + "poste-accueil.jpg", "ton": "clair",
     "title": "Votre fiche Google pour 2027 : 4&nbsp;choses à&nbsp;revoir.", "subtitle": "Les horaires, les photos, la description, les réponses aux avis.",
     "cta": "Enregistrez ce post", "ia": True, "size": 70},
    brand_id='jbkt', channel='instagram', scheduled_at=d(3) + 'T09:00', format='Astuce', visual={'bg': 'clair'},
    title="Votre fiche Google pour 2027 : 4 choses à revoir.",
    caption="Vos clients vous trouvent souvent sur Google avant de vous appeler. Avant la rentrée, 4 choses à revoir sur votre fiche :\n\n1. Les horaires : remettez les horaires normaux après les fêtes.\n2. Les photos : ajoutez 2 ou 3 photos récentes (vitrine, équipe, travail fini).\n3. La description : ce que vous faites, où, pour qui, en 2 phrases simples.\n4. Les avis : répondez aux derniers, même en une ligne. Merci, ça se voit.\n\nEnregistrez ce post pour votre première semaine de janvier.\nDémo gratuite de 30 minutes : lien en bio.\n\nImage générée par IA.",
    hashtags=["#Google", "#Commerce", "#Artisan", "#PME"],
    checks=["DA 23/11", "Image générée par IA", "Utile (70/30)", "Astuce Google (demande de Karim)"])

# ---------------- JBKT Facebook ----------------
add('fb-jbkt-20261228', 'fb-jbkt-1228', 'photo',
    {"brand": "jbkt", "photo": IA + "bureau-dossiers.jpg", "ton": "clair",
     "title": "La réunion de rentrée en 20&nbsp;minutes : 4&nbsp;questions.", "subtitle": "Ce qui a marché, ce qui a coincé, une chose à changer, qui fait quoi.",
     "cta": "À garder", "ia": True, "size": 70},
    brand_id='jbkt', channel='facebook', scheduled_at=d(28) + 'T12:30', format='image',
    title="Facebook : la réunion de rentrée en 20 minutes",
    caption="Une réunion d'équipe pour démarrer janvier, sans y passer la matinée ? 4 questions suffisent, 5 minutes chacune :\n\n1. Qu'est-ce qui a bien marché en 2026 ?\n2. Qu'est-ce qui a coincé, et revient souvent ?\n3. Quelle est la seule chose qu'on change en janvier ?\n4. Qui s'en occupe, et pour quand ?\n\nOn note les réponses sur une feuille, et on la ressort fin janvier pour voir où on en est.\n\nEt chez vous, la réunion de rentrée, c'est une habitude ?\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Conseil à garder", "Image générée par IA", "Jamais de prix"])

add('fb-jbkt-20261231', 'fb-jbkt-1231', 'photo',
    {"brand": "jbkt", "photo": U + "carnet-cafe.jpg", "ton": "clair",
     "title": "Le 31 décembre, chez vous, ça&nbsp;donne&nbsp;quoi&nbsp;?", "subtitle": "A : on ferme plus tôt · B : journée normale · C : inventaire · D : déjà en congés.",
     "cta": "Répondez en commentaire", "ia": False, "size": 70},
    brand_id='jbkt', channel='facebook', scheduled_at=d(31) + 'T12:30', format='image',
    title="Facebook : le 31 décembre chez vous (A, B, C, D)",
    caption="Question du dernier jour de l'année, pour les patrons et les indépendants : aujourd'hui, chez vous, ça donne quoi ?\n\nA : on ferme plus tôt\nB : journée normale\nC : inventaire ou rangement de fin d'année\nD : déjà en congés\n\nRépondez juste A, B, C ou D en commentaire. Et bonne fin d'année à vous et à vos équipes.",
    checks=["Écrit pour Facebook", "Question facile", "Vraie photo Unsplash libre de droits"])

add('fb-jbkt-20270103', 'fb-jbkt-0103', 'photo',
    {"brand": "jbkt", "photo": IA + "atelier.jpg", "ton": "clair",
     "title": "Des outils pensés pour votre&nbsp;métier.", "subtitle": "Artisans, restaurants, ateliers, commerces : des exemples par métier.",
     "cta": "Démo gratuite de 30 min", "ia": True, "size": 78},
    brand_id='jbkt', channel='facebook', scheduled_at=d(3) + 'T19:30', format='image',
    link="https://www.jbktsolutionsdigitales.fr/metiers",
    title="Facebook : solutions par métier (lien du site)",
    caption="Un artisan du BTP, un restaurant et un centre de tri n'ont pas les mêmes journées. Leurs outils ne devraient pas être les mêmes non plus.\n\nChez JBKT, on construit des sites, des applications et des logiciels sur mesure, à partir de la façon dont vous travaillez déjà : bons d'intervention, réservations, suivi de production, planning. Tout commence par une démo gratuite de 30 minutes.\n\nDes exemples métier par métier :\nhttps://www.jbktsolutionsdigitales.fr/metiers\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Lien du site en entier", "Jamais de prix", "Image générée par IA"])

# ---------------- Radar VTC Instagram 18:00 (tutoiement) ----------------
add('eng-radar-20261228-post', 'ig-radar-1228', 'photo',
    {"brand": "radar", "photo": IA + "autoroute.jpg", "ton": "sombre",
     "title": "22,40 € pour 14,5&nbsp;km. Tu&nbsp;la&nbsp;prends&nbsp;?", "subtitle": "Exemple : 14,5 km et 26 minutes de course, plus 3,5&nbsp;km et 8 minutes d'approche.",
     "cta": "Réponds OUI ou NON", "ia": True, "size": 82},
    brand_id='radar', channel='instagram', scheduled_at=d(28) + 'T18:00', format='Tu la prends ?', visual={'bg': 'encre'},
    offre={"prix": "22,40 €", "km": "14,5 km", "min": "26 min", "approche": "3,5 km · 8 min"},
    title="22,40 € pour 14,5 km. Tu la prends ?",
    caption="Une course vers la périphérie, approche un peu longue. Tu la prends ?\n\nOffre d'exemple : 22,40 €, 14,5 km et 26 minutes de course, plus 3,5 km et 8 minutes d'approche.\nApproche comprise :\n→ 22,40 ÷ (14,5 + 3,5 km) = 1,24 €/km\n→ 22,40 ÷ (26 + 8 min) × 60 = 39,53 €/h\n\nAvec ton seuil à toi, c'est OUI ou NON ? Réponds en commentaire. Le verdict demain.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Offre d'exemple", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261229-post', 'ig-radar-1229', 'photo',
    {"brand": "radar", "photo": IA + "carnet-voiture.jpg", "ton": "sombre",
     "title": "1,54 €/km ? Non : 1,24 avec l'approche.", "subtitle": "L'offre d'hier : l'approche fait baisser le €/km et le&nbsp;€/h.",
     "cta": "Essai gratuit 7 jours", "ia": True, "size": 80},
    brand_id='radar', channel='instagram', scheduled_at=d(29) + 'T18:00', format='Le verdict', visual={'bg': 'encre'},
    offre={"prix": "22,40 €", "km": "14,5 km", "min": "26 min", "approche": "3,5 km · 8 min"},
    title="1,54 €/km ? Non : 1,24 avec l'approche.",
    caption="Le verdict de l'offre d'hier : 22,40 €, 14,5 km et 26 minutes de course, plus 3,5 km et 8 minutes d'approche.\n\nSans l'approche, ça a l'air très bien :\n→ 22,40 ÷ 14,5 km = 1,54 €/km\n→ 22,40 ÷ 26 min × 60 = 51,69 €/h\nAvec l'approche, les vrais chiffres :\n→ 22,40 ÷ (14,5 + 3,5 km) = 1,24 €/km\n→ 22,40 ÷ (26 + 8 min) × 60 = 39,53 €/h\n\nL'approche ne se paie pas, mais elle se roule. Radar VTC fait ce calcul à partir d'une capture de l'offre, et donne un verdict selon tes propres seuils.\n\nEt toi, tu l'avais prise ?\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Suite de lundi", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261230-post', 'ig-radar-1230', 'photo',
    {"brand": "radar", "photo": IA + "station-nuit.jpg", "ton": "sombre",
     "title": "Nuit du 31 : 3&nbsp;règles pour décider&nbsp;vite.", "subtitle": "Ton seuil fixé avant de partir, l'approche toujours comptée, une pause toutes les 2 heures.",
     "cta": "Enregistre ce post", "ia": True, "size": 78},
    brand_id='radar', channel='instagram', scheduled_at=d(30) + 'T18:00', format='Astuce', visual={'bg': 'encre'},
    title="Nuit du 31 : 3 règles pour décider vite.",
    caption="La nuit du 31, les offres s'enchaînent et tu décides en quelques secondes. 3 règles à poser avant de partir :\n\n1. Fixe ton seuil (en €/km et en €/h) avant de te connecter, pas au milieu de la nuit.\n2. Compte toujours l'approche : €/km = prix ÷ (km de course + km d'approche).\n3. Une pause d'au moins 15 minutes toutes les 2 heures, même si ça sonne.\n\nEnregistre ce post et envoie-le à un collègue qui roule le 31.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Utile (70/30)", "Formule juste", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261231-post', 'ig-radar-1231', 'photo',
    {"brand": "radar", "photo": IA + "nuit-31.jpg", "ton": "sombre",
     "title": "Ce soir : les longues ou les courtes&nbsp;?", "subtitle": "A : les longues, moins d'approches · B : les courtes, en ville.",
     "cta": "Réponds A ou B", "ia": True, "size": 82},
    brand_id='radar', channel='instagram', scheduled_at=d(31) + 'T18:00', format='A ou B', visual={'bg': 'encre'},
    title="Ce soir : les longues ou les courtes ?",
    caption="Nuit du Nouvel An : tu préfères quoi ?\n\nA : les longues courses, moins d'approches dans la nuit\nB : les courtes, en ville, l'une après l'autre\n\nRéponds A ou B en commentaire, et dis pourquoi. Bonne route à tous ceux qui roulent ce soir.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question facile", "Image générée par IA"])

add('eng-radar-20270101-post', 'ig-radar-0101', 'photo',
    {"brand": "radar", "photo": IA + "aube-1er-janvier.jpg", "ton": "sombre",
     "title": "Bonne année ! Ta résolution de chauffeur pour&nbsp;2027&nbsp;?", "subtitle": "Plus de pauses ? Un seuil et t'y tenir ? Noter tes frais ?",
     "cta": "Réponds en commentaire", "ia": True, "size": 72},
    brand_id='radar', channel='instagram', scheduled_at=d(1) + 'T18:00', format='Question ouverte', visual={'bg': 'encre'},
    title="Bonne année ! Ta résolution de chauffeur pour 2027 ?",
    caption="Bonne année à tous les chauffeurs, et surtout à ceux qui ont roulé cette nuit.\n\nTa résolution de chauffeur pour 2027 ?\nPlus de pauses, un seuil et t'y tenir, noter tes frais chaque mois, moins d'heures…\n\nDis-la en commentaire. On en reparle dans un mois.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question ouverte", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20270102-post', 'ig-radar-0102', 'mockup',
    {"brand": "radar", "fond": "clair", "title": "Une capture, un verdict.",
     "subtitle": "Capture réelle de l'app : le €/km et le €/h approche comprise, et le verdict selon ton seuil.",
     "cta": "Essai gratuit 7 jours", "mention": "Capture réelle", "mention_pos": "haut", "size": 84,
     "devices": [{"type": "phone", "src": "banque/radar/radar-offre.jpg", "x": 500, "y": 450, "w": 500, "rot": 4, "z": 2}]},
    brand_id='radar', channel='instagram', scheduled_at=d(2) + 'T18:00', format='Mockup (vraie capture)', visual={'bg': 'gris'},
    title="Une capture, un verdict.",
    caption="Une offre arrive : tu as quelques secondes pour décider.\n\nAvec Radar VTC, tu fais une capture d'écran de l'offre. L'app calcule le €/km et le €/h, approche comprise, et te dit si c'est rentable par rapport à ton seuil.\n\nSur cette vraie capture : 18,40 € pour 9,8 km de course, plus 2,1 km et 6 minutes d'approche, 25 minutes en tout (course et approche).\n→ 18,40 ÷ (9,8 + 2,1 km) = 1,55 €/km\n→ 18,40 ÷ 25 min × 60 = 44,16 €/h\nVerdict de l'app : rentable, au-dessus du seuil.\n\nCommente RADAR et je t'envoie le lien de l'essai gratuit en privé. 7 jours, sans engagement, sur iPhone.\n\n" + IND_FR,
    hashtags=H_RADAR, checks=["Vraie capture", "Calculs vérifiés", "Mention d'indépendance", "Aucune promesse", "Mot-clé RADAR"])

add('eng-radar-20270103-post', 'ig-radar-0103', 'photo',
    {"brand": "radar", "photo": IA + "cafe.jpg", "ton": "sombre",
     "title": "9,60 € pour 4&nbsp;km. Tu&nbsp;la&nbsp;prends&nbsp;?", "subtitle": "Exemple : 4,1 km et 12 minutes de course, plus 2,4 km et 7 minutes d'approche.",
     "cta": "Réponds OUI ou NON", "ia": True, "size": 84},
    brand_id='radar', channel='instagram', scheduled_at=d(3) + 'T18:00', format='Tu la prends ?', visual={'bg': 'encre'},
    offre={"prix": "9,60 €", "km": "4,1 km", "min": "12 min", "approche": "2,4 km · 7 min"},
    title="9,60 € pour 4 km. Tu la prends ?",
    caption="Une petite course de dimanche soir. Tu la prends ?\n\nOffre d'exemple : 9,60 €, 4,1 km et 12 minutes de course, plus 2,4 km et 7 minutes d'approche.\nApproche comprise :\n→ 9,60 ÷ (4,1 + 2,4 km) = 1,48 €/km\n→ 9,60 ÷ (12 + 7 min) × 60 = 30,32 €/h\n\nOUI ou NON, avec ton seuil à toi ? Réponds en commentaire.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Offre d'exemple", "Aucune promesse", "Image générée par IA"])

# ---------------- Radar VTC Facebook ----------------
add('fb-radar-20261228', 'fb-radar-1228', 'photo',
    {"brand": "radar", "photo": IA + "matin-givre.jpg", "ton": "sombre",
     "title": "Tes pneus en hiver : 3&nbsp;vérifications.", "subtitle": "La pression à froid, l'usure, l'état des flancs.",
     "cta": "À garder", "ia": True, "size": 80},
    brand_id='radar', channel='facebook', scheduled_at=d(28) + 'T19:30', format='image',
    title="Facebook : tes pneus en hiver, 3 vérifications",
    caption="Tu fais des centaines de kilomètres par semaine : en hiver, tes pneus travaillent encore plus. 3 vérifications simples :\n\n1. La pression, à froid, une fois par mois : la bonne valeur est sur l'étiquette de la portière ou dans le carnet du véhicule. Le froid la fait baisser.\n2. L'usure : en France, la profondeur minimum légale est de 1,6 mm. Les témoins d'usure dans les rainures te le montrent.\n3. Les flancs : une bosse, une coupure ou une craquelure, c'est direct chez le garagiste.\n\nEt toi, tu roules en pneus hiver, 4 saisons ou été ?\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Conseil à garder", "Aucune promesse", "Image générée par IA"])

add('fb-radar-20261230', 'fb-radar-1230', 'photo',
    {"brand": "radar", "photo": IA + "route.jpg", "ton": "sombre",
     "title": "Ta plus longue course de 2026, c'était&nbsp;combien&nbsp;?", "subtitle": "A : moins de 50 km · B : 50 à 100 km · C : plus de 100&nbsp;km.",
     "cta": "Réponds en commentaire", "ia": True, "size": 74},
    brand_id='radar', channel='facebook', scheduled_at=d(30) + 'T12:30', format='image',
    title="Facebook : ta plus longue course de 2026 (A, B, C)",
    caption="Question de fin d'année pour les chauffeurs : ta plus longue course de 2026, c'était combien ?\n\nA : moins de 50 km\nB : entre 50 et 100 km\nC : plus de 100 km\n\nRéponds juste A, B ou C en commentaire. Et si tu te souviens de la destination, raconte.\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Question facile", "Image générée par IA"])

add('fb-radar-20270103', 'fb-radar-0103', 'photo',
    {"brand": "radar", "photo": IA + "volant.jpg", "ton": "sombre",
     "title": "2027 : décide avec tes chiffres, pas au&nbsp;feeling.", "subtitle": "Le €/km et le €/h de chaque offre, approche comprise, en une capture.",
     "cta": "Essai gratuit 7 jours", "ia": True, "size": 72},
    brand_id='radar', channel='facebook', scheduled_at=d(3) + 'T10:00', format='image', link=APP_FR,
    title="Facebook : décide avec tes chiffres (App Store)",
    caption="Nouvelle année, même question à chaque offre : je la prends ou pas ?\n\nAvec Radar VTC, tu fais une capture d'écran de l'offre et l'app te donne le €/km et le €/h, approche comprise, avec un verdict selon tes propres seuils. Tu as aussi les trains et les avions qui arrivent, les zones où tes offres paient le mieux, et l'historique de tes courses avec tes stats.\n\nRadar VTC Pro : 2,99 € par mois ou 24,99 € par an, essai gratuit 7 jours, sans engagement, sur iPhone :\nhttps://apps.apple.com/fr/app/id6829886766\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Lien App Store en entier", "Vraies fonctions", "Prix publiés", "Aucune promesse", "Image générée par IA"])


# ---------------- Ride Radar Instagram (+ Facebook) 19:00 ----------------
def uk(day, title_html, title, subtitle, photo, cta, caption, checks, size=80, ia=True, ton="sombre", **extra):
    src = photo if '/' in photo else f"banque/photos-ia/{photo}.jpg"
    tail = f"\n\n{IND_UK}" + ("\nAI-generated image." if ia else "")
    add(f'uk-{d(day).replace("-", "")}', f'ig-rideradar-{tag(day)}', 'photo',
        {"brand": "rideradar", "photo": src, "ton": ton, "title": title_html,
         "subtitle": subtitle, "cta": cta, "ia": ia, "size": size},
        brand_id='rideradar', channel='instagram', scheduled_at=f'{d(day)}T19:00', format='Photo', visual={'bg': 'encre'},
        title=title, caption=caption + tail, hashtags=H_UK,
        checks=["No people, no app screen", "No earnings promise", "Independence line"] + (["AI-generated image"] if ia else ["Real Unsplash photo"]) + checks,
        facebook_page="Rideradar (1410746815462808)", **extra)


uk(28, "£19.60 for 11.2&nbsp;miles. Would&nbsp;you&nbsp;take&nbsp;it?", "£19.60 for 11.2 miles. Would you take it?",
   "Example only: an 11.2-mile trip (28 min), plus a 2.3-mile pickup (7 min).", "rue-uk-pluie", "Reply YES or NO",
   "A wet night, a longer job across town. Would you take it?\n\nExample only: £19.60 for an 11.2-mile trip (28 min), with a 2.3-mile pickup (7 min).\nPickup included:\n→ £19.60 ÷ (11.2 + 2.3 mi) = £1.45/mile\n→ £19.60 ÷ (28 + 7 min) × 60 = £33.60/hr\n\nYES or NO? Tell us in the comments. The verdict tomorrow.",
   ["Maths checked"], size=76)
uk(29, "£1.75/mile? No: £1.45 with the&nbsp;pickup.", "£1.75/mile? No: £1.45 with the pickup.",
   "Yesterday's example: the pickup changes both numbers.", "cafe-uk-sombre", "7-day free trial",
   "The verdict on yesterday's example: £19.60, an 11.2-mile trip (28 min) plus a 2.3-mile pickup (7 min).\n\nTrip only, it looks like:\n→ £19.60 ÷ 11.2 mi = £1.75/mile\n→ £19.60 ÷ 28 min × 60 = £42.00/hr\nPickup included, the real numbers:\n→ £19.60 ÷ (11.2 + 2.3 mi) = £1.45/mile\n→ £19.60 ÷ (28 + 7 min) × 60 = £33.60/hr\n\nThe pickup isn't paid, but you still drive it. Ride Radar works it out from one screenshot of the offer and gives a verdict against your own thresholds.\n\nDid you take it?",
   ["Maths checked", "Follow-up of Monday"], size=74)
uk(30, "New Year's Eve: 3 rules to decide&nbsp;fast.", "New Year's Eve: 3 rules to decide fast.",
   "Set your minimum before you log on, always count the pickup, take a break every 2 hours.", "pluie", "Save this post",
   "On New Year's Eve the offers keep coming and you decide in seconds. 3 rules to set before you go:\n\n1. Set your minimum £/mile and £/hr before you log on, not at 2 am.\n2. Always count the pickup: £/mile = fare ÷ (trip miles + pickup miles).\n3. Take a proper break every couple of hours, even when it's busy.\n\nSave this post and send it to a driver mate who's working tomorrow night.",
   ["Useful post", "Formula correct"], size=78)
uk(31, "Tonight: long jobs or short&nbsp;ones?", "Tonight: long jobs or short ones?",
   "A: long jobs, fewer pickups · B: short ones, in town.", "telephone-nuit", "Reply A or B",
   "New Year's Eve: what do you go for?\n\nA: long jobs, fewer pickups through the night\nB: short ones in town, one after another\n\nReply A or B in the comments, and tell us why. Drive safe tonight.",
   ["Easy question"], size=82)
uk(1, "Happy New Year! Your driver resolution for&nbsp;2027?", "Happy New Year! Your driver resolution for 2027?",
   "More breaks? A minimum and stick to it? Track your costs?", "matin-givre", "Tell us below",
   "Happy New Year to every driver, and especially to those who worked last night.\n\nYour driver resolution for 2027?\nMore breaks, a minimum £/hr and sticking to it, tracking your costs every month, fewer hours…\n\nTell us in the comments. We'll check back in a month.",
   ["Open question"], size=72)
uk(2, "Every ride, scored.", "Every ride, scored.",
   "Your history in Ride Radar: every offer you check is saved with its £/mile, £/hr and verdict.", "support", "7-day free trial",
   "New year, clean start: do you know which of your rides were really worth it?\n\nRide Radar keeps your history with every ride scored: the £/mile and £/hr (pickup included) and the verdict against your own thresholds. It also shows the planes landing near you and the zones that pay best.\n\niPhone · 7-day free trial · link in bio",
   ["Real features only"], size=88)
uk(3, "£8.90 for 3.4&nbsp;miles. Would&nbsp;you&nbsp;take&nbsp;it?", "£8.90 for 3.4 miles. Would you take it?",
   "Example only: a 3.4-mile trip (11 min), plus a 1.9-mile pickup (6 min).", "route", "Reply YES or NO",
   "A short Sunday job, pickup almost as long as the trip. Would you take it?\n\nExample only: £8.90 for a 3.4-mile trip (11 min), with a 1.9-mile pickup (6 min).\nPickup included:\n→ £8.90 ÷ (3.4 + 1.9 mi) = £1.68/mile\n→ £8.90 ÷ (11 + 6 min) × 60 = £31.41/hr\n\nYES or NO, with your own minimum? Tell us in the comments.",
   ["Maths checked"], size=80)

if __name__ == '__main__':
    for p in P:
        json.dump(p['spec'], open(os.path.join(ICI, p['img'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(P, open(os.path.join(ICI, 'semaine.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(P), 'posts')
