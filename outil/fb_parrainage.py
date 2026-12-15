"""Visuel Facebook « Nouveau sur Gloova : parrainage » (15/12, pour la vague des groupes)."""
import asyncio, base64, sys
sys.path.insert(0,'/home/claude/visuels-jbkt/outil')
from gloova_style_c import FONT
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(R+'/outil/assets/logos/'+f,'rb').read()).decode()
FW=b('gloova-fleur-blanche.png')
NOIR,ROSEV,ROSEP='#1D1F20','#F4B6C2','#F3E2E0'
def page(w,h,ts,top):
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;background:{NOIR};font-family:J;color:#fff;position:relative;overflow:hidden}}</style></head><body>
<div style="position:absolute;left:90px;top:90px;display:flex;align-items:center;gap:20px"><img src="{FW}" style="height:84px"><span style="font:800 66px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;right:90px;top:{top}px">
<div style="display:inline-block;padding:16px 34px;border-radius:999px;background:{ROSEV};color:{NOIR};font:800 38px J">Nouveau sur Gloova</div>
<div style="margin-top:44px;font:600 {ts}px/1.05 J;letter-spacing:-.045em">Ta cliente parraine une amie,<br><span style="color:{ROSEV}">les deux gagnent une remise.</span></div>
</div>
<div style="position:absolute;left:90px;bottom:84px;font:600 36px J;color:rgba(255,255,255,.7)">gloova.fr</div>
<div style="position:absolute;right:90px;bottom:70px;display:flex;gap:18px">
<div style="width:84px;height:84px;border-radius:50%;background:{ROSEP};display:flex;align-items:center;justify-content:center;font-size:44px">💗</div>
<div style="width:84px;height:84px;border-radius:50%;background:{ROSEV};display:flex;align-items:center;justify-content:center;font-size:44px">🎁</div></div>
</body></html>"""
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page()
        for n,w,h,ts,top in [('carre',1080,1080,104,330),('portrait',1080,1350,112,420)]:
            await pg.set_viewport_size({'width':w,'height':h}); await pg.set_content(page(w,h,ts,top))
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{R}/images/groupe-fb-promo/parrainage-{n}.jpg',type='jpeg',quality=93)
        await br.close()
asyncio.run(main())
