"""Posts question Gloova (janvier 2027) : même DA que la suite du feed, même couleur que la case remplacée."""
import asyncio, os, json, sys
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-questions'
Q=[
 dict(id='q-annule-1h',rep='n17-liste-attente',col='R',page=lambda c:g_sondage(c,"Question","Une cliente annule [1 h avant]. Tu fais&nbsp;quoi&nbsp;?",["Je laisse passer","Je garde l'acompte","Je propose un autre créneau","Je préviens une autre cliente"]),
  cap="Prothésiste ongulaire, esthéticienne : une cliente annule 1 h avant, tu fais quoi ?\n\nRéponds A, B, C ou D en commentaire 👇 On lit tout.",ht="#prothesisteongulaire #estheticienne #onglerie #institutdebeaute #prosdelabeaute",pin="Et toi, ça t'arrive souvent ?"),
 dict(id='q-resolution-2027',rep='n17-avant-apres',col='N',page=lambda c:g_sondage(c,"Question","Ta résolution pro pour [2027]&nbsp;?",["Augmenter mes prix","Moins de lapins","Plus de soirées libres","Me former à une technique"]),
  cap="Résolution 2027 pour les pros de la beauté : c'est laquelle, la tienne ?\n\nRéponds A, B, C ou D en commentaire 👇",ht="#prothesisteongulaire #estheticienne #coiffeuse #prosdelabeaute #onglerie",pin="Une autre résolution ? Écris-la ici 👇"),
 dict(id='q-retard',rep='fs-r-ipad-equipe',col='R',page=lambda c:g_sondage(c,"Question","Une cliente en retard : tu attends [combien de temps]&nbsp;?",["5 minutes","10 minutes","15 minutes","Je décale direct"]),
  cap="Cliente en retard en institut ou en onglerie : tu attends combien de temps ?\n\nRéponds A, B, C ou D en commentaire 👇",ht="#prothesisteongulaire #estheticienne #institutdebeaute #onglerie #prosdelabeaute",pin="Tu le préviens avant, ou le jour même ?"),
 dict(id='q-pire-message',rep='n17-export',col='C',page=lambda c:g_txt(c,"Le pire message reçu [d'une cliente]&nbsp;?","Raconte en commentaire. On lit tout 👀",sz=120,top=360,sur_="Question",foot="Réponds en commentaire 👇"),
  cap="Prothésiste, esthéticienne, coiffeuse : le pire message reçu d'une cliente, c'était quoi ?\n\nRaconte en commentaire, on lit tout 👀",ht="#prothesisteongulaire #estheticienne #coiffeuse #onglerie #prosdelabeaute",pin="Le nôtre : « T'as une place dans 10 min ? » 😅"),
 dict(id='q-acompte',rep='fs-r-promo',col='R',page=lambda c:g_sondage(c,"Question","Tu prends un [acompte]&nbsp;?",["Oui, pour tout","Seulement les nouvelles clientes","Non, jamais","J'hésite"]),
  cap="Acompte en onglerie et en institut : tu en prends un ?\n\nRéponds A, B, C ou D en commentaire 👇",ht="#prothesisteongulaire #estheticienne #acompte #onglerie #prosdelabeaute",pin="Si tu hésites, dis-nous pourquoi 👇"),
 dict(id='q-dimanche',rep='fs-c-site-ville',col='C',page=lambda c:g_sondage(c,"Question","Tu travailles [le dimanche]&nbsp;?",["Jamais","Parfois","Tous les dimanches","Seulement avant les fêtes"]),
  cap="Travailler le dimanche quand on est pro de la beauté : tu le fais ?\n\nRéponds A, B, C ou D en commentaire 👇",ht="#prothesisteongulaire #estheticienne #coiffeuse #onglerie #prosdelabeaute",pin="Et tes clientes, elles le demandent ?"),
 dict(id='q-installation',rep='fs-r-fidelite',col='R',page=lambda c:g_txt(c,"Ce que tu aurais aimé savoir [en t'installant]&nbsp;?","Ton conseil peut aider une pro qui débute. Écris-le en commentaire.",sz=104,top=340,sur_="Question",foot="Réponds en commentaire 👇"),
  cap="S'installer à son compte en onglerie ou en institut : ce que tu aurais aimé savoir avant ?\n\nTon conseil peut aider une pro qui débute. Écris-le en commentaire 👇",ht="#prothesisteongulaire #estheticienne #autoentrepreneur #onglerie #prosdelabeaute",pin="Tu t'es installée en quelle année ?"),
 dict(id='q-reservation',rep='fs-r-site-app',col='R',page=lambda c:g_sondage(c,"Question","Tes clientes réservent [comment]&nbsp;?",["Par message","Par téléphone","En ligne","Directement au salon"]),
  cap="Prise de rendez-vous en onglerie et en institut : tes clientes réservent comment ?\n\nRéponds A, B, C ou D en commentaire 👇",ht="#prothesisteongulaire #estheticienne #onglerie #institutdebeaute #prosdelabeaute",pin="Et toi, tu préfères quoi ?"),
 dict(id='q-prestation',rep='fs-c-ordi-prestations',col='C',page=lambda c:g_sondage(c,"Question","Ta prestation la plus demandée [en janvier]&nbsp;?",["Pose complète","Remplissage","Semi-permanent","Nail art"]),
  cap="Onglerie : ta prestation la plus demandée en janvier ?\n\nRéponds A, B, C ou D en commentaire 👇",ht="#prothesisteongulaire #onglerie #nailart #semipermanent #prosdelabeaute",pin="Pas dans la liste ? Dis-nous laquelle 👇"),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for q in Q:
            h=q['page'](q['col']); assert f"background:{COL[q['col']]}" in h
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f"{O}/{q['id']}.jpg",type='jpeg',quality=92)
        await b.close()
    json.dump([{k:v for k,v in q.items() if k!='page'} for q in Q],open(O+'/plan.json','w'),ensure_ascii=False,indent=1)
asyncio.run(main())
