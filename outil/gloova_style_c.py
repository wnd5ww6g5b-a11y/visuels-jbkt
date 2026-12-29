"""Exemples de posts Gloova au style du nouveau site (proposition C) avec les écrans de l'app F."""
import asyncio, base64, os, math
from playwright.async_api import async_playwright
A='/home/claude/visuels-jbkt/outil/assets'; B='/home/claude/visuels-jbkt/banque'
O='/home/claude/visuels-jbkt/images/gloova-exemples-c'; os.makedirs(O,exist_ok=True)
def b64(p,m=None):
    m=m or ('image/png' if p.endswith('png') else 'image/jpeg'); return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (300,400,500,600,700,800) if os.path.exists(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2'))
FOND,NOIR,GRIS2,ROSEP,ROSEV,FRAMB,TRAIT='#F6F2EE','#1D1F20','#5E5A57','#F3E2E0','#F4B6C2','#A3455B','#E2DDD8'
FN=b64(f'{A}/logos/gloova-fleur-noire.png')
def ecran(n): return b64(f'{B}/ecrans-app-F/1-iphone/{n}.png')
def tel(src,w=420):
    h=int(w*1688/780); r=int(w*.16)
    return (f'<div style="width:{w+24}px;height:{h+24}px;border-radius:{r+12}px;background:{NOIR};padding:12px;box-shadow:0 40px 80px rgba(29,31,32,.20)">'
            f'<img src="{src}" style="display:block;width:{w}px;height:{h}px;border-radius:{r}px"></div>')
def hl(t): return f'<span style="background:linear-gradient(180deg,transparent 55%,{ROSEV} 55%,{ROSEV} 92%,transparent 92%)">{t}</span>'
def sur(t): return f'<div style="font:700 22px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">{t}</div>'
def titre(t,sz=86): return f'<h1 style="margin-top:20px;font:500 {sz}px/1.0 J;letter-spacing:-.045em;color:{NOIR}">{t}</h1>'
def head(): return f'<div style="position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:12px"><img src="{FN}" style="height:44px"><span style="font:800 34px J;letter-spacing:-.03em;color:{NOIR}">Gloova</span></div>'
def pill(t): return f'<div style="display:inline-flex;align-items:center;gap:14px;height:84px;padding:0 40px;border-radius:999px;background:{NOIR};color:#fff;font:700 29px J">{t} <span style="font-size:30px">→</span></div>'
def fictif(t="Écran de l'app, données fictives"): return f'<div style="font:500 19px J;color:{GRIS2}">{t}</div>'
def badge_rond(d=230):
    txt="ESSAI GRATUIT · 14 JOURS OFFERTS · "; n=len(txt); r=d/2-24
    lettres=''.join(f'<span style="position:absolute;left:50%;top:50%;font:800 19px J;color:{NOIR};transform:translate(-50%,-50%) rotate({i*360/n}deg) translateY(-{r}px)">{c}</span>' for i,c in enumerate(txt))
    return (f'<div style="position:relative;width:{d}px;height:{d}px;border-radius:50%;background:{ROSEV}">{lettres}'
            f'<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:{d*.34}px;height:{d*.34}px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center">'
            f'<img src="{FN}" style="height:{d*.2}px;filter:invert(32%) sepia(35%) saturate(1200%) hue-rotate(305deg)"></div></div>')
def page(b): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{FOND};font-family:J}}</style></head><body>{head()}{b}</body></html>'
# 1. Accueil de l'app
P1=page(f"""<div style="position:absolute;left:80px;top:190px;width:470px">{sur("L'app Gloova")}{titre(f"Ta journée, d'un {hl('coup d’œil')}.",80)}
<p style="margin-top:28px;font:500 28px/1.55 J;color:{GRIS2}">Tes rendez-vous, ce qui est encaissé, et les créneaux encore libres. Dès que tu ouvres l'app.</p>
<div style="margin-top:44px">{pill("Essai gratuit")}</div><div style="margin-top:20px;font:600 24px J;color:{NOIR}">gloova.fr · lien en bio</div></div>
<div style="position:absolute;left:580px;top:150px">{tel(ecran('02-accueil'),400)}</div>
<div style="position:absolute;right:60px;bottom:40px">{fictif()}</div>""")
# 2. Liste d'attente
P2=page(f"""<div style="position:absolute;left:80px;right:80px;top:180px">{sur("Liste d'attente")}{titre(f"Une annulation ? Ta place se {hl('remplit')}.",84)}</div>
<div style="position:absolute;left:80px;top:540px;width:440px;display:flex;flex-direction:column;gap:0">
{''.join(f'<div style="padding:26px 0;border-top:1px solid {TRAIT};font:600 28px/1.35 J;color:{NOIR}"><span style="color:{FRAMB};font-weight:800">{i}</span>&nbsp;&nbsp;{t}</div>' for i,t in [("01","Un créneau se libère"),("02","Gloova te montre qui attend"),("03","Tu préviens en un clic")])}
<div style="margin-top:44px">{pill("Essai gratuit")}</div></div>
<div style="position:absolute;left:610px;top:450px">{tel(ecran('22-liste-attente'),340)}</div>
<div style="position:absolute;right:60px;bottom:40px">{fictif()}</div>""")
# 3. Photo en arche + badge + pastille
P3=page(f"""<div style="position:absolute;left:80px;top:190px;width:480px">{sur("Réservation en ligne 24 h/24")}{titre(f"Tes clients réservent même quand tu {hl('dors')}.",84)}
<p style="margin-top:28px;font:500 28px/1.55 J;color:{GRIS2}">Ta page de réservation s'ouvre depuis ta bio Instagram. Sans commission.</p>
<div style="margin-top:44px">{pill("Essai gratuit")}</div><div style="margin-top:20px;font:600 24px J;color:{NOIR}">gloova.fr · lien en bio</div></div>
<div style="position:absolute;left:590px;top:200px;width:410px;height:820px;border-radius:999px 999px 26px 26px;overflow:hidden"><img src="{b64(B+'/site-gloova-C/4-photos/inst-portrait.jpg')}" style="width:100%;height:100%;object-fit:cover"></div>
<div style="position:absolute;left:850px;top:120px">{badge_rond(190)}</div>
<div style="position:absolute;left:520px;top:930px;padding:20px 28px;border-radius:20px;background:#fff;box-shadow:0 18px 40px rgba(29,31,32,.12);display:flex;align-items:center;gap:16px">
<span style="width:14px;height:14px;border-radius:50%;background:#2F9E62"></span><div><div style="font:500 19px J;color:{GRIS2}">Prochain créneau libre</div><div style="font:800 28px J;color:{NOIR}">Aujourd'hui, 16:30</div></div></div>
<div style="position:absolute;right:60px;bottom:40px">{fictif("Exemple fictif")}</div>""")
# 4. Couleurs de l'app
C=['accueil-bordeaux','accueil-vert-sapin','accueil-chocolat']
P4=page(f"""<div style="position:absolute;left:80px;right:80px;top:180px">{sur("Nouveau")}{titre(f"Ton app, à {hl('ta couleur')}.",92)}
<p style="margin-top:24px;font:500 28px/1.5 J;color:{GRIS2}">7 couleurs au choix : bordeaux, noir, bleu nuit, vert sapin, chocolat, prune, framboise.<br><b style='color:#1D1F20'>Essai gratuit sur gloova.fr, lien en bio</b></p></div>
<div style="position:absolute;left:0;right:0;top:540px;display:flex;justify-content:center;gap:28px">
{''.join(f'<div style="transform:translateY({ 0 if i==1 else 50}px)">{tel(b64(B+"/ecrans-app-F/3-iphone-couleurs/"+c+".png"),280)}</div>' for i,c in enumerate(C))}</div>
<div style="position:absolute;right:60px;bottom:40px">{fictif()}</div>""")
# 5. Allergies
P5=page(f"""<div style="position:absolute;left:80px;top:190px;width:470px">{sur("Fiche cliente")}{titre(f"Les allergies, vues {hl('avant')} le soin.",84)}
<p style="margin-top:28px;font:500 28px/1.55 J;color:{GRIS2}">La question est posée à la réservation. L'alerte s'affiche sur le rendez-vous.</p>
<div style="margin-top:44px">{pill("Essai gratuit")}</div><div style="margin-top:20px;font:600 24px J;color:{NOIR}">gloova.fr · lien en bio</div></div>
<div style="position:absolute;left:580px;top:150px">{tel(ecran('07-rendez-vous'),400)}</div>
<div style="position:absolute;right:60px;bottom:40px">{fictif()}</div>""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,h in [('ex1-journee',P1),('ex2-liste-attente',P2),('ex3-reserve-24h',P3),('ex4-couleurs',P4),('ex5-allergies',P5)]:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
