"""Carrousel « Gloova devient gratuit » : 3 images 1080x1350 dans la DA Gloova (gloova_post.py)."""
import asyncio, base64, os
from playwright.async_api import async_playwright
A = '/home/claude/visuels-jbkt/outil/assets'; OUT = '/home/claude/visuels-jbkt/images/gloova-installation'
os.makedirs(OUT, exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
FONT = ''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (500, 600, 700))
NOIR, CREME, ROSE, GRIS = '#1D1F20', '#F6F2EE', '#F3E2E0', '#6D7478'
FN, FB = b64(f'{A}/logos/gloova-fleur-noire.png', 'image/png'), b64(f'{A}/logos/gloova-fleur-blanche.png', 'image/png')
PHOTO = b64('/home/claude/visuels-jbkt/banque/photos-unsplash/mains-bague.jpg', 'image/jpeg')
CHECK = ('<span style="flex:none;width:52px;height:52px;border-radius:50%;background:#F3E2E0;display:flex;align-items:center;justify-content:center">'
         '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#1D1F20" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg></span>')
def head(logo, coul): return (f'<div style="position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:14px"><img src="{logo}" style="height:54px">'
                              f'<span style="font:700 38px J;letter-spacing:-.02em;color:{coul}">Gloova</span></div>')
def page(body, bg): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};font-family:J}}</style></head><body>{body}</body></html>'

def couv(etiq, titre, sous, bas):
    return page(f"""<img src="{PHOTO}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 36%,rgba(20,16,15,.74) 60%,rgba(20,16,15,.93) 100%)"></div>
{head(FB, '#fff')}
<div style="position:absolute;left:80px;right:80px;bottom:150px">
 <span style="display:inline-block;font:600 28px J;color:{NOIR};background:{ROSE};padding:12px 26px;border-radius:999px;margin-bottom:30px">{etiq}</span>
 <h1 style="font:500 108px/1.0 J;letter-spacing:-.045em;color:#fff">{titre}</h1>
 <p style="margin-top:28px;font:500 34px/1.4 J;color:rgba(255,255,255,.88);max-width:880px">{sous}</p>
</div>
<div style="position:absolute;left:80px;bottom:72px;font:500 26px J;color:rgba(255,255,255,.75)">{bas}</div>""", NOIR)

I1 = couv("On s'occupe de tout", "Ton compte Gloova, déjà prêt.", "Tu n'as rien à installer : on le fait à ta place.", "Glisse pour voir →")
etapes = [("Tu nous envoies le lien", "Ta fiche Google, ton Instagram ou ta page actuelle."), ("On importe tes prestations", "On prépare tout à ta place."), ("Tu reçois ton compte prêt", "Ta page de réservation est en ligne.")]
I2 = page(f"""{head(FN, NOIR)}
<div style="position:absolute;left:80px;right:80px;top:200px"><div style="font:600 30px J;color:{GRIS}">Installation offerte</div>
<h1 style="margin-top:18px;font:500 92px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Comment ça marche</h1></div>
<div style="position:absolute;left:80px;right:80px;top:470px;display:flex;flex-direction:column;gap:16px">
 {''.join(f'<div style="display:flex;align-items:center;gap:26px;padding:30px;border-radius:28px;background:#fff"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:{NOIR};color:#fff;display:flex;align-items:center;justify-content:center;font:700 26px J">{i}</span><div><div style="font:600 34px J;color:{NOIR}">{t}</div><div style="margin-top:6px;font:500 26px J;color:{GRIS}">{s}</div></div></div>' for i,(t,s) in enumerate(etapes,1))}
</div>
<p style="position:absolute;left:80px;right:80px;bottom:90px;font:500 30px/1.45 J;color:{NOIR}">Tu vérifies, tu ajustes si besoin, et tu partages ton lien.</p>""", CREME)
I3 = page(f"""{head(FN, NOIR)}
<div style="position:absolute;left:80px;right:80px;top:300px">
 <h1 style="font:500 104px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Écris GRATUIT en commentaire.</h1>
 <p style="margin-top:40px;font:500 36px/1.45 J;color:{NOIR};max-width:880px">Julien crée ta page avec toi en 10 minutes.</p>
 <p style="margin-top:28px;font:500 30px/1.45 J;color:{GRIS};max-width:880px">Gratuit pour commencer. Les 14 premiers jours, Gloova Pro complet est offert, sans carte bancaire.</p>
</div>
<div style="position:absolute;left:80px;bottom:80px;display:inline-flex;align-items:center;height:92px;padding:0 40px;border-radius:999px;background:{NOIR};color:#fff;font:600 30px J">gloova.fr</div>""", ROSE)
IFB = couv("On s'occupe de tout", "Votre compte Gloova, déjà prêt.", "Vous n'avez rien à installer : on le fait à votre place.", "gloova.fr")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, h in [('1',I1),('2',I2),('3',I3),('fb',IFB)]:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(80)
            await pg.screenshot(path=f'{OUT}/installation-{i}.jpg', type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
