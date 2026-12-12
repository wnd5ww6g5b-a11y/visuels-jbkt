"""3 posts exemples selon l'audit du 12/12 : douleur → démo écran → bénéfice → appel à l'action. Style du nouveau site."""
import asyncio
src=open('/home/claude/visuels-jbkt/outil/gloova_style_c.py').read()
exec(src[:src.index('# 1. Accueil')])
from playwright.async_api import async_playwright
O='/home/claude/visuels-jbkt/images/gloova-audit'; os.makedirs(O,exist_ok=True)
def etiquette(t,bg=ROSEP,c=FRAMB): return f'<span style="display:inline-block;padding:8px 18px;border-radius:999px;background:{bg};color:{c};font:700 19px J;letter-spacing:.08em;text-transform:uppercase">{t}</span>'
def bulle(t,h,moi=False):
    bg=NOIR if moi else '#fff'; c='#fff' if moi else NOIR; al='flex-end' if moi else 'flex-start'
    return f'<div style="display:flex;justify-content:{al}"><div style="max-width:380px;padding:18px 24px;border-radius:26px;background:{bg};color:{c};font:500 25px/1.35 J;box-shadow:0 8px 20px rgba(29,31,32,.06)">{t}<div style="margin-top:6px;font:500 17px J;opacity:.55;text-align:right">{h}</div></div></div>'
CTA_BAS=f'<div style="position:absolute;left:80px;bottom:70px">{pill("Essai gratuit sur gloova.fr")}</div>'
# A. DM à 23 h
A_=page(f"""<div style="position:absolute;left:80px;right:80px;top:170px">{sur("Le problème")}{titre(f"Encore un DM à 23&nbsp;h pour une&nbsp;{hl('dispo')}&nbsp;?",84)}</div>
<div style="position:absolute;left:80px;top:500px;width:450px;display:flex;flex-direction:column;gap:14px">
{bulle("Coucou ! Tu as une dispo samedi pour une pose&nbsp;? 💅","23:04")}
{bulle("Ou dimanche sinon 🙏","23:06")}
<div style="margin-top:18px">{etiquette("La solution")}</div>
<div style="font:700 34px/1.25 J;color:{NOIR};letter-spacing:-.02em">Elle voit tes créneaux libres et réserve seule, depuis ta bio Insta.</div>
<div style="font:500 26px/1.45 J;color:{GRIS2}">Toi, tu dors. Le rendez-vous est dans ton agenda demain matin.</div></div>
<div style="position:absolute;left:630px;top:430px">{tel(ecran('14-ma-page'),330)}</div>
{CTA_BAS}<div style="position:absolute;right:60px;bottom:40px">{fictif()}</div>""")
# B. Rendez-vous oublié
carte_absente=(f'<div style="padding:26px 30px;border-radius:22px;background:#fff;border:1px solid {TRAIT}">'
 f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="font:700 28px J;color:{NOIR}">Mardi · 14:00</div>{etiquette("Absente","#FBE3E6",FRAMB)}</div>'
 f'<div style="margin-top:8px;font:500 24px J;color:{GRIS2};text-decoration:line-through">Pose gel · 1 h 30</div>'
 f'<div style="margin-top:14px;font:500 22px/1.4 J;color:{GRIS2}">Créneau bloqué, matériel prêt… personne.</div></div>')
carte_rappel=(f'<div style="padding:26px 30px;border-radius:22px;background:#E3F1E8">'
 f'<div style="font:700 26px J;color:#22744A">✓ Rappel envoyé la veille</div>'
 f'<div style="margin-top:8px;font:500 22px/1.4 J;color:#22744A">Par e-mail, tout seul, sans que tu y penses.</div></div>')
B_=page(f"""<div style="position:absolute;left:80px;right:80px;top:170px">{sur("Le problème")}{titre(f"Un rendez-vous oublié, c'est un créneau {hl('perdu')}.",84)}</div>
<div style="position:absolute;left:80px;top:500px;width:470px;display:flex;flex-direction:column;gap:18px">
{carte_absente}<div style="margin-top:6px">{etiquette("La solution")}</div>{carte_rappel}
<div style="font:500 26px/1.45 J;color:{GRIS2}">Et si elle annule, la liste d'attente te montre qui peut prendre la place.</div></div>
<div style="position:absolute;left:630px;top:430px">{tel(ecran('12-notifications'),330)}</div>
{CTA_BAS}<div style="position:absolute;right:60px;bottom:40px">{fictif()}</div>""")
# C. Peur de la technique
etapes=[("Tu nous envoies ta fiche Google, ton Insta ou ta page actuelle",""),("On importe tes prestations, tes prix et tes horaires",""),("Ton compte est prêt, tu n'as plus qu'à partager ton lien","")]
C_=page(f"""<div style="position:absolute;left:80px;right:80px;top:170px">{sur("Pas à l'aise avec la technique ?")}{titre(f"On prépare ton compte {hl('à ta place')}.",88)}</div>
<div style="position:absolute;left:80px;top:500px;width:470px">
{''.join(f'<div style="display:flex;gap:22px;padding:26px 0;border-top:1px solid {TRAIT}"><span style="font:800 30px J;color:{FRAMB}">0{i+1}</span><span style="font:600 28px/1.35 J;color:{NOIR}">{t}</span></div>' for i,(t,_) in enumerate(etapes))}
<div style="padding-top:22px;border-top:1px solid {TRAIT};font:500 26px/1.45 J;color:{GRIS2}">Gratuit pour commencer, sans carte bancaire.</div></div>
<div style="position:absolute;left:630px;top:430px">{tel(ecran('01e-creer-mon-salon-c-est-pret'),330)}</div>
{CTA_BAS}<div style="position:absolute;right:60px;bottom:40px">{fictif()}</div>""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,h in [('audit-1-dm-23h',A_),('audit-2-rdv-oublie',B_),('audit-3-on-installe',C_)]:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
