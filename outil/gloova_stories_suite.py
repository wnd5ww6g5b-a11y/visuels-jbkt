"""Stories Instagram Gloova (nouvelle DA) pour la suite du feed, 14/12 → 31/12."""
import asyncio, os, re, json
src=open('/home/claude/visuels-jbkt/outil/gloova_concours_stories.py').read()
exec(src.split('ST0={')[0])
O='/home/claude/visuels-jbkt/images/gloova-stories-suite'; os.makedirs(O,exist_ok=True)
def story2(bg,sur_,t,p,zone='',big=False):
    h=story(bg,sur_,t,p,zone,big)
    return h.replace('Règlement : gloova.fr/concours · Ni organisé ni sponsorisé par Instagram ou Meta','gloova.fr · lien en bio')
def newpost(bg,img,label):
    dk=bg=='N'; c='#fff' if dk else NOIR
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>
<div style="position:absolute;left:90px;top:230px;display:flex;align-items:center;gap:14px"><img src="{FB if dk else FN}" style="height:52px"><span style="font:800 40px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;right:90px;top:360px">{surx("Nouveau sur le feed",dk)}<div style="margin-top:20px;font:500 84px/1.02 J;letter-spacing:-.045em">{H(label,dk)}</div></div>
<img src="{b64(img)}" style="position:absolute;left:180px;top:700px;width:720px;border-radius:28px;box-shadow:0 30px 80px rgba(0,0,0,.25)">
<div style="position:absolute;left:0;right:0;top:1640px;text-align:center"><span style="display:inline-block;padding:22px 46px;border-radius:999px;background:{'#fff' if dk else NOIR};color:{NOIR if dk else '#fff'};font:700 36px J">Va voir le post 👆</span></div></body></html>"""
S='/home/claude/visuels-jbkt/images/gloova-suite/'
L=[
 ('2026-12-14T18:30','sondage-papier-appli',story2('C',"Sondage","Agenda papier ou [appli] ?","Dis-nous comment tu gères tes rendez-vous aujourd'hui.","Ici : sticker sondage (Papier / Appli)")),
 ('2026-12-15T18:30','astuce-lien-story',story2('N',"Astuce","Ton lien de réservation [en story].","Une fois par semaine, partage ton lien en story avec tes créneaux libres. Tes clientes réservent directement.","Ici : sticker lien vers ta page")),
 ('2026-12-16T19:45','nouveau-1612',newpost('R',S+'r-promo.jpg',"Une offre pour tes [jours calmes] ?")),
 ('2026-12-17T18:30','question-excuse',story2('C',"Astuce","Fini les [excuses] de dernière minute.","Avec l'acompte en ligne (Pro+ et Ultra), un rendez-vous manqué ne te coûte plus rien.","")),
 ('2026-12-18T19:45','nouveau-1812',newpost('N',S+'c-txt-noel.jpg',"Des soirées [sans messages] ce Noël")),
 ('2026-12-19T18:30','curseur-fermeture',story2('R',"Astuce de Noël","Tes fermetures, [dans ton agenda].","Pose tes jours de fermeture : tes clientes réservent avant ou après, jamais pendant.","")),
 ('2026-12-20T19:45','nouveau-2012',newpost('C',S+'car-reglages-1.jpg',"3 réglages qui [changent tout]")),
 ('2026-12-21T18:30','astuce-cartes-cadeaux',story2('N',"Astuce de dernière minute","Les cartes cadeaux, [jusqu'au 24].","Rappelle-le à tes clientes en story : une carte cadeau, c'est le cadeau parfait de dernière minute.","")),
 ('2026-12-22T19:45','nouveau-2212',newpost('R',S+'r-txt-merci.jpg',"Un merci après le soin, [un retour plus vite]")),
 ('2026-12-24T12:00','joyeux-noel',story2('C',"Joyeux Noël","Belles fêtes [à toutes] 🎄","Merci aux pros de la beauté qui nous font confiance. Repose-toi, ta page de réservation reste ouverte.","",big=True)),
 ('2026-12-27T19:45','nouveau-2712',newpost('N',S+'dk-bilan.jpg',"Prête pour [2027] ?")),
 ('2026-12-29T18:30','question-objectif',story2('R',"En 2027","Moins de messages, [plus de rendez-vous].","Ton lien de réservation travaille pendant que tu prends soin de tes clientes.","")),
 ('2026-12-31T19:45','nouveau-3112',newpost('C',S+'dk-bonne-annee.jpg',"Bonne année [2027] ✨")),
]
ST={}
for t,n,h in L:
    ST[n]=h; ST[n+'-auto']=re.sub(r'<div style="position:absolute;left:140px;right:140px;top:1180px.*?</div>','',h,flags=re.S)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for n,h in ST.items():
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
    json.dump([dict(t=t,n=n) for t,n,_ in L],open(O+'/plan.json','w'))
asyncio.run(main())
