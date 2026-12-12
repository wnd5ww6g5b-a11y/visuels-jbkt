import asyncio, base64
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt/'
def b64(p): return ('data:image/png;base64,' if p.endswith('png') else 'data:image/jpeg;base64,')+base64.b64encode(open(R+p,'rb').read()).decode()
A='outil/assets/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-'
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(R+A+str(w)+'-normal.woff2','rb').read()).decode()})}}" for w in (500,600,700,800))
T=[('R','banque/cover-reel-tour.jpg','Reel · Ton app a changé'),('I','images/gloova-grille-v2/txt-commission.jpg','Texte · 0 % de commission'),('I','images/gloova-plan-c/site-look.jpg','Site · peau neuve'),
   ('I','images/gloova-grille-v2/ipad-accueil.jpg','iPad · ton salon'),('R','banque/cover-reel-dm.jpg',"Reel · Elle t'écrit à 23 h"),('I','images/gloova-grille-v2/txt-dispo.jpg','Texte · Dispo samedi ?'),
   ('C','images/gloova-plan-c/c1.jpg','Carrousel · 8 galères'),('I','images/gloova-grille-v2/site-page-tel.jpg','Site · ta page à ton nom'),('R','banque/cover-reel-couleur.jpg','Reel · App à ta couleur'),
   ('I','images/gloova-grille-v2/txt-question.jpg','Texte · Question du jour'),('C','images/gloova-grille-v2/ordi-agenda.jpg','Carrousel · Sur tous tes écrans'),('I','images/gloova-grille-v2/txt-prix.jpg','Texte · Pas une fortune')]
ICR='<svg width="44" height="44" viewBox="0 0 24 24" fill="#fff"><path d="M8 5v14l11-7z"/></svg>'
ICC='<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><rect x="7" y="7" width="13" height="13" rx="2"/><path d="M4 16V5a1 1 0 0 1 1-1h11"/></svg>'
tiles=''.join(f'<div class="tile"><img src="{b64(p)}" style="object-position:{"50% 30%" if k=="R" else "50% 50%"}"><div class="ic">{ICR if k=="R" else (ICC if k=="C" else "")}</div><div class="n">{12-i}</div><div class="lab">{l}</div></div>' for i,(k,p,l) in enumerate(T))
hl=''.join(f'<div style="text-align:center"><div style="width:130px;height:130px;border-radius:50%;border:3px solid #E2DDD8;padding:6px"><div style="width:100%;height:100%;border-radius:50%;background:{c};display:flex;align-items:center;justify-content:center;font:800 26px J;color:#fff">{e}</div></div><div style="margin-top:10px;font:600 24px J">{t}</div></div>' for t,c,e in [('Nouveautés','#1D1F20','✨'),('Démo','#A3455B','▶'),('Tarifs','#F4B6C2','€'),('Questions','#3E1F2A','?'),('Concours','#2F9E62','🎁')])
H=f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;background:#fff;font-family:J;color:#1D1F20}}
.tile{{position:relative;aspect-ratio:3/4;overflow:hidden;background:#eee}} .tile img{{width:100%;height:100%;object-fit:cover;display:block}}
.ic{{position:absolute;right:14px;top:14px;filter:drop-shadow(0 2px 4px rgba(0,0,0,.5))}}
.n{{position:absolute;left:12px;top:12px;width:46px;height:46px;border-radius:50%;background:#A3455B;color:#fff;font:800 24px J;display:flex;align-items:center;justify-content:center}}
.lab{{position:absolute;left:0;right:0;bottom:0;padding:30px 12px 10px;background:linear-gradient(transparent,rgba(0,0,0,.7));color:#fff;font:700 21px J}}
</style></head><body>
<div style="padding:40px 40px 20px;display:flex;align-items:center;gap:50px">
<div style="width:200px;height:200px;border-radius:50%;padding:6px;background:linear-gradient(45deg,#F4B6C2,#A3455B)"><img src="{b64('banque/icone-app.png')}" style="width:100%;height:100%;border-radius:50%;border:5px solid #fff"></div>
<div><div style="font:700 40px J">gloova_beauty</div><div style="margin-top:16px;display:flex;gap:16px"><span style="padding:14px 36px;border-radius:14px;background:#EFEFEF;font:700 26px J">Suivre</span><span style="padding:14px 36px;border-radius:14px;background:#EFEFEF;font:700 26px J">Message</span></div></div></div>
<div style="padding:0 40px 26px;font:500 27px/1.45 J"><b>Gloova · Agenda en ligne pour pros de la beauté</b><br>Tes clients réservent 24 h/24 depuis ta bio, sans commission 💅<br>Essai gratuit, sans carte bancaire. On peut installer ton compte 👇<br><span style="color:#00376B;font-weight:600">gloova.fr</span></div>
<div style="padding:0 40px 30px;display:flex;gap:34px">{hl}</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4px">{tiles}</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1000})
        await pg.set_content(H); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        await pg.screenshot(path=R+'images/grille-proposition-gloova-v2.jpg',full_page=True,type='jpeg',quality=90); await b.close()
asyncio.run(main())
