"""Story Instagram : parrainage entre pros (17/12/2026), même DA que le carrousel."""
import asyncio, sys, base64
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; sys.path.insert(0,R+'/outil')
from gloova_style_c import FONT as fonts
LB='data:image/png;base64,'+base64.b64encode(open(R+'/outil/assets/logos/gloova-fleur-blanche.png','rb').read()).decode()
NOIR,ROSEV='#1D1F20','#F4B6C2'
def bloc(t,s,ou=False):
    o=f'<span style="color:{ROSEV}">ou</span> ' if ou else ''
    return f'<div style="padding:28px 40px;border-radius:34px;background:#2A2C2E"><div style="font:700 54px J">{o}{t}</div><div style="margin-top:10px;font:500 34px J;color:rgba(255,255,255,.72)">{s}</div></div>'
H=f"""<html><head><style>{fonts}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:{NOIR};font-family:J;color:#fff;position:relative;overflow:hidden}}</style></head><body>
<div style="position:absolute;left:90px;top:250px;display:flex;align-items:center;gap:14px"><img src="{LB}" style="height:56px"><span style="font:800 44px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;top:380px"><div style="display:inline-block;padding:16px 30px;border-radius:999px;background:{ROSEV};color:{NOIR};font:700 32px J">Nouveau sur le feed · Parrainage</div></div>
<div style="position:absolute;left:90px;right:90px;top:500px;font:500 116px/1.02 J;letter-spacing:-.05em">Fais venir une autre pro. <span style="color:{ROSEV}">Choisis ta récompense.</span></div>
<div style="position:absolute;left:90px;right:90px;top:930px;display:flex;flex-direction:column;gap:20px">
{bloc("30&nbsp;SMS + -50&nbsp;% sur un mois","quand son salon a payé 2 mois")}
{bloc("10&nbsp;% de son abonnement","chaque mois tant qu’il paie (12 mois max)",True)}
{bloc("une prime de 10&nbsp;€","dès que son salon a payé 3 mois",True)}
</div>
<div style="position:absolute;left:90px;right:90px;bottom:250px;font:600 32px/1.4 J;color:rgba(255,255,255,.72)">Une seule récompense par salon parrainé<br>gloova.fr/parrainage-gloova</div>
</body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(H); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
        await pg.screenshot(path=R+'/images/fb-parrainage-pros/story-parrainage.jpg',type='jpeg',quality=92); await b.close()
asyncio.run(main())
