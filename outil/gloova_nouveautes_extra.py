"""Post « Kit réseaux sociaux » + 3 stories interactives (zone vide pour le sticker sondage, posé dans l'app Instagram)."""
import asyncio, base64
from playwright.async_api import async_playwright
A='/home/claude/visuels-jbkt/outil/assets'; O='/home/claude/visuels-jbkt/images/gloova-nouveautes'
def b64(p,m): return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (500,600,700))
NOIR,CREME,ROSE,GRIS='#1D1F20','#F6F2EE','#F3E2E0','#6D7478'
FN=b64(f'{A}/logos/gloova-fleur-noire.png','image/png'); FB=b64(f'{A}/logos/gloova-fleur-blanche.png','image/png')
E="'Noto Color Emoji'"
def head(logo,c): return f'<div style="position:absolute;left:80px;top:80px;display:flex;align-items:center;gap:14px"><img src="{logo}" style="height:58px"><span style="font:700 40px J;letter-spacing:-.02em;color:{c}">Gloova</span></div>'
def page(b,bg,w,h): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:{bg};font-family:J}}</style></head><body>{b}</body></html>'
ARR='<span style="width:64px;height:64px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#1D1F20" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>'
def cta(t): return f'<div style="display:inline-flex;align-items:center;gap:18px;height:92px;padding:0 14px 0 38px;border-radius:999px;background:{NOIR};color:#fff;font:700 31px J">{t}{ARR}</div>'
# post 8 : 4 mini-visuels d'exemple aux couleurs d'un salon fictif
tuiles=[("Créneaux dispo","Mar 10 h · Jeu 15 h","#7A8C74"),("Nouvelle prestation","Soin éclat","#C98B6B"),("Offre du mois","Sur une prestation","#3E4A5C"),("Fermeture","Du 24 au 26","#B9A27E")]
grid=''.join(f'<div style="height:300px;border-radius:26px;background:{c};padding:30px;display:flex;flex-direction:column;justify-content:space-between;color:#fff"><div style="font:600 22px J;opacity:.8">Ton salon</div><div><div style="font:700 36px/1.05 J;letter-spacing:-.02em">{t}</div><div style="margin-top:10px;font:500 24px J;opacity:.85">{s}</div></div></div>' for t,s,c in tuiles)
P8=page(f"""{head(FN,NOIR)}
<div style="position:absolute;left:80px;right:80px;top:190px"><h1 style="font:500 88px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Tes visuels Insta, prêts à&nbsp;publier.</h1>
<p style="margin-top:22px;font:500 29px/1.38 J;color:{GRIS}">À tes couleurs, avec tes polices et tes photos.</p></div>
<div style="position:absolute;left:80px;right:80px;top:560px;display:grid;grid-template-columns:1fr 1fr;gap:18px">{grid}</div>
<div style="position:absolute;left:80px;bottom:80px">{cta("Essai gratuit sur gloova.fr")}</div>
<div style="position:absolute;right:80px;bottom:108px;font:500 22px J;color:{GRIS}">Exemples de visuels</div>""",CREME,1080,1350)
def story(bg,enc,titre,sous,emoji):
    logo=FB if enc=='#fff' else FN
    return page(f"""{head(logo,enc).replace('top:80px','top:150px')}
<div style="position:absolute;left:80px;right:80px;top:380px"><div style="font:110px {E}">{emoji}</div>
<h1 style="margin-top:30px;font:500 104px/1.02 J;letter-spacing:-.045em;color:{enc}">{titre}</h1>
<p style="margin-top:30px;font:500 36px/1.4 J;color:{enc};opacity:.7">{sous}</p></div>
<div style="position:absolute;left:80px;right:80px;bottom:200px;font:600 30px J;color:{enc};opacity:.55">gloova.fr</div>""",bg,1080,1920)
S1=story(NOIR,'#fff',"Sur un acompte payé en ligne, Gloova prend&nbsp;combien&nbsp;?","Réponds au quiz 👇","🤔")
S2=story(ROSE,NOIR,"Tes mardis matin, c'est plutôt…","Vote 👇","📅")
S3=story(CREME,NOIR,"Tu vends des produits dans ton&nbsp;salon&nbsp;?","Vote 👇","🛍️")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name,h,w,hh in [('p8',P8,1080,1350),('story-quiz',S1,1080,1920),('story-mardi',S2,1080,1920),('story-produits',S3,1080,1920)]:
            pg=await b.new_page(viewport={'width':w,'height':hh}); await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{name}.jpg',type='jpeg',quality=92); await pg.close()
        await b.close()
asyncio.run(main())
