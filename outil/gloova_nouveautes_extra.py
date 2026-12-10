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
# post 8 : 4 exemples de visuels réalistes (photos) pour un salon d'exemple, en format story
SER=''.join(f"@font-face{{font-family:S;font-weight:{w};src:url({b64(f'{A}/fonts/cormorant/cormorant-garamond-latin-{w}-normal.woff2','font/woff2')})}}" for w in (500,600))
PH=lambda n: b64(f'/home/claude/visuels-jbkt/banque/photos-unsplash/{n}.jpg','image/jpeg')
SAUGE,BEIGE='#55634F','#EFE7DC'
def carte(photo,pos,haut,bas):
    return (f'<div style="position:relative;width:212px;height:377px;border-radius:22px;overflow:hidden;box-shadow:0 18px 40px rgba(29,31,32,.18)">'
            f'<img src="{photo}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">'
            f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05),rgba(0,0,0,.15) 45%,rgba(0,0,0,.62))"></div>'
            f'<div style="position:absolute;left:14px;top:14px;font:600 11px J;letter-spacing:.06em;color:#fff;opacity:.9">TON SALON</div>{haut}'
            f'<div style="position:absolute;left:14px;right:14px;bottom:16px;color:#fff">{bas}</div></div>')
pill=lambda t,bg=BEIGE,c=SAUGE: f'<span style="display:inline-block;padding:5px 10px;border-radius:999px;background:{bg};color:{c};font:600 11px J">{t}</span>'
c1=carte(PH('mains-bague'),'50% 90%','',f'<div style="font:600 30px/1 S">Créneaux dispo</div><div style="margin-top:8px;display:flex;flex-direction:column;gap:5px">'+''.join(f'<div style="display:flex;justify-content:space-between;padding:6px 9px;border-radius:9px;background:rgba(255,255,255,.92);color:{SAUGE};font:600 11px J"><span>{j}</span><span>{h}</span></div>' for j,h in [('Mardi','10:00'),('Jeudi','15:30'),('Samedi','11:00')])+'</div><div style="margin-top:8px;font:500 10px J;opacity:.9">Réserve via le lien en bio</div>')
c2=carte(PH('cils'),'50% 40%','',f'{pill("Nouveau")}<div style="margin-top:8px;font:600 30px/1 S">Rehaussement<br>de cils</div><div style="margin-top:6px;font:500 10px J;opacity:.9">Disponible dès maintenant</div>')
c3=carte(PH('ongles-rose'),'50% 50%','',f'{pill("Offre du mois")}<div style="margin-top:8px;font:600 30px/1 S">Pose gel<br>et nail art</div><div style="margin-top:6px;font:500 10px J;opacity:.9">Réserve ton créneau</div>')
c4=(f'<div style="position:relative;width:212px;height:377px;border-radius:22px;overflow:hidden;background:{SAUGE};box-shadow:0 18px 40px rgba(29,31,32,.18);color:{BEIGE}">'
    f'<div style="position:absolute;left:14px;top:14px;font:600 11px J;letter-spacing:.06em;opacity:.9">TON SALON</div>'
    f'<div style="position:absolute;left:16px;right:16px;top:120px;text-align:center"><div style="font:600 34px/1 S">Fermeture</div><div style="margin:12px auto;width:40px;height:1px;background:{BEIGE};opacity:.6"></div>'
    f'<div style="font:500 13px/1.4 J">Du 24 au 26 décembre</div><div style="margin-top:16px;font:500 italic 20px S">On se retrouve le&nbsp;27&nbsp;✨</div></div></div>')
lab=lambda t: f'<div style="margin-top:14px;font:600 20px J;color:{NOIR};text-align:center">{t}</div>'
grid=''.join(f'<div>{c}{lab(l)}</div>' for c,l in [(c1,'Créneaux dispo'),(c2,'Nouvelle prestation'),(c3,'Offre du mois'),(c4,'Fermeture')])
P8=page(f"""<style>{SER}</style>{head(FN,NOIR)}
<div style="position:absolute;left:80px;right:80px;top:190px"><h1 style="font:500 88px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Tes visuels Insta, prêts à&nbsp;publier.</h1>
<p style="margin-top:22px;font:500 29px/1.38 J;color:{GRIS}">À tes couleurs, avec tes polices et tes photos.</p></div>
<div style="position:absolute;left:80px;right:80px;top:560px;display:flex;justify-content:space-between">{grid}</div>
<div style="position:absolute;left:80px;right:80px;top:1040px;font:500 22px J;color:{GRIS}">Exemples de visuels créés avec Gloova pour un salon d'exemple.</div>
<div style="position:absolute;left:80px;bottom:80px">{cta("Essai gratuit sur gloova.fr")}</div>""",CREME,1080,1350)

