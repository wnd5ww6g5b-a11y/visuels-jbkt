"""Carrousel « Tout ce que Gloova fait pour toi » : 7 images 1080x1350, DA Gloova."""
import asyncio, base64, os
from playwright.async_api import async_playwright
A = '/home/claude/visuels-jbkt/outil/assets'; OUT = '/home/claude/visuels-jbkt/images/gloova-tout'
os.makedirs(OUT, exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
FONT = ''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (500, 600, 700))
NOIR, CREME, ROSE, GRIS = '#1D1F20', '#F6F2EE', '#F3E2E0', '#6D7478'
FN, FB = b64(f'{A}/logos/gloova-fleur-noire.png', 'image/png'), b64(f'{A}/logos/gloova-fleur-blanche.png', 'image/png')
PHOTO = b64('/home/claude/visuels-jbkt/banque/photos-unsplash/ongles-rose.jpg', 'image/jpeg')
EMO = "'Noto Color Emoji'"
def head(logo, coul, n): return (f'<div style="position:absolute;left:80px;right:80px;top:72px;display:flex;align-items:center;justify-content:space-between">'
    f'<div style="display:flex;align-items:center;gap:14px"><img src="{logo}" style="height:54px"><span style="font:700 38px J;letter-spacing:-.02em;color:{coul}">Gloova</span></div>'
    f'<span style="font:600 26px J;color:{coul};opacity:.6">{n}/7</span></div>')
def page(body, bg): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};font-family:J}}</style></head><body>{body}</body></html>'
def items(pts, card='#fff', txt=NOIR):
    return ''.join(f'<div style="display:flex;align-items:center;gap:26px;padding:40px 38px;border-radius:30px;background:{card}">'
                   f'<span style="flex:none;width:14px;height:14px;border-radius:50%;background:{txt}"></span>'
                   f'<div style="font:500 38px/1.35 J;color:{txt}">{t}</div></div>' for t in pts)
def slide(n, emoji, titre, pts, bg, card='#fff', pied=''):
    return page(f"""{head(FN, NOIR, n)}
<div style="position:absolute;left:80px;right:80px;top:210px">
 <div style="font:96px {EMO}">{emoji}</div>
 <h1 style="margin-top:22px;font:500 112px/1.0 J;letter-spacing:-.045em;color:{NOIR}">{titre}</h1></div>
<div style="position:absolute;left:80px;right:80px;top:600px;display:flex;flex-direction:column;gap:20px">{items(pts, card)}</div>
<div style="position:absolute;left:80px;right:80px;bottom:80px;display:flex;justify-content:space-between;font:600 28px J;color:{GRIS}"><span>gloova.fr</span><span>Glisse →</span></div>""", bg)

S1 = page(f"""<img src="{PHOTO}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 18%,rgba(0,0,0,0) 30%,rgba(20,16,15,.75) 50%,rgba(20,16,15,.95) 72%)"></div>
{head(FB, '#fff', 1)}
<div style="position:absolute;left:80px;right:80px;bottom:110px">
 <span style="display:inline-block;font:600 28px J;color:{NOIR};background:{ROSE};padding:12px 26px;border-radius:999px">Tout ce que Gloova fait pour toi</span>
 <h1 style="margin-top:28px;font:500 104px/1.0 J;letter-spacing:-.045em;color:#fff">Réservation <span style="font-family:{EMO}">📅</span></h1>
 <div style="margin-top:36px;display:flex;flex-direction:column;gap:14px">{items([
   "Ta page de réservation 24&nbsp;h/24 : prestations, prix, durées, photos, horaires",
   "Le lien s'ouvre depuis ta bio Insta : tes clients réservent sans quitter l'appli",
   "Liste d'attente et question allergies à la réservation"], 'rgba(255,255,255,.12)', '#fff')}</div>
 <div style="margin-top:30px;font:500 26px J;color:rgba(255,255,255,.75)">Glisse pour tout voir →</div>
</div>""", NOIR)
S2 = slide(2, '📱', 'Agenda et clients', ["L'app sur iPhone et iPad, et un accès sur ordinateur",
     "Fiches clients complètes, import de ton fichier (Excel, CSV ou contacts)",
     "Un agenda par personne pour ton équipe (Ultra)"], CREME)
S3 = slide(3, '⏰', "Moins d'absences", ["Rappels par e-mail inclus", "Rappels SMS la veille en option",
     "Acompte et paiement en ligne à la réservation (Pro+ et Ultra)"], ROSE)
S4 = slide(4, '💛', 'Fidéliser', ["E-mail « Réserver à nouveau » après le rendez&#8209;vous", "Demandes d'avis à tes clients",
     "Carte de fidélité et parrainage entre clients"], CREME)
S5 = slide(5, '🎁', 'Vendre plus', ["Cartes cadeaux en ligne, validité au choix",
     "Codes promo et SMS promo <b style='font-weight:700'>(nouveau)</b> aux clients qui l'ont accepté",
     "Boutique en click &amp; collect <b style='font-weight:700'>(nouveau)</b>"], ROSE)
S6 = slide(6, '✨', 'Visibilité', ["Ta fiche dans l'annuaire des salons Gloova : gloova.fr/salons",
     "Ta page de réservation à ton nom, à partager partout"], CREME)
prix = [("Gratuit", "pour commencer"), ("Pro", "9,99 €"), ("Pro+", "13,99 €"), ("Ultra", "15,99 €")]
S7 = page(f"""{head(FB, '#fff', 7)}
<div style="position:absolute;left:80px;right:80px;top:210px">
 <div style="font:80px {EMO}">💶</div>
 <h1 style="margin-top:22px;font:500 96px/1.0 J;letter-spacing:-.045em;color:#fff">Prix</h1></div>
<div style="position:absolute;left:80px;right:80px;top:540px;display:grid;grid-template-columns:1fr 1fr;gap:16px">
 {''.join(f'<div style="padding:30px 34px;border-radius:28px;background:{ROSE if i==0 else "#fff"}"><div style="font:600 30px J;color:{GRIS}">{a}</div><div style="margin-top:8px;font:600 46px J;letter-spacing:-.02em;color:{NOIR}">{b}</div></div>' for i,(a,b) in enumerate(prix))}
</div>
<p style="position:absolute;left:80px;right:80px;top:910px;font:500 28px J;color:rgba(255,255,255,.7)">Prix TTC par mois.</p>
<p style="position:absolute;left:80px;right:80px;top:990px;font:500 34px/1.45 J;color:#fff">Sans engagement, sans commission sur tes rendez&#8209;vous. Essai gratuit sans carte bancaire.</p>
<div style="position:absolute;left:80px;bottom:80px;display:inline-flex;align-items:center;height:92px;padding:0 40px;border-radius:999px;background:#fff;color:{NOIR};font:600 30px J">Essai gratuit sur gloova.fr</div>""", NOIR)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, h in enumerate([S1,S2,S3,S4,S5,S6,S7], 1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
            await pg.screenshot(path=f'{OUT}/tout-{i}.jpg', type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
