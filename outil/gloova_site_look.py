import asyncio
src=open('/home/claude/visuels-jbkt/outil/gloova_style_c.py').read()
exec(src[:src.index('# 1. Accueil')])
from playwright.async_api import async_playwright
O='/home/claude/visuels-jbkt/images/gloova-plan-c'
H=b64(B+'/site-gloova-C/crop-accueil-hero.jpg'); PS=b64(B+'/site-gloova-C/crop-page-salon-tel.jpg')
laptop=(f'<div style="width:860px;border-radius:22px 22px 0 0;background:{NOIR};padding:16px 16px 0;box-shadow:0 40px 80px rgba(29,31,32,.18)">'
 f'<div style="display:flex;gap:8px;padding:0 0 12px 6px">'+''.join(f'<span style="width:13px;height:13px;border-radius:50%;background:{c}"></span>' for c in ['#FF5F57','#FEBC2E','#28C840'])+'</div>'
 f'<img src="{H}" style="display:block;width:828px;border-radius:6px 6px 0 0"></div>'
 f'<div style="width:960px;height:24px;margin-left:-50px;border-radius:0 0 18px 18px;background:#D9D3CE"></div>')
P=page(f"""<div style="position:absolute;left:80px;right:80px;top:170px">{sur("Nouveau")}{titre(f"Le site Gloova fait {hl('peau neuve')}.",90)}
<p style="margin-top:24px;font:500 28px/1.5 J;color:{GRIS2}">Plus clair pour toi… et pour tes clients&nbsp;: ta page de réservation change de look elle aussi.</p></div>
<div style="position:absolute;left:60px;top:560px">{laptop}</div>
<div style="position:absolute;left:730px;top:640px">{tel(PS,250)}</div>
<div style="position:absolute;left:80px;bottom:60px">{pill("Découvre-le sur gloova.fr")}</div>
<div style="position:absolute;right:60px;bottom:40px">{fictif("Écrans du site, données fictives")}</div>""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.set_content(P); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{O}/site-look.jpg',type='jpeg',quality=92); await b.close()
asyncio.run(main())
