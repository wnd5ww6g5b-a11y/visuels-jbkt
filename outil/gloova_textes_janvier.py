"""Posts texte du damier, 12/01 au 03/02/2027 (couleurs C, R, N dans l'ordre). Sort les images + plan JSON pour le CRM."""
import asyncio, json
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-damier'
R="Réponds en commentaire 👇"
HT="#prothesisteongulaire #estheticienne #onglerie #institutdebeaute #prosdelabeaute"
P=[
 ('t-installation','R','2027-01-12',lambda c:g_txt(c,"Ce que tu aurais aimé savoir [en t'installant]&nbsp;?","Ton conseil peut aider une pro qui débute.",sz=104,top=340,sur_="Question",foot=R),
  "S'installer à son compte en onglerie ou en institut : ce que tu aurais aimé savoir avant ?\n\nTon conseil peut aider une pro qui débute. Écris-le en commentaire 👇","#prothesisteongulaire #estheticienne #autoentrepreneuse #onglerie #prosdelabeaute","Un seul conseil, lequel ? 👇"),
 ('t-page-4-lignes','N','2027-01-14',lambda c:g_liste(c,"À enregistrer","Ta page de réservation, [en 4 lignes].",["Tes horaires","Tes tarifs","Ta règle d'annulation","Ton lien en bio"],foot="Enregistre ce post"),
  "Page de réservation pour prothésiste ongulaire et esthéticienne : les 4 lignes à ne pas oublier 📌\n\nTes horaires, tes tarifs, ta règle d'annulation, ton lien en bio. Enregistre ce post.\n\nIl t'en manque une ?",HT,"Laquelle tu n'as pas encore mise ? 👇"),
 ('t-prestation','C','2027-01-16',lambda c:g_sondage(c,"Question","Ta prestation la plus demandée [en janvier]&nbsp;?",["Pose complète","Remplissage","Semi-permanent","Nail art"]),
  "Onglerie : ta prestation la plus demandée en janvier ?\n\nRéponds A, B, C ou D en commentaire 👇","#prothesisteongulaire #onglerie #nailart #semipermanent #prosdelabeaute","Pas dans la liste ? Dis-nous laquelle 👇"),
 ('t-messages-heure','R','2027-01-18',lambda c:g_sondage(c,"Question","Tu réponds aux messages [jusqu'à quelle heure]&nbsp;?",["18 h","20 h","22 h","Pas de limite"]),
  "Prothésiste ongulaire, esthéticienne : tu réponds aux messages de tes clientes jusqu'à quelle heure ?\n\nRéponds A, B, C ou D en commentaire 👇",HT,"Et le dimanche, tu réponds ? 👇"),
 ('t-reservent-seules','N','2027-01-20',lambda c:g_txt(c,"Tes clientes réservent seules. [Même à 23&nbsp;h.]","Ta page de réservation, à ton nom.",sz=116),
  "Réservation en ligne pour prothésiste ongulaire et esthéticienne : tes clientes réservent seules, même à 23 h 🌙\n\nTa page de réservation à ton nom, avec tes créneaux. Gratuit pour commencer. Lien en bio : gloova.fr\n\nTes clientes réservent comment, aujourd'hui ?","#prothesisteongulaire #estheticienne #reservationenligne #onglerie #gloova","Par message, par téléphone ou en ligne ? 👇"),
 ('t-jour-charge','C','2027-01-22',lambda c:g_sondage(c,"Question","Ton jour [le plus chargé]&nbsp;?",["Le mardi","Le vendredi","Le samedi","Ça dépend des semaines"]),
  "Onglerie, institut, salon de coiffure : c'est quoi ton jour le plus chargé de la semaine ?\n\nRéponds A, B, C ou D en commentaire 👇","#prothesisteongulaire #estheticienne #coiffeuse #onglerie #prosdelabeaute","Et ton jour le plus calme ? 👇"),
 ('t-conseil-debutante','R','2027-01-24',lambda c:g_txt(c,"Le conseil que tu donnerais [à une débutante]&nbsp;?","Une phrase suffit. On lit tout 👀",sz=112,top=350,sur_="Question",foot=R),
  "Prothésiste ongulaire, esthéticienne : le conseil que tu donnerais à une pro qui débute ?\n\nUne phrase suffit. Écris-la en commentaire 👇","#prothesisteongulaire #estheticienne #formationonglerie #onglerie #prosdelabeaute","Celui qu'on t'a donné, et qui t'a servi ? 👇"),
 ('t-lapins','N','2027-01-26',lambda c:g_sondage(c,"Question","Un lapin&nbsp;: [tu fais quoi]&nbsp;?",["Rien, ça arrive","Je préviens une fois","Je demande un acompte","Je ne la reprends plus"]),
  "Rendez-vous non honoré en onglerie ou en institut : tu fais quoi après un lapin ?\n\nRéponds A, B, C ou D en commentaire 👇","#prothesisteongulaire #estheticienne #noshow #onglerie #prosdelabeaute","Au bout de combien de lapins tu dis stop ? 👇"),
 ('t-fevrier','C','2027-01-28',lambda c:g_liste(c,"Février","La Saint-Valentin se prépare [maintenant].",["Ouvre tes créneaux du 13 et du 14","Prépare une offre à deux","Préviens tes clientes","Partage ton lien en bio"],foot="Enregistre ce post"),
  "Saint-Valentin en onglerie et en institut : la liste à préparer maintenant 💌\n\nOuvre tes créneaux, prépare une offre à deux, préviens tes clientes, partage ton lien. Enregistre ce post.\n\nTu prévois quelque chose pour le 14 février ?",HT,"Une offre spéciale, ou une semaine normale ? 👇"),
 ('t-prix-2027','R','2027-01-30',lambda c:g_sondage(c,"Question","Tu augmentes tes prix [en 2027]&nbsp;?",["Oui, c'est fait","Oui, bientôt","Non","J'hésite"]),
  "Tarifs en onglerie et en institut : tu augmentes tes prix en 2027 ?\n\nRéponds A, B, C ou D en commentaire 👇","#prothesisteongulaire #estheticienne #tarifs #onglerie #prosdelabeaute","Si tu hésites, dis-nous pourquoi 👇"),
 ('t-rappel','N','2027-02-01',lambda c:g_txt(c,"Un rappel part [tout seul] avant chaque rendez-vous.","Tu n'as plus à confirmer une par une.",sz=108),
  "Rappel de rendez-vous automatique pour prothésiste ongulaire et esthéticienne 🔔\n\nTes clientes reçoivent un rappel par e-mail avant leur rendez-vous. Tu n'as plus à confirmer une par une. Gratuit pour commencer. Lien en bio : gloova.fr\n\nTu confirmes encore tes rendez-vous à la main ?","#prothesisteongulaire #estheticienne #reservationenligne #onglerie #gloova","Tu envoies tes rappels quand ? 👇"),
 ('t-ou-tu-travailles','C','2027-02-03',lambda c:g_sondage(c,"Question","Tu travailles [où]&nbsp;?",["Chez moi","À domicile, chez mes clientes","En salon","Un peu de tout"]),
  "Prothésiste ongulaire, esthéticienne : tu travailles chez toi, à domicile ou en salon ?\n\nRéponds A, B, C ou D en commentaire 👇",HT,"Et tu aimerais changer ? 👇"),
]
async def main():
    plan=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,c,d,f,cap,ht,pin in P:
            h=f(c); await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f"{O}/{i}-{c}.jpg",type='jpeg',quality=92)
            plan.append(dict(id=i,col=c,date=d,cap=cap,ht=ht,pin=pin))
        await b.close()
    json.dump(plan,open('/tmp/plan_textes.json','w'),ensure_ascii=False)
asyncio.run(main())