KIT=b64('/home/claude/visuels-jbkt/banque/kit-exemple-cl.jpg','image/jpeg')
P8B=page(f"""{head(FN,NOIR)}
<div style="position:absolute;left:80px;right:80px;top:190px"><h1 style="font:500 88px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Tes visuels Insta, prêts à&nbsp;publier.</h1>
<p style="margin-top:22px;font:500 29px/1.38 J;color:{GRIS}">Tes couleurs, tes polices, tes photos : Gloova crée ton kit.</p></div>
<div style="position:absolute;left:90px;width:900px;top:470px;border-radius:24px;overflow:hidden;box-shadow:0 24px 60px rgba(29,31,32,.16)"><img src="{KIT}" style="display:block;width:100%"></div>
<div style="position:absolute;left:80px;bottom:80px">{cta("Essai gratuit sur gloova.fr")}</div>""",CREME,1080,1350)

MOKA,IVOIRE,BLUSH='#4A3428','#F4EEE6','#E6D3C8'
sc=lambda t,c,sz=10: f'<div style="font:600 {sz}px J;letter-spacing:.22em;color:{c}">{t}</div>'
A_=(f'<div style="width:282px;height:500px;border-radius:18px;overflow:hidden;background:{IVOIRE};box-shadow:0 20px 44px rgba(29,31,32,.14)">'
    f'<img src="{PH("cils")}" style="display:block;width:100%;height:268px;object-fit:cover;object-position:50% 45%">'
    f'<div style="padding:26px 22px 0;text-align:center"><div style="font:500 34px/1 S;color:{MOKA}">Ton salon</div>'
    f'<div style="margin-top:8px">{sc("INSTITUT DE BEAUTÉ",MOKA,9)}</div>'
    f'<div style="margin:16px auto 0;width:30px;height:1px;background:{MOKA};opacity:.5"></div>'
    f'<div style="margin-top:14px;font:500 13px/1.45 J;color:{MOKA}">Réserve ton prochain soin<br>en ligne, 24&nbsp;h/24</div>'
    f'<div style="margin:16px auto 0;display:inline-block;padding:9px 26px;border-radius:999px;background:{MOKA};color:{IVOIRE};font:600 12px J">Lien en bio</div></div></div>')
B_=(f'<div style="position:relative;width:282px;height:352px;border-radius:18px;overflow:hidden;box-shadow:0 20px 44px rgba(29,31,32,.14)">'
    f'<img src="{PH("ongles-rose")}" style="display:block;width:100%;height:236px;object-fit:cover">'
    f'<div style="height:116px;background:{MOKA};padding:18px 20px;color:{IVOIRE}">{sc("NOUVEAU",BLUSH,9)}'
    f'<div style="margin-top:8px;font:500 27px/1 S">Pose gel &amp; nail art</div><div style="margin-top:8px;font:500 11px J;opacity:.8">Disponible à la réservation</div></div></div>')
C_=(f'<div style="width:282px;height:500px;border-radius:18px;overflow:hidden;background:{MOKA};box-shadow:0 20px 44px rgba(29,31,32,.14);padding:34px 24px;color:{IVOIRE};position:relative">'
    f'{sc("TON SALON",BLUSH,9)}<div style="margin-top:26px;font:500 46px/.98 S">Créneaux<br>disponibles</div>'
    f'<div style="margin-top:12px;font:500 12px J;opacity:.75">Cette semaine</div><div style="margin-top:26px">'
    +''.join(f'<div style="display:flex;justify-content:space-between;padding:12px 0;border-top:1px solid rgba(244,238,230,.25);font:500 15px J"><span>{j}</span><span>{h}</span></div>' for j,h in [('Mardi','14:00'),('Jeudi','10:00'),('Samedi','16:00')])+
    f'</div><div style="position:absolute;left:24px;right:24px;bottom:30px;font:500 12px J;opacity:.85">Réserve en ligne · lien en bio</div></div>')
lab2=lambda t: f'<div style="margin-top:16px;font:600 20px J;color:{NOIR}">{t}</div>'
P8C=page(f"""<style>{SER}</style>{head(FN,NOIR)}
<div style="position:absolute;left:80px;right:80px;top:190px"><h1 style="font:500 88px/1.0 J;letter-spacing:-.045em;color:{NOIR}">Tes visuels Insta, prêts à&nbsp;publier.</h1>
<p style="margin-top:22px;font:500 29px/1.38 J;color:{GRIS}">Tes couleurs, tes polices, tes photos : Gloova crée ton kit.</p></div>
<div style="position:absolute;left:90px;width:900px;top:480px;display:flex;justify-content:space-between;align-items:flex-start">
<div>{A_}{lab2("Story")}</div><div>{B_}{lab2("Post")}</div><div>{C_}{lab2("Créneaux dispo")}</div></div>
<div style="position:absolute;left:80px;bottom:80px">{cta("Essai gratuit sur gloova.fr")}</div>
<div style="position:absolute;right:80px;bottom:112px;font:500 21px J;color:{GRIS}">Exemples de visuels</div>""",CREME,1080,1350)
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
        for name,h,w,hh in [('p8',P8C,1080,1350),('p8-kit-reel',P8B,1080,1350),('story-quiz',S1,1080,1920),('story-mardi',S2,1080,1920),('story-produits',S3,1080,1920)]:
            pg=await b.new_page(viewport={'width':w,'height':hh}); await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{name}.jpg',type='jpeg',quality=92); await pg.close()
        await b.close()
asyncio.run(main())
