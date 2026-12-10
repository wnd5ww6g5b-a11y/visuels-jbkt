"""Visuel « SMS promo » Gloova, 1080x1350, DA Gloova (rose poudré, Jakarta, logo fleur)."""
import asyncio, base64, os
from playwright.async_api import async_playwright
A = '/home/claude/visuels-jbkt/outil/assets'; OUT = '/home/claude/visuels-jbkt/images/gloova-sms'
os.makedirs(OUT, exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
FONT = ''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (500, 600, 700))
NOIR, ROSE, GRIS = '#1D1F20', '#F3E2E0', '#6D7478'
FN = b64(f'{A}/logos/gloova-fleur-noire.png', 'image/png')

def page(titre, bouton):
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{ROSE};font-family:J,'Noto Color Emoji'}}</style></head><body>
<div style="position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:14px"><img src="{FN}" style="height:54px"><span style="font:700 38px J;letter-spacing:-.02em;color:{NOIR}">Gloova</span></div>
<span style="position:absolute;right:80px;top:78px;font:600 26px J;color:{NOIR};background:#fff;padding:12px 24px;border-radius:999px">Nouveau · SMS promo</span>
<h1 style="position:absolute;left:80px;right:80px;top:190px;font:500 84px/1.02 J;letter-spacing:-.045em;color:{NOIR}">{titre}</h1>
<!-- téléphone -->
<div style="position:absolute;left:230px;top:470px;width:620px;height:1000px;border-radius:84px;background:#0D0F10;padding:16px;box-shadow:0 40px 90px rgba(0,0,0,.18)">
 <div style="width:100%;height:100%;border-radius:70px;background:#F7F7F8;overflow:hidden;position:relative">
  <div style="display:flex;justify-content:space-between;padding:26px 44px 0;font:600 26px J;color:{NOIR}"><span>9:41</span><span>●●● ▮</span></div>
  <div style="text-align:center;margin-top:28px">
   <div style="width:86px;height:86px;border-radius:50%;background:#D9D3D0;margin:0 auto;display:flex;align-items:center;justify-content:center;font:700 34px J;color:#fff">IB</div>
   <div style="margin-top:12px;font:600 26px J;color:{NOIR}">Institut Belle &amp; Zen</div>
   <div style="font:500 20px J;color:{GRIS}">SMS · aujourd'hui 10:12</div>
  </div>
  <div style="margin:38px 34px 0;max-width:470px;background:#E9E9EB;border-radius:34px 34px 34px 10px;padding:26px 30px;font:500 29px/1.38 J;color:{NOIR}">
   Institut Belle &amp; Zen : une place s'est libérée demain à 14h, -15&nbsp;% sur le soin visage. Réservez sur gloova.fr STOP au 3xxxx
  </div>
 </div>
</div>
<div style="position:absolute;left:0;right:0;bottom:60px;text-align:center"><span style="display:inline-flex;align-items:center;gap:12px;height:60px;padding:0 26px;border-radius:999px;background:{NOIR};color:#fff;font:600 22px J">{bouton}</span></div>
<div style="position:absolute;right:80px;bottom:160px;font:500 22px J;color:{GRIS}">Exemple</div>
</body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for nom, t, bt in [('sms-promo', 'Une place libre demain ?<br>Préviens tes clients<br>en 1&nbsp;SMS.', 'Dans ton espace Gloova · SMS promo')]:
            await pg.set_content(page(t, bt)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(80)
            await pg.screenshot(path=f'{OUT}/{nom}.jpg', type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
