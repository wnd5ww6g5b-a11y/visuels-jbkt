"""Carrousel « Gloova devient gratuit » : 3 images 1080x1350 dans la DA Gloova (gloova_post.py)."""
import asyncio, base64, os
from playwright.async_api import async_playwright
A = '/home/claude/visuels-jbkt/outil/assets'; OUT = '/home/claude/visuels-jbkt/images/gloova-gratuit'
os.makedirs(OUT, exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
FONT = ''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (500, 600, 700))
NOIR, CREME, ROSE, GRIS = '#1D1F20', '#F6F2EE', '#F3E2E0', '#6D7478'
FN, FB = b64(f'{A}/logos/gloova-fleur-noire.png', 'image/png'), b64(f'{A}/logos/gloova-fleur-blanche.png', 'image/png')
PHOTO = b64('/tmp/reels/src/cils.jpg', 'image/jpeg')
CHECK = ('<span style="flex:none;width:52px;height:52px;border-radius:50%;background:#F3E2E0;display:flex;align-items:center;justify-content:center">'
         '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#1D1F20" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg></span>')
def head(logo, coul): return (f'<div style="position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:14px"><img src="{logo}" style="height:54px">'
                              f'<span style="font:700 38px J;letter-spacing:-.02em;color:{coul}">Gloova</span></div>')
def page(body, bg): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};font-family:J}}</style></head><body>{body}</body></html>'

I1 = page(f"""<img src="{PHOTO}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 38%,rgba(20,16,15,.72) 62%,rgba(20,16,15,.92) 100%)"></div>
{head(FB, '#fff')}
<div style="position:absolute;left:80px;right:80px;bottom:150px">
 <span style="display:inline-block;font:600 28px J;color:{NOIR};background:{ROSE};padding:12px 26px;border-radius:999px;margin-bottom:30px">Nouveau</span>
 <h1 style="font:500 112px/1.0 J;letter-spacing:-.045em;color:#fff">Gloova devient gratuit.</h1>
 <p style="margin-top:28px;font:500 34px/1.4 J;color:rgba(255,255,255,.88);max-width:860px">Votre page de réservation et votre agenda, sans payer. Sans carte bancaire.</p>
</div>
<div style="position:absolute;left:80px;bottom:72px;font:500 26px J;color:rgba(255,255,255,.75)">Glissez pour voir →</div>""", NOIR)

lignes = ["Votre page de réservation à votre nom", "L'agenda sur iPhone, iPad et ordinateur", "Le rappel par e-mail la veille du rendez-vous", "5 rendez-vous par mois et 10 fiches clientes"]
I2 = page(f"""{head(FN, NOIR)}
<div style="position:absolute;left:80px;right:80px;top:200px">
 <div style="font:600 30px J;color:{GRIS}">Formule Gratuit</div>
 <h1 style="margin-top:18px;font:500 84px/1.02 J;letter-spacing:-.045em;color:{NOIR}">Ce que vous avez, gratuitement</h1>
</div>
<div style="position:absolute;left:80px;right:80px;top:500px;display:flex;flex-direction:column;gap:16px">
 {''.join(f'<div style="display:flex;align-items:center;gap:24px;padding:26px 30px;border-radius:28px;background:#fff">{CHECK}<span style="font:600 32px/1.25 J;color:{NOIR}">{l}</span></div>' for l in lignes)}
</div>
<div style="position:absolute;left:80px;right:80px;bottom:80px;padding:32px 36px;border-radius:28px;background:{ROSE}">
 <p style="font:500 29px/1.42 J;color:{NOIR}"><b style="font-weight:700">Besoin de plus ?</b> Gloova Pro, sans limite et avec rappels SMS, dès 9,99&nbsp;€ TTC par mois. Sans engagement, sans commission.</p>
</div>""", CREME)

etapes = [("Créez votre compte", "Sur gloova.fr ou l'app iPhone."), ("Ajoutez vos prestations", "Durée et prix, en 5 minutes."), ("Partagez votre lien", "Bio Instagram, Google, WhatsApp.")]
I3 = page(f"""{head(FN, NOIR)}
<div style="position:absolute;left:80px;right:80px;top:200px"><h1 style="font:500 96px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Prête en 3 étapes</h1></div>
<div style="position:absolute;left:80px;right:80px;top:380px;display:flex;flex-direction:column;gap:16px">
 {''.join(f'<div style="display:flex;align-items:center;gap:26px;padding:28px 30px;border-radius:28px;background:#fff"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:{NOIR};color:#fff;display:flex;align-items:center;justify-content:center;font:700 26px J">{i}</span><div><div style="font:600 34px J;color:{NOIR}">{t}</div><div style="margin-top:6px;font:500 26px J;color:{GRIS}">{s}</div></div></div>' for i,(t,s) in enumerate(etapes,1))}
</div>
<p style="position:absolute;left:80px;right:80px;top:960px;font:500 29px/1.45 J;color:{NOIR}"><b style="font-weight:700">Bonus :</b> les 14 premiers jours, Gloova Pro complet est offert. Ensuite, vous restez en Gratuit ou vous passez à Pro, comme vous voulez.</p>
<div style="position:absolute;left:80px;bottom:80px;display:inline-flex;align-items:center;gap:18px;height:92px;padding:0 14px 0 38px;border-radius:999px;background:{NOIR};color:#fff;font:600 30px J">Lien en bio · gloova.fr
 <span style="width:64px;height:64px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#1D1F20" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></div>""", ROSE)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, h in enumerate([I1, I2, I3], 1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(80)
            await pg.screenshot(path=f'{OUT}/gratuit-{i}.jpg', type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
