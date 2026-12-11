"""Programme « Ambassadrice Gloova » : carrousel 5 slides, post badge, story 3 écrans. DA Gloova."""
import asyncio, base64, os
from playwright.async_api import async_playwright
A='/home/claude/visuels-jbkt/outil/assets'; O='/home/claude/visuels-jbkt/images/gloova-ambassadrice'; os.makedirs(O,exist_ok=True)
def b64(p,m): return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (500,600,700))
NOIR,CREME,ROSE,GRIS='#1D1F20','#F6F2EE','#F3E2E0','#6D7478'
FN=b64(f'{A}/logos/gloova-fleur-noire.png','image/png'); FB=b64(f'{A}/logos/gloova-fleur-blanche.png','image/png')
E="'Noto Color Emoji'"
def head(logo,c,top=80): return f'<div style="position:absolute;left:80px;top:{top}px;display:flex;align-items:center;gap:14px"><img src="{logo}" style="height:58px"><span style="font:700 40px J;letter-spacing:-.02em;color:{c}">Gloova</span></div>'
def page(b,bg,w=1080,h=1350): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:{bg};font-family:J}}</style></head><body>{b}</body></html>'
ARR='<span style="width:64px;height:64px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#1D1F20" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>'
def cta(t): return f'<div style="display:inline-flex;align-items:center;gap:18px;height:92px;padding:0 14px 0 38px;border-radius:999px;background:{NOIR};color:#fff;font:700 31px J">{t}{ARR}</div>'
def badge(sz=34,pad='14px 30px'): return f'<span style="display:inline-flex;align-items:center;gap:12px;padding:{pad};border-radius:999px;background:{NOIR};color:#fff;font:700 {sz}px J;letter-spacing:-.01em"><span style="color:#F1C9A5">★</span>Ambassadrice Gloova</span>'
def medaille(d=380):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 30px 70px rgba(29,31,32,.12)">'
            f'<div style="width:{d-40}px;height:{d-40}px;border-radius:50%;border:2px solid {NOIR};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">'
            f'<img src="{FN}" style="height:{int(d*.27)}px"><div style="font:700 {int(d*.11)}px J;color:{NOIR}">★</div></div></div>')
