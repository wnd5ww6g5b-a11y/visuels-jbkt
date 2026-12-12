"""Grille v2 : moins d'écrans d'app, plus de site, d'iPad, d'ordinateur et de posts texte seul."""
import asyncio
src=open('/home/claude/visuels-jbkt/outil/gloova_style_c.py').read()
exec(src[:src.index('# 1. Accueil')])
from playwright.async_api import async_playwright
O='/home/claude/visuels-jbkt/images/gloova-grille-v2'; os.makedirs(O,exist_ok=True)
D=B+'/site-gloova-D/'
def page_bg(b,bg): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};font-family:J}}</style></head><body>{b}</body></html>'
def headc(c=NOIR,logo=FN): return f'<div style="position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:12px"><img src="{logo}" style="height:44px"><span style="font:800 34px J;letter-spacing:-.03em;color:{c}">Gloova</span></div>'
FB=b64(A+'/logos/gloova-fleur-blanche.png')
def laptop(src,w=880):
    return (f'<div style="width:{w}px;border-radius:22px 22px 0 0;background:{NOIR};padding:16px 16px 0;box-shadow:0 40px 80px rgba(29,31,32,.18)">'
     f'<div style="display:flex;gap:8px;padding:0 0 12px 6px">'+''.join(f'<span style="width:13px;height:13px;border-radius:50%;background:{c}"></span>' for c in ['#FF5F57','#FEBC2E','#28C840'])+'</div>'
     f'<img src="{src}" style="display:block;width:{w-32}px;border-radius:6px 6px 0 0"></div><div style="width:{w+80}px;height:24px;margin-left:-40px;border-radius:0 0 18px 18px;background:#D9D3CE"></div>')
