"""Suite du feed Gloova (après la page de 62) : par rangées de 3, motif en diagonale continu."""
import asyncio, os, json, sys
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-suite'; os.makedirs(O,exist_ok=True)
END="\n\n👉 Gratuit pour commencer, 14 jours de Pro offerts sans carte bancaire. Lien en bio : gloova.fr"
CONC="🎁 LE GRAND CONCOURS DES PROS DE LA BEAUTÉ 🎁\n\nEsthéticienne, prothésiste ongulaire, coiffeuse, spa praticienne ? On te fait un cadeau ✨\n\n🥇 1 an de Gloova Ultra + un bon d'achat de 100 € chez un fournisseur pro de la beauté\n🥈 6 mois de Gloova Pro+\n🥉 3 mois de Gloova Pro+\n🏅 1 mois de Gloova Pro+\n\nPour participer :\n1️⃣ Abonne-toi à @gloova_beauty\n2️⃣ Aime ce post\n3️⃣ Dis-nous en commentaire ta prestation la plus demandée, et identifie une consœur pro 💅\n\nTu avais déjà participé ? Notre page a fait peau neuve : recommente ici pour que ta participation compte.\n\n✨ Une chance en plus : crée ton compte gratuit sur gloova.fr (lien en bio) et partage ta page de réservation en story en mentionnant @gloova_beauty.\n\n📅 Jusqu'au 17 décembre à 23 h 59. Tirage au sort le 18 décembre, en story.\n\nRéservé aux pros de la beauté majeurs établis en France (SIRET). Participation gratuite, sans obligation d'achat. Règlement complet : gloova.fr/concours. Ce concours n'est ni organisé ni sponsorisé par Instagram ou Meta."
HT={'x':'#estheticienne #prothesisteongulaire #institutdebeaute #jeuconcours #concoursbeaute #gloova','b':'#estheticienne #institutdebeaute #prothesisteongulaire #reservationenligne #gloova',
    'c':'#salondebeaute #coiffeuse #barbier #agendaenligne #gloova',
    'd':'#cilsetsourcils #onglerie #institutdebeaute #reservationenligne #gloova #prosdelabeaute'}
