"""Facebook : parrainage entre salons Gloova (17/12/2026, demande de Karim). Faits vérifiés sur gloova.fr/parrainage-gloova :
30&nbsp;SMS + -50&nbsp;% sur un mois quand le salon parrainé a payé 2 mois (60 SMS via App Store), parrainé -10&nbsp;% sur 3 mois,
3 salons = badge Ambassadrice/Ambassadeur/Partenaire + mise en avant annuaire, sans limite. Pas d'argent liquide (récompenses non échangeables)."""
import asyncio, sys
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; O=R+'/images/fb-parrainage-pros'
import os; os.makedirs(O,exist_ok=True); sys.path.insert(0,R+'/outil')
from gloova_style_c import FONT as fonts
import base64
def _b(f): return 'data:image/png;base64,'+base64.b64encode(open(R+'/outil/assets/logos/'+f,'rb').read()).decode()
LB=_b('gloova-fleur-blanche.png'); LN=_b('gloova-fleur-noire.png')
NOIR,ROSEP,FOND,ROSEV,FRAMB,GRIS2='#1D1F20','#F3E2E0','#F6F2EE','#F4B6C2','#A3455B','#5E5A57'
BG={'N':NOIR,'R':ROSEP,'C':FOND}
import re
def H(t,dk): return re.sub(r'\[(.+?)\]',lambda m:(f'<span style="color:{ROSEV}">{m.group(1)}</span>' if dk else f'<span style="background:linear-gradient(transparent 62%,{ROSEV} 62%)">{m.group(1)}</span>'),t)
def tag(t,dk): return f'<div style="display:inline-block;padding:14px 26px;border-radius:999px;background:{ROSEV if dk else NOIR};color:{NOIR if dk else "#fff"};font:700 28px J;letter-spacing:.02em">{t}</div>'
def tuile(big,small,dk):
    return f'<div style="flex:1;padding:40px 34px;border-radius:40px;background:{"#2A2C2E" if dk else "#fff"};box-shadow:{"none" if dk else "0 24px 60px rgba(29,31,32,.10)"}"><div style="font:700 84px/1 J;letter-spacing:-.04em">{big}</div><div style="margin-top:16px;font:500 32px/1.3 J;color:{"rgba(255,255,255,.72)" if dk else GRIS2}">{small}</div></div>'
def page(bg,top,titre,corps,bas=''):
    dk=bg=='N'; c='#fff' if dk else NOIR; c2='rgba(255,255,255,.72)' if dk else GRIS2
    return f"""<html><head><style>{fonts}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{BG[bg]};font-family:J;color:{c};position:relative;overflow:hidden}}</style></head><body>
<div style="position:absolute;left:90px;top:96px">{tag(top,dk)}</div>
<div style="position:absolute;left:90px;right:90px;top:220px"><div style="font:500 96px/1.03 J;letter-spacing:-.045em">{H(titre,dk)}</div></div>
<div style="position:absolute;left:90px;right:90px;top:600px">{corps}</div>
<div style="position:absolute;left:90px;bottom:96px;font:500 28px/1.4 J;color:{c2};max-width:500px">{bas}</div>
<div style="position:absolute;right:90px;bottom:90px;display:flex;flex-direction:column;align-items:flex-end;gap:12px">
 <div style="display:flex;align-items:center;gap:14px"><img src="{LB if dk else LN}" style="height:58px"><span style="font:800 50px J;letter-spacing:-.03em;color:{c}">Gloova</span></div>
 <div style="font:600 30px J;color:{c2}">gloova.fr/parrainage-gloova</div>
</div></body></html>"""
def ligne(n,t,dk): return f'<div style="display:flex;gap:28px;align-items:flex-start;margin-bottom:34px"><div style="flex:none;width:72px;height:72px;border-radius:50%;background:{ROSEV if dk else NOIR};color:{NOIR if dk else "#fff"};display:flex;align-items:center;justify-content:center;font:800 32px J">{n}</div><div style="font:500 40px/1.3 J;padding-top:8px">{t}</div></div>'
V={
 '1-tu-gagnes':page('N','Parrainage Gloova',"Fais venir une autre pro. [Choisis ta récompense.]",
   f'<div style="display:flex;flex-direction:column;gap:16px">'
   f'<div style="padding:24px 34px;border-radius:30px;background:#2A2C2E"><div style="font:700 46px J">30&nbsp;SMS + -50&nbsp;% sur un mois</div><div style="margin-top:8px;font:500 30px J;color:rgba(255,255,255,.72)">quand son salon a payé 2 mois</div></div>'
   f'<div style="padding:24px 34px;border-radius:30px;background:#2A2C2E"><div style="font:700 46px J"><span style="color:{ROSEV}">ou</span> 10&nbsp;% de son abonnement</div><div style="margin-top:8px;font:500 30px J;color:rgba(255,255,255,.72)">versés pendant 12 mois</div></div>'
   f'<div style="padding:24px 34px;border-radius:30px;background:#2A2C2E"><div style="font:700 46px J"><span style="color:{ROSEV}">ou</span> une prime de 10&nbsp;€</div><div style="margin-top:8px;font:500 30px J;color:rgba(255,255,255,.72)">dès que son salon a payé 3 mois</div></div>'
   f'</div>',
   "Une seule récompense par salon parrainé."),
 '2-sans-limite':page('R','Sans limite',"Chaque salon parrainé = [une récompense].",
   f'<div style="display:flex;gap:28px">{tuile("1 salon","1 récompense au choix",False)}{tuile("3 salons","badge ★ et mise en avant",False)}</div>',
   "Badge Ambassadrice, Ambassadeur ou Partenaire Gloova sur ta page et dans l'annuaire de ta ville."),
 '3-elle-aussi':page('C','Pour ta collègue',"Elle aussi y gagne : [-10&nbsp;%] sur ses 3 premiers mois.",
   f'<div style="font:500 42px/1.4 J;color:{GRIS2}">Une prothésiste, une esthéticienne, un coiffeur, un barbier ou un pro à domicile qui cherche une app de réservation ? Envoie-lui ton lien.</div>',
   "Avec un abonnement par carte."),
 '4-comment':page('N','En 3 étapes',"Parrainer, c'est [simple].",
   ligne(1,"Ton lien est dans ton tableau de bord, rubrique Parrainage.",True)+ligne(2,"Tu l'envoies à un ou une pro qui cherche un agenda.",True)+ligne(3,"Dès que son salon a payé 2 mois : 30&nbsp;SMS et un mois à -50&nbsp;%. Ou, si tu préfères, de l’argent.",True),""),
 '5-etre-paye':page('R','Tu préfères être payé ?',"Choisis [l’argent].",
   ligne(1,"10&nbsp;% de son abonnement, chaque mois tant qu’il paie (12 mois max).",False)+ligne(2,"Ou 10&nbsp;€ dès qu’il a payé 3 mois.",False)
   +f'<div style="margin-top:14px;font:500 34px/1.4 J;color:{GRIS2}">Pour ça, tu dois être abonné. Tu choisis ta formule avant son premier paiement.</div>',
   "Une seule récompense par salon parrainé."),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,h in V.items():
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=93)
        await b.close()
asyncio.run(main())