def ipad(src,w=900): return f'<div style="width:{w}px;border-radius:44px;background:{NOIR};padding:22px;box-shadow:0 40px 80px rgba(29,31,32,.2)"><img src="{src}" style="display:block;width:{w-44}px;border-radius:24px"></div>'
CTA=lambda t="Essai gratuit sur gloova.fr": f'<div style="position:absolute;left:80px;bottom:70px">{pill(t)}</div>'
FIC=lambda t: f'<div style="position:absolute;right:60px;bottom:40px">{fictif(t)}</div>'
from PIL import Image
Image.open(D+'2-site-telephone/06-page-salon.jpg').crop((0,0,390,844)).resize((780,1688)).save('/home/claude/ps_d.jpg',quality=95)
V={}
V['ipad-accueil']=page_bg(f"""{headc()}<div style="position:absolute;left:80px;right:80px;top:170px">{sur("App iPad")}{titre(f"Sur iPad, tout ton salon d'un {hl('coup d’œil')}.",84)}
<p style="margin-top:22px;font:500 28px/1.5 J;color:{GRIS2}">Rendez-vous du jour, caisse, équipe, nouvelles réservations. Le même compte que sur ton iPhone.</p></div>
<div style="position:absolute;left:140px;top:540px">{ipad(b64(B+'/ecrans-app-F/2-ipad/02-accueil.png'),800)}</div>{CTA()}{FIC("Écran de l'app, données fictives")}""",ROSEP)
V['ordi-agenda']=page(f"""<div style="position:absolute;left:80px;right:80px;top:170px">{sur("Sur ordinateur")}{titre(f"Ton agenda, aussi sur {hl('ordinateur')}.",88)}
<p style="margin-top:22px;font:500 28px/1.5 J;color:{GRIS2}">Ta semaine en grand, toute ton équipe, à l'accueil ou depuis chez toi.</p></div>
<div style="position:absolute;left:140px;top:520px">{laptop(b64(D+'3-espace-pro/04-agenda.jpg'),800)}</div>{CTA()}{FIC("Écran de l'espace pro, données fictives")}""")
V['site-page-tel']=page_bg(f"""{headc()}<div style="position:absolute;left:80px;top:190px;width:470px">{sur("Ta page de réservation")}{titre(f"Ta page, à {hl('ton nom')}.",92)}
<p style="margin-top:26px;font:500 28px/1.55 J;color:{GRIS2}">Tes prestations, tes prix, tes horaires. Tes clients réservent en quelques gestes, depuis ta bio Insta.</p>
<div style="margin-top:44px">{pill("Essai gratuit")}</div><div style="margin-top:20px;font:600 24px J;color:{NOIR}">gloova.fr · lien en bio</div></div>
<div style="position:absolute;left:600px;top:170px">{tel(b64('/home/claude/ps_d.jpg'),380)}</div>{FIC("Écran du site, données fictives")}""",ROSEP)
# Posts texte seul
V['txt-commission']=page_bg(f"""{headc()}<div style="position:absolute;left:80px;right:80px;top:300px"><div style="font:500 420px/0.9 J;letter-spacing:-.06em;color:{NOIR}">0&nbsp;%</div>
<div style="margin-top:30px;font:500 84px/1.05 J;letter-spacing:-.04em;color:{NOIR}">de commission.<br><span style="color:{FRAMB}">Même en ligne.</span></div>
<p style="margin-top:34px;font:500 32px/1.5 J;color:{NOIR}">Ni sur tes rendez-vous, ni sur tes acomptes, ni sur tes bons cadeaux.</p></div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J;color:{NOIR}">gloova.fr</div>""",ROSEV)
V['txt-dispo']=page_bg(f"""{headc()}<div style="position:absolute;left:80px;right:80px;top:330px"><div style="font:500 300px/0.6 J;color:{ROSEV}">“</div>
<div style="margin-top:-20px;font:500 120px/1.02 J;letter-spacing:-.045em;color:{NOIR}">T'as une dispo samedi&nbsp;?</div>
<p style="margin-top:50px;font:500 36px/1.5 J;color:{GRIS2}">Si tu reçois ce message tous les jours, il est temps de mettre <b style="color:{NOIR}">ton lien de réservation en bio</b>.</p></div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J;color:{NOIR}">gloova.fr · lien en bio</div>""",ROSEP)
V['txt-question']=page_bg(f"""{headc('#fff',FB)}<div style="position:absolute;left:80px;right:80px;top:250px"><div style="font:700 24px J;letter-spacing:.14em;color:{ROSEV}">QUESTION DU JOUR</div>
<div style="margin-top:24px;font:500 96px/1.04 J;letter-spacing:-.04em;color:#fff">Tu prends tes rendez-vous comment&nbsp;?</div>
<div style="margin-top:56px;display:flex;flex-direction:column;gap:18px">{''.join(f'<div style="display:flex;align-items:center;gap:26px;padding:28px 34px;border-radius:26px;background:rgba(255,255,255,.08);font:600 38px J;color:#fff"><span style="color:{ROSEV};font-weight:800">{i}</span>{t}</div>' for i,t in [("1","En message privé"),("2","Au téléphone"),("3","Sur un agenda papier"),("4","Avec une appli")])}</div>
<div style="margin-top:40px;font:600 34px J;color:{ROSEV}">Réponds en commentaire 👇</div></div>""",NOIR)
V['txt-prix']=page_bg(f"""{headc()}<div style="position:absolute;left:80px;right:80px;top:220px"><div style="font:500 100px/1.02 J;letter-spacing:-.045em;color:{NOIR}">Ton agenda ne devrait pas te coûter une {hl('fortune')}.</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:0">{''.join(f'<div style="padding:26px 0;border-top:1px solid #E7CFCB;font:700 40px J;color:{NOIR}">{t}</div>' for t in ["Dès 9,99 € par mois","Sans commission","Sans engagement","Essai gratuit, sans carte bancaire"])}</div></div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J;color:{NOIR}">gloova.fr</div>""",ROSEP)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,h in V.items():
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
