#!/usr/bin/env python3
"""Semaine du 21 au 27 décembre 2026 : posts JBKT, Radar VTC, Ride Radar (+ 4 stories Gloova à valider : 23, 25, 26, 27).
python3 outil/semaines/2026-12-21/semaine.py   -> écrit les JSON de rendu et semaine.json
Gloova : posts Instagram et Facebook déjà programmés ou en réserve toute la semaine (n17, fs-c, rm-01) : rien d'ajouté au fil.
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


# ---------------- JBKT Instagram 09:00 (vouvoiement, 5 utiles/questions + 2 démos) ----------------
add('eng-jbkt-20261221-post', 'ig-jbkt-1221', 'photo',
    {"brand": "jbkt", "photo": IA + "materiel-atelier.jpg", "ton": "clair",
     "title": "Le matériel prêté à l'équipe, vous&nbsp;le&nbsp;notez&nbsp;où&nbsp;?", "subtitle": "A : un cahier · B : un fichier · C : nulle part, on se fait confiance.",
     "cta": "Répondez A, B ou C", "ia": True, "size": 72},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-21T09:00', format='Ce ou ça', visual={'bg': 'clair'},
    title="Le matériel prêté à l'équipe, vous le notez où ?",
    caption="Une perceuse, un jeu de clés, une rallonge… Le matériel prêté à l'équipe, vous le notez où ?\n\nA : dans un cahier\nB : dans un fichier (Excel, Google Sheets…)\nC : nulle part, on se fait confiance\n\nRépondez A, B ou C en commentaire. Et dites-nous ce qui disparaît le plus souvent chez vous.\n\nImage générée par IA.",
    hashtags=["#Artisan", "#BTP", "#PME", "#Organisation"],
    checks=["DA 23/11", "Image générée par IA", "Question facile (70/30)"])

add('eng-jbkt-20261222-post', 'ig-jbkt-1222', 'mockup',
    {"brand": "jbkt", "fond": "clair", "title": "Le planning de l'équipe, dans la poche de&nbsp;chacun.",
     "subtitle": "Exemple d'outil : la semaine au bureau, la journée de chacun sur son téléphone.",
     "cta": "Démo gratuite de 30 min", "mention": "Démo · données fictives", "size": 66,
     "devices": [{"type": "laptop", "src": "banque/jbkt/outils-metier/outils-metier-planning-equipe-1-ordinateur.jpg", "x": 36, "y": 600, "w": 860, "rot": 0, "z": 1},
                 {"type": "phone", "src": "banque/jbkt/outils-metier/outils-metier-planning-equipe-2-telephone.jpg", "x": 760, "y": 640, "w": 290, "rot": 0, "z": 2}]},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-22T09:00', format='Mockup', visual={'bg': 'clair'},
    title="Le planning de l'équipe, dans la poche de chacun.",
    caption="Le planning de janvier : sur le frigo, dans un Excel, ou dans 15 messages ?\n\nExemple d'outil de planning que nous pouvons construire :\n· au bureau, la semaine de chacun, site par site\n· sur son téléphone, chaque salarié voit sa journée\n· les congés se demandent en quelques gestes\n· un changement ? chacun est prévenu tout de suite\n\nDémo réalisée avec des données fictives (entreprise inventée).\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.",
    hashtags=["#Planning", "#PME", "#Organisation", "#GrandEst"],
    checks=["Démo · données fictives", "Jamais de prix", "Mot-clé DEMO"], demo='outils-metier-planning-equipe')

add('eng-jbkt-20261223-post', 'ig-jbkt-1223', 'photo',
    {"brand": "jbkt", "photo": IA + "bureau-dossiers.jpg", "ton": "clair",
     "title": "Un fichier partagé à plusieurs : 4&nbsp;règles.", "subtitle": "Un seul fichier en ligne, pas de copies par e-mail, l'historique des versions, la lecture seule.",
     "cta": "Enregistrez ce post", "ia": True, "size": 74},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-23T09:00', format='Astuce', visual={'bg': 'clair'},
    title="Un fichier partagé à plusieurs : 4 règles.",
    caption="Un tableau que toute l'équipe remplit ? 4 règles pour ne pas finir avec 6 versions différentes :\n\n1. Un seul fichier, en ligne (Google Sheets, ou Excel sur OneDrive ou SharePoint).\n2. On envoie le lien, jamais une copie en pièce jointe.\n3. En cas d'erreur, l'historique des versions permet de revenir en arrière (Fichier > Historique des versions).\n4. Ceux qui consultent seulement ont un accès en lecture seule.\n\nEnregistrez ce post et envoyez-le à la personne qui gère vos tableaux.\n\nImage générée par IA.",
    hashtags=["#Excel", "#GoogleSheets", "#PME", "#Organisation"],
    checks=["DA 23/11", "Image générée par IA", "Utile (70/30)", "Astuce Excel / Google (demande de Karim)"])

add('eng-jbkt-20261224-post', 'ig-jbkt-1224', 'photo',
    {"brand": "jbkt", "photo": IA + "atelier-fetes.jpg", "ton": "clair",
     "title": "Entre les fêtes, votre entreprise&nbsp;tourne&nbsp;?", "subtitle": "A : on ferme tout · B : on tourne au ralenti · C : on travaille normalement.",
     "cta": "Répondez A, B ou C", "ia": True, "size": 76},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-24T09:00', format='Ce ou ça', visual={'bg': 'clair'},
    title="Entre les fêtes, votre entreprise tourne ?",
    caption="Entre Noël et le Nouvel An, chez vous, c'est comment ?\n\nA : on ferme tout\nB : on tourne au ralenti, avec une petite équipe\nC : on travaille normalement\n\nRépondez A, B ou C en commentaire. Et bonnes fêtes à toutes les équipes qui tiennent la boutique.\n\nImage générée par IA.",
    hashtags=["#PME", "#Artisan", "#Commerce", "#GrandEst"],
    checks=["DA 23/11", "Image générée par IA", "Question facile"])

add('eng-jbkt-20261225-post', 'ig-jbkt-1225', 'photo',
    {"brand": "jbkt", "photo": IA + "bureau-noel.jpg", "ton": "clair",
     "title": "Joyeux Noël, et merci à ceux qui travaillent aujourd'hui.", "subtitle": "Artisans de garde, commerçants, restaurateurs, équipes d'astreinte.",
     "cta": "Bonnes fêtes", "ia": True, "size": 68},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-25T09:00', format='Question ouverte', visual={'bg': 'clair'},
    title="Joyeux Noël, et merci à ceux qui travaillent aujourd'hui.",
    caption="Joyeux Noël à tous les patrons, artisans, commerçants et à leurs équipes.\n\nUne pensée pour ceux qui travaillent aujourd'hui : dépannages, astreintes, restaurants, boulangeries, magasins ouverts. Vous êtes nombreux.\n\nVous travaillez aujourd'hui ? Dites-nous votre métier en commentaire.\n\nImage générée par IA.",
    hashtags=["#JoyeuxNoel", "#PME", "#Artisan", "#Commerce"],
    checks=["DA 23/11", "Image générée par IA", "Question facile", "Rien d'inventé"])

add('eng-jbkt-20261226-post', 'ig-jbkt-1226', 'mockup',
    {"brand": "jbkt", "fond": "sombre", "title": "La commande en ligne, et le retrait à l'heure&nbsp;choisie.",
     "subtitle": "Exemple d'outil pour une boulangerie : le client choisit, réserve son créneau, passe prendre.",
     "cta": "Démo gratuite de 30 min", "mention": "Démo · données fictives", "size": 64,
     "devices": [{"type": "laptop", "src": "banque/jbkt/apps/apps-boulangerie-4-ordinateur.jpg", "x": 36, "y": 620, "w": 820, "rot": 0, "z": 1},
                 {"type": "phone", "src": "banque/jbkt/apps/apps-boulangerie-2-telephone.jpg", "x": 760, "y": 600, "w": 290, "rot": 0, "z": 2}]},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-26T09:00', format='Mockup', visual={'bg': 'nuit'},
    title="La commande en ligne, et le retrait à l'heure choisie.",
    caption="Bûches, galettes, pain du dimanche : en période de fêtes, le téléphone de la boulangerie ne s'arrête pas.\n\nExemple de commande en ligne que nous pouvons construire :\n· le client choisit ses produits sur son téléphone\n· il réserve son jour et son créneau de retrait\n· il paie en ligne ou en boutique\n· en boutique, les commandes du jour sont rangées par créneau\n\nDémo réalisée avec des données fictives (boulangerie inventée).\nÉcrivez DEMO en commentaire pour recevoir nos démos en privé.",
    hashtags=["#Boulangerie", "#Commerce", "#CommandeEnLigne", "#PME"],
    checks=["Démo · données fictives", "Jamais de prix", "Mot-clé DEMO"], demo='apps-boulangerie')

add('eng-jbkt-20261227-post', 'ig-jbkt-1227', 'photo',
    {"brand": "jbkt", "photo": U + "bureau-cuir-sombre.jpg", "ton": "sombre",
     "title": "Votre boîte mail : 3&nbsp;dossiers suffisent.", "subtitle": "À traiter, En attente, Classé. Et une boîte de réception vide chaque soir.",
     "cta": "Enregistrez ce post", "ia": False, "size": 78},
    brand_id='jbkt', channel='instagram', scheduled_at='2026-12-27T09:00', format='Astuce', visual={'bg': 'nuit'},
    title="Votre boîte mail : 3 dossiers suffisent.",
    caption="Une boîte mail à 2 000 messages ? Pour la rentrée, 3 dossiers suffisent :\n\n1. À traiter : ce qui demande une action de votre part.\n2. En attente : vous attendez une réponse (un devis, une livraison, un paiement).\n3. Classé : tout le reste, retrouvable avec la recherche.\n\nChaque soir, la boîte de réception est vide : chaque message est dans l'un des 3.\nEnregistrez ce post pour votre première journée de janvier.\nDémo gratuite de 30 minutes : lien en bio.",
    hashtags=["#Organisation", "#PME", "#Entrepreneur", "#Productivite"],
    checks=["DA 23/11", "Vraie photo Unsplash libre de droits", "Utile (70/30)"])

# ---------------- JBKT Facebook ----------------
add('fb-jbkt-20261221', 'fb-jbkt-1221', 'photo',
    {"brand": "jbkt", "photo": IA + "poste-accueil.jpg", "ton": "clair",
     "title": "Un nouveau salarié en janvier : 4&nbsp;choses à&nbsp;préparer.", "subtitle": "Ses accès, son planning, une fiche des consignes, une personne référente.",
     "cta": "À garder", "ia": True, "size": 72},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-21T12:30', format='image',
    title="Facebook : un nouveau salarié en janvier, 4 choses à préparer",
    caption="Quelqu'un arrive dans votre équipe en janvier ? 4 choses à préparer avant les congés, pour que son premier jour se passe bien :\n\n1. Ses accès : adresse e-mail, mots de passe des outils, clés ou badge.\n2. Son planning des 2 premières semaines, écrit quelque part.\n3. Une fiche d'une page avec les consignes de base : horaires, sécurité, à qui demander quoi.\n4. Une personne référente, prévenue à l'avance, pour répondre à ses questions.\n\nEt chez vous, qu'est-ce qui manque le plus souvent le premier jour ?\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Conseil à garder", "Image générée par IA", "Jamais de prix"])

add('fb-jbkt-20261223', 'fb-jbkt-1223', 'photo',
    {"brand": "jbkt", "photo": U + "entrepot.jpg", "ton": "clair",
     "title": "Vos tickets de frais, vous&nbsp;les&nbsp;gardez&nbsp;comment&nbsp;?", "subtitle": "A : dans une boîte · B : en photo · C : dans une appli · D : le comptable s'en occupe.",
     "cta": "Répondez en commentaire", "ia": False, "size": 66},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-23T19:30', format='image',
    title="Facebook : vos tickets de frais (A, B, C, D)",
    caption="Question de fin d'année pour les patrons et indépendants : vos tickets et factures de frais (carburant, repas, fournitures), vous les gardez comment ?\n\nA : dans une boîte ou une enveloppe\nB : en photo sur le téléphone\nC : dans une appli\nD : je donne tout au comptable\n\nRépondez juste A, B, C ou D en commentaire. Et si vous avez une méthode qui marche, partagez-la.",
    checks=["Écrit pour Facebook", "Question facile", "Vraie photo Unsplash libre de droits"])

add('fb-jbkt-20261227', 'fb-jbkt-1227', 'photo',
    {"brand": "jbkt", "photo": IA + "boulangerie.jpg", "ton": "clair",
     "title": "Une application faite pour votre métier.", "subtitle": "Exemple d'outil que nous construisons : vos étapes, vos clients, vos mots.",
     "cta": "Démo gratuite de 30 min", "ia": True, "size": 78},
    brand_id='jbkt', channel='facebook', scheduled_at='2026-12-27T10:00', format='image',
    link="https://www.jbktsolutionsdigitales.fr/creation-application-sur-mesure",
    title="Facebook : application sur mesure (lien du site)",
    caption="Commandes au téléphone, rendez-vous sur un carnet, suivi dans trois fichiers différents… Et si votre entreprise avait sa propre application, pensée pour votre façon de travailler ?\n\nC'est ce que nous construisons chez JBKT : des applications sur téléphone, tablette ou ordinateur, pour vos clients ou pour votre équipe. On commence toujours par une démo gratuite de 30 minutes, puis une visite pour comprendre votre métier.\n\nComment on travaille, et des exemples :\nhttps://www.jbktsolutionsdigitales.fr/creation-application-sur-mesure\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Lien du site en entier", "Jamais de prix", "Image générée par IA"])

# ---------------- Radar VTC Instagram 18:00 (tutoiement) ----------------
add('eng-radar-20261221-post', 'ig-radar-1221', 'photo',
    {"brand": "radar", "photo": IA + "telephone-nuit.jpg", "ton": "sombre",
     "title": "12,80 € pour 6&nbsp;km. Tu&nbsp;la&nbsp;prends&nbsp;?", "subtitle": "Exemple : 6,2 km et 18 minutes de course, plus 1,8 km et 5 minutes d'approche.",
     "cta": "Réponds OUI ou NON", "ia": True, "size": 84},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-21T18:00', format='Tu la prends ?', visual={'bg': 'encre'},
    offre={"prix": "12,80 €", "km": "6,2 km", "min": "18 min", "approche": "1,8 km · 5 min"},
    title="12,80 € pour 6 km. Tu la prends ?",
    caption="Une petite course en ville, approche courte. Tu la prends ?\n\nOffre d'exemple : 12,80 €, 6,2 km et 18 minutes de course, plus 1,8 km et 5 minutes d'approche.\nApproche comprise :\n→ 12,80 ÷ (6,2 + 1,8 km) = 1,60 €/km\n→ 12,80 ÷ (18 + 5 min) × 60 = 33,39 €/h\n\nAvec ton seuil à toi, c'est OUI ou NON ? Réponds en commentaire. Le verdict demain.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Offre d'exemple", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261222-post', 'ig-radar-1222', 'photo',
    {"brand": "radar", "photo": IA + "bouchons-noel.jpg", "ton": "sombre",
     "title": "1,60 €/km mais 33,39&nbsp;€/h. Alors, oui ou&nbsp;non&nbsp;?", "subtitle": "L'offre d'hier : un bon €/km, mais les bouchons font baisser le €/h.",
     "cta": "Essai gratuit 7 jours", "ia": True, "size": 74},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-22T18:00', format='Le verdict', visual={'bg': 'encre'},
    title="1,60 €/km mais 33,39 €/h. Alors, oui ou non ?",
    caption="Le verdict de l'offre d'hier : 12,80 € pour 6,2 km et 18 minutes de course, plus 1,8 km et 5 minutes d'approche.\n\nSans l'approche, on se dit :\n→ 12,80 ÷ 6,2 km = 2,06 €/km\n→ 12,80 ÷ 18 min × 60 = 42,67 €/h\nAvec l'approche, la vraie valeur :\n→ 12,80 ÷ (6,2 + 1,8 km) = 1,60 €/km\n→ 12,80 ÷ (18 + 5 min) × 60 = 33,39 €/h\n\nC'est l'inverse de la course d'autoroute : en ville, le €/km est bon, mais le temps passé dans les bouchons fait baisser le €/h. Si ton seuil est en €/km, c'est souvent oui ; s'il est en €/h, ça se discute. Dans Radar VTC, tu règles tes seuils et le verdict suit.\n\nEt toi, tu l'avais prise ?\nEssai gratuit 7 jours sur l'App Store.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Calculs vérifiés", "Suite du post de lundi", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261223-post', 'ig-radar-1223', 'photo',
    {"brand": "radar", "photo": IA + "autoroute.jpg", "ton": "sombre",
     "title": "Bouchons de fin d'année : tu coupes ou tu&nbsp;continues&nbsp;?", "subtitle": "A : je me déconnecte et je fais une pause · B : je continue.",
     "cta": "Réponds A ou B", "ia": True, "size": 74},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-23T18:00', format='A ou B', visual={'bg': 'encre'},
    title="Bouchons de fin d'année : tu coupes ou tu continues ?",
    caption="Les veilles de fêtes, ça bouchonne partout. Toi, tu fais quoi ?\n\nA : je me déconnecte et je fais une pause en attendant que ça se dégage\nB : je continue, les courses tombent quand même\n\nRéponds A ou B en commentaire, et dis pourquoi.\nCommente RADAR et je t'envoie le lien de l'essai gratuit en privé.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question facile", "Mot-clé RADAR", "Image générée par IA"])

add('eng-radar-20261224-post', 'ig-radar-1224', 'photo',
    {"brand": "radar", "photo": IA + "volant.jpg", "ton": "sombre",
     "title": "Ton seuil en €/h, en 3&nbsp;étapes.", "subtitle": "Tes frais du mois, tes heures connecté, ce que tu veux te payer de l'heure.",
     "cta": "Enregistre ce post", "ia": True, "size": 84},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-24T18:00', format='Astuce', visual={'bg': 'encre'},
    title="Ton seuil en €/h, en 3 étapes.",
    caption="Ton seuil en €/h, c'est le chiffre sous lequel une course ne vaut pas ton temps. En 3 étapes :\n\n1. Additionne tes frais du mois : carburant ou recharge, entretien, assurance, voiture, lavages.\n2. Divise par tes heures connecté du mois. Exemple (chiffres d'exemple) : 1 450 € ÷ 160 h = 9,06 € de frais par heure.\n3. Ajoute ce que tu veux te payer de l'heure : c'est ton seuil en €/h.\n\nEnsuite, compare chaque offre à ce seuil, approche comprise : prix ÷ (minutes de course + minutes d'approche) × 60.\n\nEnregistre ce post et envoie-le à un collègue chauffeur.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Utile (70/30)", "Calculs vérifiés", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261225-post', 'ig-radar-1225', 'photo',
    {"brand": "radar", "photo": IA + "tableau-bord-fetes.jpg", "ton": "sombre",
     "title": "Joyeux Noël aux chauffeurs qui roulent aujourd'hui.", "subtitle": "Bonne route, et prends soin de toi.",
     "cta": "Bonnes fêtes", "ia": True, "size": 76},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-25T18:00', format='Question ouverte', visual={'bg': 'encre'},
    title="Joyeux Noël aux chauffeurs qui roulent aujourd'hui.",
    caption="Joyeux Noël à tous les chauffeurs, et surtout à ceux qui roulent aujourd'hui pour ramener tout le monde chez soi.\n\nTu roules ce soir ? Dis-nous en un mot comment ça se passe.\n\nBonne route.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question facile", "Aucune promesse", "Image générée par IA"])

add('eng-radar-20261226-post', 'ig-radar-1226', 'mockup',
    {"brand": "radar", "fond": "clair", "title": "Où ça paie, zone par&nbsp;zone.",
     "subtitle": "Capture réelle de l'app : le €/km, le €/h et le prix moyen de chaque zone où tu as eu des offres.",
     "cta": "Essai gratuit 7 jours", "mention": "Capture réelle", "mention_pos": "haut", "size": 80,
     "devices": [{"type": "phone", "src": "banque/radar/radar-zones.jpg", "x": 500, "y": 450, "w": 500, "rot": 4, "z": 2}]},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-26T18:00', format='Mockup (vraie capture)', visual={'bg': 'gris'},
    title="Où ça paie, zone par zone.",
    caption="Tu sais dans quel quartier tes offres paient le mieux ?\n\nDans Radar VTC, l'écran « Taux par zone » range tes offres par zone : le €/km (vert, orange ou rouge), le €/h, le prix moyen et le nombre de courses prises. Sur cette vraie capture, la zone en tête affiche 1,78 €/km. Tu peux filtrer par plateforme.\n\nCommente RADAR et je t'envoie le lien de l'essai gratuit en privé. 7 jours, sans engagement, sur iPhone.\n\n" + IND_FR,
    hashtags=H_RADAR, checks=["Vraie capture", "Mention d'indépendance", "Aucune promesse", "Mot-clé RADAR"])

add('eng-radar-20261227-post', 'ig-radar-1227', 'photo',
    {"brand": "radar", "photo": IA + "pluie.jpg", "ton": "sombre",
     "title": "Le 31 au soir, tu&nbsp;roules&nbsp;?", "subtitle": "A : toute la nuit · B : jusqu'à minuit · C : non, je fais la fête.",
     "cta": "Réponds A, B ou C", "ia": True, "size": 86},
    brand_id='radar', channel='instagram', scheduled_at='2026-12-27T18:00', format='Question ouverte', visual={'bg': 'encre'},
    title="Le 31 au soir, tu roules ?",
    caption="Saint-Sylvestre : c'est quoi ton plan ?\n\nA : je roule toute la nuit\nB : je roule jusqu'à minuit, puis je rentre\nC : je ne roule pas, je fais la fête\n\nRéponds A, B ou C en commentaire. Tague un collègue chauffeur qui sera sur la route.\n\nImage générée par IA.",
    hashtags=H_RADAR, checks=["Question facile", "Image générée par IA"])

# ---------------- Radar VTC Facebook ----------------
add('fb-radar-20261221', 'fb-radar-1221', 'photo',
    {"brand": "radar", "photo": IA + "aire-pause.jpg", "ton": "sombre",
     "title": "Longues journées de fêtes : une pause toutes les 2&nbsp;heures.", "subtitle": "15 minutes, moteur coupé, hors de la voiture si possible.",
     "cta": "À garder", "ia": True, "size": 72},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-21T12:30', format='image',
    title="Facebook : une pause toutes les 2 heures",
    caption="Pendant les fêtes, les journées s'allongent : courses de nuit, bouchons, retours d'aéroport. La fatigue arrive sans prévenir.\n\nLe repère de la Sécurité routière : une pause d'au moins 15 minutes toutes les 2 heures de conduite.\n\n3 réflexes simples :\n1. Déconnecte-toi pendant la pause, pour ne pas être tenté d'accepter « une dernière ».\n2. Sors de la voiture, marche un peu, bois de l'eau.\n3. Si tes yeux piquent ou si tu bâilles, c'est déjà le signal : arrête-toi.\n\nEt toi, tu fais tes pauses à heure fixe ou quand c'est calme ?\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Conseil à garder", "Aucune promesse", "Image générée par IA"])

add('fb-radar-20261223', 'fb-radar-1223', 'photo',
    {"brand": "radar", "photo": IA + "route.jpg", "ton": "sombre",
     "title": "Entre Noël et le Nouvel An, tu&nbsp;roules&nbsp;plus&nbsp;?", "subtitle": "A : plus que d'habitude · B : moins · C : pareil.",
     "cta": "Réponds en commentaire", "ia": True, "size": 80},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-23T19:30', format='image',
    title="Facebook : entre Noël et le Nouvel An, tu roules plus ? (A, B, C)",
    caption="Question du jour pour les chauffeurs : entre Noël et le Nouvel An, tu roules comment ?\n\nA : plus que d'habitude\nB : moins, c'est ma semaine de repos\nC : pareil que le reste de l'année\n\nRéponds juste A, B ou C en commentaire. Bonnes fêtes à tous ceux qui seront sur la route.\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Question facile", "Image générée par IA"])

add('fb-radar-20261227', 'fb-radar-1227', 'photo',
    {"brand": "radar", "photo": IA + "support.jpg", "ton": "sombre",
     "title": "Rentable ou pas, en un&nbsp;toucher.", "subtitle": "Une capture de l'offre : le €/km, le €/h et un verdict, approche comprise.",
     "cta": "Essai gratuit 7 jours", "ia": True, "size": 86},
    brand_id='radar', channel='facebook', scheduled_at='2026-12-27T19:30', format='image', link=APP_FR,
    title="Facebook : rentable ou pas, en un toucher (App Store)",
    caption="Une offre arrive, et tu as quelques secondes pour décider.\n\nRadar VTC fait le calcul pour toi : tu fais une capture d'écran de l'offre, l'app affiche le €/km et le €/h, approche comprise, et un verdict selon tes propres seuils. Tu retrouves aussi les trains et les avions qui arrivent, les zones où tes offres paient le mieux et l'historique de tes courses.\n\nEssai gratuit 7 jours, sans engagement, sur iPhone :\nhttps://apps.apple.com/fr/app/id6829886766\n\nImage générée par IA.",
    checks=["Écrit pour Facebook", "Lien App Store en entier", "Vraies fonctions", "Aucune promesse", "Image générée par IA"])


# ---------------- Ride Radar Instagram (+ Facebook) 19:00 ----------------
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


uk(21, "£16.40 for 7.8&nbsp;miles. Would&nbsp;you&nbsp;take&nbsp;it?", "£16.40 for 7.8 miles. Would you take it?",
   "Example only: a 7.8-mile trip (24 min), plus a 1.2-mile pickup (5 min).", "rue-uk-noel", "Reply YES or NO",
   "A city job before Christmas, short pickup. Would you take it?\n\nExample only: £16.40 for a 7.8-mile trip (24 min), with a 1.2-mile pickup (5 min).\nPickup included:\n→ £16.40 ÷ (7.8 + 1.2 mi) = £1.82/mile\n→ £16.40 ÷ (24 + 5 min) × 60 = £33.93/hr\n\nYES or NO? Tell us in the comments. The verdict tomorrow.",
   ["Maths checked"], size=78)
uk(22, "£2.10/mile? No: £1.82 with the&nbsp;pickup.", "£2.10/mile? No: £1.82 with the pickup.",
   "Yesterday's example: the pickup changes both numbers.", "bouchons-noel", "7-day free trial",
   "The verdict on yesterday's example: £16.40, a 7.8-mile trip (24 min) plus a 1.2-mile pickup (5 min).\n\nTrip only, it looks like:\n→ £16.40 ÷ 7.8 mi = £2.10/mile\n→ £16.40 ÷ 24 min × 60 = £41.00/hr\nPickup included, the real numbers:\n→ £16.40 ÷ (7.8 + 1.2 mi) = £1.82/mile\n→ £16.40 ÷ (24 + 5 min) × 60 = £33.93/hr\n\nA short pickup still counts. Ride Radar works it out from one screenshot of the offer and gives a verdict against your own thresholds.\n\nDid you take it?",
   ["Maths checked", "Follow-up of Monday"], size=74)
uk(23, "Christmas traffic: log off or&nbsp;keep&nbsp;going?", "Christmas traffic: log off or keep going?",
   "A: I log off and take a break · B: I keep going.", "rue-uk", "Reply A or B",
   "The last days before Christmas, traffic is everywhere. What do you do?\n\nA: I log off and take a break until it clears\nB: I keep going, the jobs still come in\n\nReply A or B in the comments, and tell us why.",
   ["Easy question"], size=76)
uk(24, "Your minimum £/hr, in 3&nbsp;steps.", "Your minimum £/hr, in 3 steps.",
   "Your monthly costs, your hours logged on, what you want to pay yourself.", "volant", "Save this post",
   "Your minimum £/hr is the line under which a job isn't worth your time. In 3 steps:\n\n1. Add up your monthly costs: fuel or charging, servicing, insurance, the car, washes.\n2. Divide by your hours logged on that month. Example only: £1,250 ÷ 160 hrs = £7.81 of costs per hour.\n3. Add what you want to pay yourself per hour: that's your minimum £/hr.\n\nThen check every offer against it, pickup included: fare ÷ (trip minutes + pickup minutes) × 60.\n\nSave this post and send it to a driver mate.",
   ["Useful post", "Maths checked"], size=84)
uk(25, "Merry Christmas to every driver on the road today.", "Merry Christmas to every driver on the road today.",
   "Drive safe, and look after yourself.", "tableau-bord-fetes", "Merry Christmas",
   "Merry Christmas to every driver, and especially to those on the road today, getting everyone home.\n\nDriving tonight? Tell us in one word how it's going.\n\nDrive safe.",
   ["Easy question"], size=72)
uk(26, "Boxing Day: driving or&nbsp;day&nbsp;off?", "Boxing Day: driving or day off?",
   "A: driving all day · B: only the evening · C: day off.", "matin-givre", "Reply A, B or C",
   "Boxing Day: what's your plan?\n\nA: I'm driving all day\nB: only the evening\nC: day off, leftovers and sofa\n\nReply A, B or C in the comments. Tag a driver mate.",
   ["Easy question"], size=84)
uk(27, "The zones that pay, at&nbsp;a&nbsp;glance.", "The zones that pay, at a glance.",
   "Ride Radar shows the zones that pay best, from the offers you analyse.", "telephone-nuit", "7-day free trial",
   "Do you know which part of town pays you best?\n\nRide Radar shows the zones that pay best, based on the offers you analyse, with the £/mile for each zone. It also scores every offer (pickup included), shows the planes landing near you and keeps your history with every ride scored.\n\niPhone · 7-day free trial · link in bio",
   ["Real features only"], size=80)

if __name__ == '__main__':
    for p in P:
        json.dump(p['spec'], open(os.path.join(ICI, p['img'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(P, open(os.path.join(ICI, 'semaine.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(P), 'posts')
