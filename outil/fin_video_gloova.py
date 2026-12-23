"""Carte de fin Gloova (DA actuelle) pour les vidéos : 1080x1920, fond noir, fleur + Gloova, accroche, gloova.fr."""
import asyncio, sys, base64
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; sys.path.insert(0,R+'/outil')
from gloova_style_c import FONT as fonts
LB='data:image/png;base64,'+base64.b64encode(open(R+'/outil/assets/logos/gloova-fleur-blanche.png','rb').read()).decode()
NOIR,ROSEV='#1D1F20','#F4B6C2'
H=f"""<html><head><style>{fonts}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:{NOIR};font-family:J;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}</style></head><body>
<img src="{LB}" style="height:150px">
<div style="margin-top:34px;font:800 150px J;letter-spacing:-.05em">Gloova</div>
<div style="margin-top:40px;font:500 64px/1.15 J;letter-spacing:-.03em;max-width:860px">Plus de rendez-vous, <span style="color:{ROSEV}">moins de messages.</span></div>
<div style="margin-top:80px;padding:30px 56px;border-radius:999px;background:#fff;color:{NOIR};font:700 46px J">Gratuit pour commencer</div>
<div style="margin-top:34px;font:500 40px/1.3 J;color:rgba(255,255,255,.8)">Puis Pro à <b style="color:#fff;font-weight:800">9,99 €</b>/mois<br>sans commission sur tes rendez-vous</div>
<div style="margin-top:56px;font:600 50px J;color:rgba(255,255,255,.85)">gloova.fr</div>
</body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(H); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
        await pg.screenshot(path='/home/claude/fin/fin-gloova.png'); await b.close()
asyncio.run(main())
