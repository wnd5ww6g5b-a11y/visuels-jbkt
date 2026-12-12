"""Stories du concours Gloova dans la nouvelle DA (9:16)."""
import asyncio, os
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/concours/gloova-2026/nouvelle-da'; os.makedirs(O,exist_ok=True)
def story(bg,sur_,t,p,zone='',big=False):
    dk=bg=='N'; c='#fff' if dk else NOIR
    z=f'<div style="position:absolute;left:140px;right:140px;top:1180px;height:300px;border:3px dashed {"rgba(255,255,255,.35)" if dk else "#C9B9B5"};border-radius:36px;display:flex;align-items:center;justify-content:center;font:600 30px J;color:{"rgba(255,255,255,.55)" if dk else GRIS2}">{zone}</div>' if zone else ''
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>
<div style="position:absolute;left:90px;top:230px;display:flex;align-items:center;gap:14px"><img src="{FB if dk else FN}" style="height:52px"><span style="font:800 40px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;right:90px;top:{420 if not big else 500}px">{surx(sur_,dk)}<div style="margin-top:26px;font:500 {150 if big else 116}px/1.0 J;letter-spacing:-.05em">{H(t,dk)}</div>{para(p,dk,38)}</div>
{z}<div style="position:absolute;left:90px;bottom:300px;font:600 28px J;color:{"rgba(255,255,255,.6)" if dk else GRIS2}">Règlement : gloova.fr/concours · Ni organisé ni sponsorisé par Instagram ou Meta</div></body></html>"""
ST0={
 'story-1213-recommente':story('R',"Jeu concours","Le concours [continue] !","Notre page a fait peau neuve. Tu avais déjà participé ? Recommente sous le nouveau post pour que ta participation compte.","Ici : partage le post du concours"),
 'story-1213-lots':story('C',"4 lots à gagner","1 an de Gloova Ultra [+ 100 €].","Et 6 mois, 3 mois, 1 mois de Pro+ pour les suivantes.<br>Bon d'achat de 100 € chez un fournisseur pro de la beauté.","Ici : partage le post du concours"),
 'story-1214-3-jours':story('N',"Jeu concours","Plus que [3 jours].","Abonne-toi, aime le post, dis-nous ta prestation la plus demandée et identifie une consœur pro.","Ici : sticker compte à rebours (17/12 23 h 59)",big=True),
 'story-1215-chance':story('R',"Une chance en plus","Partage ta [page de réservation].","Crée ton compte gratuit sur gloova.fr, partage ta page en story et mentionne @gloova_beauty.","Ici : sticker lien gloova.fr"),
 'story-1216-demain':story('C',"Jeu concours","Demain, [c'est fini].","Clôture le 17 décembre à 23 h 59. Il n'est pas trop tard pour participer.","Ici : partage le post du concours",big=True),
 'story-1217-dernier-jour':story('N',"Dernier jour","Clôture ce soir à [23 h 59].","Tirage au sort demain, en story. Bonne chance à toutes !","Ici : sticker compte à rebours",big=True),
 'story-1218-resultats':story('R',"Résultats","Les gagnantes [sont…]","Tirage au sort filmé en story. On contacte les gagnantes en message privé depuis @gloova_beauty uniquement.","Ici : la vidéo du tirage"),
}
ST={}
for k,v in ST0.items(): ST[k]=v
import re
for k,v in list(ST0.items()): ST[k+'-auto']=re.sub(r'<div style="position:absolute;left:140px;right:140px;top:1180px.*?</div>','',v,flags=re.S)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for n,h in ST.items():
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