# rangées de gauche à droite ; couleurs : rangée 1 = C N R, puis R C N, puis N R C...
ROWS=[
 ('2026-12-13',[
  dict(id='c-relancer',fmt='image',page=lambda:g_tel('C',"Clientes","Les clientes à relancer, [toutes seules].","Gloova te montre qui n'est pas revenue depuis longtemps. Tu relances en un clic.",S('10-clientes')),cap="Les clientes à relancer s'affichent toutes seules 💌\n\nPas revue depuis 3 mois ? Un clic sur « Relancer » et c'est fait."+END,ht='b'),
  dict(id='reel-absente',fmt='reel',cap="Elle n'est pas venue ? Ton acompte est conservé 🤝\n\nAvec l'acompte en ligne (Pro+ et Ultra), un rendez-vous manqué ne te coûte plus rien."+END,ht='b'),
  dict(id='car-concours',fmt='carousel',ht='x',cap=CONC,
   pages=lambda:[c_cover('R',"Jeu concours","Le grand concours des [pros de la beauté].","1 an de Gloova Ultra à gagner, et 3 autres lots."),
     g_liste('R',"4 lots à gagner","Ce que tu peux [gagner].",["1 an de Gloova Ultra + un bon d'achat pro de 100 €","6 mois de Gloova Pro+","3 mois de Gloova Pro+","1 mois de Gloova Pro+"],foot="Glisse →",num=True),
     g_liste('R',"Comment participer","3 étapes, [c'est tout].",["Abonne-toi à @gloova_beauty","Aime ce post","Dis en commentaire ta prestation la plus demandée et identifie une consœur pro"],foot="Glisse →",num=True),
     g_txt('R',"Jusqu'au [17 décembre], 23 h 59.","Tirage au sort le 18 décembre, en story.<br><br>Tu avais déjà participé ? Notre page a fait peau neuve : recommente sous ce post pour que ta participation compte.",sz=110,foot="Glisse →"),
     c_end('R',"Bonne chance [à toutes].","Réservé aux pros de la beauté majeurs établis en France. Gratuit, sans obligation d'achat. Règlement : gloova.fr/concours")])]), ('2026-12-16',[
  dict(id='r-promo',fmt='image',page=lambda:g_tel('R',"Codes promo","Une offre pour tes [jours calmes] ?","Crée un code promo en quelques secondes. Inclus dans Pro+ et Ultra.",S('24-cadeaux')),cap="Une offre pour remplir tes jours calmes ? 🏷️\n\nCrée un code promo en quelques secondes (Pro+ et Ultra)."+END,ht='d'),
  dict(id='c-site-ville',fmt='image',page=lambda:g_laptop('C',"Sur gloova.fr","Ton métier, [ta ville].","Des pages pour que tes futurs clients trouvent les salons près de chez eux.",b64('/home/claude/metier_top.jpg'),f=FS),cap="Ton métier, ta ville 📍\n\nSur gloova.fr, tes futurs clients trouvent les salons près de chez eux."+END,ht='c'),
  dict(id='dk-sondage-fetes',fmt='image',page=lambda:g_sondage('N',"Sondage","Tu fermes combien de jours [pour les fêtes] ?",["Je ne ferme pas","1 à 3 jours","Une semaine","Plus d'une semaine"]),cap="Tu fermes combien de jours pour les fêtes ? 🎄\n\nRéponds A, B, C ou D en commentaire 👇\n\nAstuce : bloque tes congés dans Gloova, ta page n'affichera aucun créneau."+END,ht='d')]),
 ('2026-12-18',[
  dict(id='reel-relance',fmt='reel',cap="Une cliente pas revue depuis 95 jours ? 👀\n\nGloova te la montre. Tu la relances, elle reprend rendez-vous."+END,ht='b'),
  dict(id='r-ipad-equipe',fmt='image',page=lambda:g_ipad('R',"Équipe","Invite une [collègue].","Elle reçoit un lien et voit son agenda. Tu choisis qui est réservable en ligne.",b64(IPAD+'19-equipe.png')),cap="Invite une collègue 👯‍♀️\n\nElle reçoit un lien pour voir son agenda. Tu choisis qui est réservable en ligne."+END,ht='c'),
  dict(id='c-txt-noel',fmt='image',page=lambda:g_txt('C',"Ce Noël, offre-toi des soirées [sans messages].","Tes clients réservent seuls. Toi, tu profites.",sz=116),cap="Ce Noël, offre-toi des soirées sans messages 🎁\n\nTes clients réservent seuls sur ta page. Toi, tu profites."+END,ht='b')]),
 ('2026-12-20',[
  dict(id='car-reglages',fmt='carousel',ht='c',cap="3 réglages de réservation qui changent tout ⚙️\n\nEnregistre ce post."+END,
   pages=lambda:[c_cover('C',"Réglages","3 réglages qui [changent tout].","Pour une page de réservation à ton rythme."),
     c_slide('C',1,3,"Des créneaux [toutes les 15 min].","Ou 30, ou 1 h : c'est toi qui choisis.",S('20-horaires')),
     c_slide('C',2,3,"Réserver [au plus tard] 2 h avant.","Plus de réservation surprise 10 minutes avant.",S('20-horaires')),
     c_slide('C',3,3,"Un [merci] après le soin.","3 jours après, avec un bouton « Réserver à nouveau ».",S('25-reglages-notifs')),c_end('C')]),
  dict(id='dk-resume',fmt='image',page=lambda:g_tel('N',"Notifications","Chaque matin, ton [résumé du jour].","À 8 h, tu sais combien de rendez-vous t'attendent.",S('25-reglages-notifs')),cap="Chaque matin à 8 h, ton résumé du jour ☕"+END,ht='d'),
  dict(id='r-site-app',fmt='image',page=lambda:g_tel('R',"App iPhone et iPad","Ton salon [dans la poche].","L'app Gloova est gratuite sur l'App Store, avec le même compte que sur le site.",crop_site('09-app-iphone-ipad'),f=FS),cap="Ton salon dans la poche 📱\n\nL'app Gloova est gratuite sur l'App Store."+END,ht='b')]),
 ('2026-12-22',[
  dict(id='r-txt-merci',fmt='image',page=lambda:g_txt('R',"Un merci après le soin.<br>Un [retour] plus vite.","3 jours après son rendez-vous, ta cliente reçoit un message avec un bouton « Réserver à nouveau ».",sz=110),cap="Un merci après le soin, un retour plus vite 💗"+END,ht='d'),
  dict(id='c-ordi-prestations',fmt='image',page=lambda:g_laptop('C',"Sur ordinateur","Tes prestations, [bien rangées].","Par catégorie, avec durée, prix et photo.",b64(D+'3-espace-pro/06-prestations.jpg')),cap="Tes prestations, bien rangées 🗂️"+END,ht='c'),
  dict(id='reel-deplacer',fmt='reel',cap="Déplacer un rendez-vous ? 2 secondes ⏱️\n\nTa cliente est prévenue, ton agenda se met à jour."+END,ht='c')]),
 ('2026-12-27',[
  dict(id='dk-bilan',fmt='image',page=lambda:g_txt('N',"2026, c'est fait.<br>Prête pour [2027] ?","Ouvre tes créneaux de janvier dès maintenant : tes clients réservent pendant les fêtes.",sz=120),cap="2026, c'est fait. Prête pour 2027 ? ✨\n\nOuvre tes créneaux de janvier : tes clients réservent pendant les fêtes."+END,ht='b'),
  dict(id='r-fidelite',fmt='image',page=lambda:g_tel('R',"Fidélité","Tes clientes fidèles, [récompensées].","Des points à chaque visite. Inclus dans Pro+ et Ultra.",S('11-fiche-cliente')),cap="Tes clientes fidèles, récompensées 💝\n\nDes points fidélité à chaque visite (Pro+ et Ultra)."+END,ht='d'),
  dict(id='c-janvier',fmt='image',page=lambda:g_liste('C',"Janvier","Janvier se prépare [maintenant].",["Ouvre tes créneaux","Relance tes clientes","Partage ton lien en bio","Prévois une offre pour les jours calmes"],num=True),cap="Janvier se prépare maintenant 🗓️\n\nEnregistre cette liste."+END,ht='c')]),
 ('2026-12-31',[
  dict(id='c-installe',fmt='image',page=lambda:g_txt('C',"Pas le temps de tout régler ?<br>On installe [ton compte] avec toi.","Envoie-nous un message, on prépare tes prestations et tes horaires.",sz=100),cap="Pas le temps de tout régler ? On installe ton compte avec toi 🤝\n\nEnvoie-nous un message en privé."+END,ht='b'),
  dict(id='dk-bonne-annee',fmt='image',page=lambda:g_txt('N',"Bonne année [2027] ✨","Merci à toutes les pros qui nous font confiance. Que ton agenda soit bien rempli.",sz=150,top=380),cap="Bonne année 2027 ✨\n\nMerci à toutes les pros qui nous font confiance. On te souhaite un agenda bien rempli."+END,ht='d'),
  dict(id='r-demo',fmt='image',page=lambda:g_tel('R',"Mode démo","Essaie Gloova [sans t'inscrire].","Le mode démo te montre l'app avec un salon fictif.",S('00-bienvenue')),cap="Essaie Gloova sans t'inscrire 👀\n\nLe mode démo te montre l'app avec un salon d'exemple."+END,ht='c')]),
]
P=['N','R','C']
def plan():
    out=[]
    for ri,(date,row) in enumerate(ROWS):
        r=-(ri+1)  # rangées au-dessus de la grille actuelle
        for c,e in enumerate(row):
            e=dict(e); e['col']=P[(c+r)%3]; e['date']=date; e['row']=ri+1; e['c']=c
            e['pub_order']=2-c  # dans une rangée, on publie de droite à gauche
            out.append(e)
    return out
async def main(only=None):
    cells=plan()
    for e in cells:
        if e['fmt']!='reel':
            h=(e['page']() if e['fmt']=='image' else e['pages']()[0])
            assert f"background:{COL[e['col']]}" in h, (e['id'],e['col'])
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for e in cells:
            if e['fmt']=='reel' or (only and e['id'] not in only): continue
            pages=[e['page']()] if e['fmt']=='image' else e['pages']()
            for i,h in enumerate(pages):
                await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
                await pg.screenshot(path=f"{O}/{e['id']}{'' if e['fmt']=='image' else '-'+str(i+1)}.jpg",type='jpeg',quality=92)
        await b.close()
    json.dump([{k:v for k,v in e.items() if k not in('page','pages')} for e in cells],open(O+'/plan.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': asyncio.run(main(sys.argv[1:] or None))