def etape(n,titre,txt,bg,fin=''):
    return page(f"""{head(FN,NOIR)}
<div style="position:absolute;left:80px;top:230px;width:150px;height:150px;border-radius:50%;background:{NOIR};color:#fff;display:flex;align-items:center;justify-content:center;font:600 76px J">{n}</div>
<h1 style="position:absolute;left:80px;right:80px;top:440px;font:500 96px/1.0 J;letter-spacing:-.045em;color:{NOIR}">{titre}</h1>
<div style="position:absolute;left:80px;right:80px;top:{720 if len(titre)<40 else 800}px;padding:38px 40px;border-radius:30px;background:#fff;font:500 36px/1.42 J;color:{NOIR}">{txt}</div>
<div style="position:absolute;left:80px;bottom:80px">{cta(fin or "Glisse pour voir la suite")}</div>""",bg)
C1=page(f"""{head(FN,NOIR)}
<div style="position:absolute;left:0;right:0;top:200px;display:flex;justify-content:center">{medaille()}</div>
<div style="position:absolute;left:80px;right:80px;top:640px"><div>{badge()}</div>
<h1 style="margin-top:34px;font:500 100px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Deviens Ambassadrice Gloova.</h1>
<p style="margin-top:26px;font:500 32px/1.4 J;color:{GRIS}">Fais découvrir Gloova à tes collègues, et gagne des avantages.</p></div>
<div style="position:absolute;left:80px;bottom:80px">{cta("Glisse, c'est en 3 étapes")}</div>""",ROSE)
C2=etape(1,"Je partage mon lien.","Ton lien de parrainage t'attend dans ton espace Gloova, sur le tableau de bord. Tu l'envoies à une collègue.",CREME)
C3=etape(2,"Mon amie s'inscrit et a&nbsp;-10&nbsp;%.","Elle a -10 % sur ses 3 premiers mois d'abonnement, pris sur gloova.fr.",ROSE)
C4=etape(3,"Je gagne des SMS et&nbsp;-50&nbsp;%.","Dès que son salon a payé 2 mois&nbsp;: tu reçois <b style='font-weight:700'>30 SMS offerts</b> et <b style='font-weight:700'>-50 %</b> sur un mois de ton abonnement.<div style='margin-top:14px;font:500 28px/1.4 J;color:#6D7478'>60 SMS si tu es abonnée via l'App Store.</div>",CREME)
C5=page(f"""{head(FN,NOIR)}
<div style="position:absolute;left:80px;right:80px;top:210px"><div>{badge()}</div>
<h1 style="margin-top:34px;font:500 96px/1.0 J;letter-spacing:-.045em;color:{NOIR}">3 salons parrainés&nbsp;actifs, et c'est&nbsp;toi.</h1></div>
<div style="position:absolute;left:80px;right:80px;top:640px;display:flex;flex-direction:column;gap:18px">
 {''.join(f'<div style="display:flex;align-items:center;gap:26px;padding:34px 36px;border-radius:30px;background:#fff"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:{NOIR};color:#fff;display:flex;align-items:center;justify-content:center;font:700 28px J">{i}</span><div style="font:500 34px/1.38 J;color:{NOIR}">{t}</div></div>' for i,t in [("★","Le badge s'affiche sur ta page de réservation"),("✓","Tu es mise en avant dans l'annuaire Gloova de ta ville")])}
</div>
<div style="position:absolute;left:80px;bottom:80px">{cta("Ton lien est dans ton espace Gloova")}</div>""",ROSE)
# Post badge : page de réservation fictive dans un iPhone
presta=[("Pose gel","1 h"),("Rehaussement de cils","45 min"),("Soin visage","1 h")]
TEL=(f'<div style="width:560px;height:1000px;border-radius:72px;background:{NOIR};padding:16px;box-shadow:0 40px 90px rgba(29,31,32,.22)">'
 f'<div style="width:100%;height:100%;border-radius:58px;background:#fff;overflow:hidden;position:relative">'
 f'<div style="position:absolute;left:50%;top:16px;transform:translateX(-50%);width:150px;height:40px;border-radius:999px;background:{NOIR}"></div>'
 f'<div style="height:210px;background:{ROSE}"></div>'
 f'<div style="position:absolute;left:34px;top:150px;width:120px;height:120px;border-radius:50%;background:{CREME};border:6px solid #fff;display:flex;align-items:center;justify-content:center"><img src="{FN}" style="height:52px;opacity:.85"></div>'
 f'<div style="padding:90px 34px 0"><div style="font:700 40px J;letter-spacing:-.02em;color:{NOIR}">Institut exemple</div>'
 f'<div style="margin-top:14px">{badge(22,"9px 18px")}</div>'
 f'<div style="margin-top:14px;font:500 20px J;color:{GRIS}">Institut de beauté · Réservation en ligne 24 h/24</div>'
 f'<div style="margin-top:30px;font:700 22px J;color:{NOIR}">Prestations</div>'
 +''.join(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:20px 0;border-bottom:1px solid #EEE6E1"><div><div style="font:600 22px J;color:{NOIR}">{n}</div><div style="margin-top:4px;font:500 18px J;color:{GRIS}">{d}</div></div><span style="padding:10px 20px;border-radius:999px;background:{NOIR};color:#fff;font:600 17px J">Réserver</span></div>' for n,d in presta)+
 '</div></div></div>')
P2=page(f"""{head(FN,NOIR)}
<div style="position:absolute;left:80px;right:80px;top:190px"><h1 style="font:500 92px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Tes clients vont le&nbsp;voir.</h1>
<p style="margin-top:22px;font:500 30px/1.38 J;color:{GRIS}">Le badge ★ Ambassadrice Gloova, sous le nom de ton salon.</p></div>
<div style="position:absolute;left:260px;top:500px">{TEL}</div>
<div style="position:absolute;left:80px;bottom:90px;font:500 22px J;color:{GRIS};width:150px;line-height:1.35">Exemple fictif</div>""",CREME)
def story(bg,enc,corps): 
    logo=FB if enc=='#fff' else FN
    return page(f"""{head(logo,enc,150)}{corps}<div style="position:absolute;left:80px;bottom:200px;font:600 30px J;color:{enc};opacity:.55">gloova.fr</div>""",bg,1080,1920)
S1=story(NOIR,'#fff',f"""<div style="position:absolute;left:80px;right:80px;top:420px"><div style="font:110px {E}">👀</div>
<h1 style="margin-top:30px;font:500 104px/1.02 J;letter-spacing:-.045em;color:#fff">Tu as une collègue qui galère avec son agenda&nbsp;?</h1>
<p style="margin-top:34px;font:500 38px/1.4 J;color:rgba(255,255,255,.7)">On a un bon plan pour vous deux.</p></div>""")
lignes=[("Elle","-10 % sur ses 3 premiers mois"),("Toi","30 SMS offerts + -50 % sur un mois*"),("À 3 salons actifs","Le badge ★ et l'annuaire de ta ville")]
S2=story(ROSE,NOIR,f"""<div style="position:absolute;left:80px;right:80px;top:340px"><div>{badge(36)}</div>
<h1 style="margin-top:34px;font:500 96px/1.02 J;letter-spacing:-.045em;color:{NOIR}">Le programme, en&nbsp;bref.</h1>
<div style="margin-top:50px;display:flex;flex-direction:column;gap:18px">{''.join(f'<div style="padding:34px 38px;border-radius:30px;background:#fff"><div style="font:600 28px J;color:{GRIS}">{a}</div><div style="margin-top:8px;font:600 40px/1.25 J;color:{NOIR}">{b}</div></div>' for a,b in lignes)}</div>
<p style="margin-top:26px;font:500 26px/1.4 J;color:{GRIS}">* Dès que son salon a payé 2 mois. 60 SMS si tu es abonnée via l'App&nbsp;Store.</p>
<p style="margin-top:30px;font:600 34px J;color:{NOIR}">Ton lien est dans ton espace Gloova.</p></div>""")
S3=story(CREME,NOIR,f"""<div style="position:absolute;left:80px;right:80px;top:420px"><div style="font:110px {E}">💌</div>
<h1 style="margin-top:30px;font:500 104px/1.02 J;letter-spacing:-.045em;color:{NOIR}">Quelle collègue mérite de découvrir Gloova&nbsp;?</h1>
<p style="margin-top:34px;font:500 38px/1.4 J;color:{GRIS}">Identifie-la ou réponds 👇</p></div>""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,h,w,hh in [('c1',C1,1080,1350),('c2',C2,1080,1350),('c3',C3,1080,1350),('c4',C4,1080,1350),('c5',C5,1080,1350),('post-badge',P2,1080,1350),('story-1',S1,1080,1920),('story-2',S2,1080,1920),('story-3',S3,1080,1920)]:
            pg=await b.new_page(viewport={'width':w,'height':hh}); await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92); await pg.close()
        await b.close()
asyncio.run(main())
