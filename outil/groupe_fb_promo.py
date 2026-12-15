"""Série promotion du groupe Facebook « Remplir son agenda sans galérer », DA Gloova, sans logo Gloova."""
import asyncio
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; O=R+'/images/groupe-fb-promo'
F=R+'/outil/assets/fonts/plus-jakarta-sans'
import sys; sys.path.insert(0,R+'/outil')
from gloova_style_c import FONT as fonts
import base64
def _b(f): return 'data:image/png;base64,'+base64.b64encode(open(R+'/outil/assets/logos/'+f,'rb').read()).decode()
LOGO_B=_b('gloova-fleur-blanche.png'); LOGO_N=_b('gloova-fleur-noire.png')
NOIR,ROSEP,FOND,ROSEV,FRAMB,GRIS2='#1D1F20','#F3E2E0','#F6F2EE','#F4B6C2','#A3455B','#5E5A57'
BG={'N':NOIR,'R':ROSEP,'C':FOND}
def hl(t,dk): return f'<span style="color:{ROSEV}">{t}</span>' if dk else f'<span style="background:linear-gradient(transparent 62%,{ROSEV} 62%)">{t}</span>'
def H(t,dk):
    import re; return re.sub(r'\[(.+?)\]',lambda m:hl(m.group(1),dk),t)
def page(bg,txt,sub,size):
    dk=bg=='N'; c='#fff' if dk else NOIR; c2='rgba(255,255,255,.72)' if dk else GRIS2
    return f"""<html><head><style>{fonts}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{BG[bg]};font-family:J;color:{c};position:relative;overflow:hidden}}</style></head><body>
<div style="position:absolute;left:90px;top:96px;font:800 30px J;letter-spacing:.16em;color:{ROSEV if dk else FRAMB}">PROS DE LA BEAUTÉ</div>
<div style="position:absolute;left:90px;top:150px;width:90px;height:4px;background:{ROSEV if dk else FRAMB}"></div>
<div style="position:absolute;left:90px;right:90px;top:50%;transform:translateY(-58%)">
 <div style="font:500 {size}px/1.04 J;letter-spacing:-.045em">«&nbsp;{H(txt,dk).replace(" ?","&nbsp;?").replace(" ]","]")}&nbsp;»</div>
 <div style="margin-top:44px;font:500 44px/1.35 J;color:{c2}">{sub.replace(' ?','&nbsp;?')}</div>
</div>
<div style="position:absolute;right:90px;bottom:90px;display:flex;flex-direction:column;align-items:flex-end;gap:12px">
 <div style="display:flex;align-items:center;gap:14px"><img src="{LOGO_B if dk else LOGO_N}" style="height:58px"><span style="font:800 50px J;letter-spacing:-.03em;color:{c}">Gloova</span></div>
 <div style="font:600 32px J;color:{c2}">gloova.fr</div>
</div></body></html>"""
V=[('1-changer-outil','N',"Changer d'outil sans perdre [tes clientes]","C'est possible, et sans galère.",104),
   ('2-te-lancer','R',"Tu te [lances] dans la beauté ?","Pose tes questions à des pros déjà installées.",116),
   ('3-mardis-vides','C',"Tes mardis matins sont [vides] ?","On parle créneaux calmes entre pros.",116),
   ('4-plateforme','N',"Ta plateforme t'amène [vraiment] des clientes ?","Retours honnêtes entre pros belges et françaises.",100),
   ('5-rdv-manques','R',"Combien de rendez-vous [manqués] ce mois&#8209;ci ?","Sois honnête, on est entre pros.",104),
   ('6-augmente','C',"Ton outil de réservation t'a déjà [augmenté] sans prévenir ?","Raconte-nous comment tu l'as découvert.",92),
   ('7-dimanche','N',"Tu réponds encore aux messages clientes [le dimanche] ?","Comment tu fais pour décrocher ?",96),
   ('8-acompte','R',"Acompte ou [pas&nbsp;acompte] ?","Tu as osé le mettre en place ?",128),
   ('9-vrai-chiffre','C',"Ta plateforme t'a amené combien de [nouvelles clientes] ce mois&#8209;ci ?","Le vrai chiffre, pas celui de la pub.",88),
   ('10-galere','N',"C'est quoi ta plus grosse [galère] d'agenda en ce moment ?","On cherche des solutions ensemble.",96),
   ('11-cliente-14h','R',"Ta cliente de 14 h ne vient pas. [Encore.]","Tu fais quoi, toi, dans ces moments-là ?",104),
   ('12-messages-prives','C',"Réserver par messages privés, ça te prend [combien de temps] par semaine ?","Raconte-moi ta journée type.",88),
   ('13-fixer-prix','N',"Fixer tes prix, c'est facile ou c'est un [casse-tête] ?","Tu t'y prends comment ?",96),
   ('14-premiere-cliente','R',"Ta toute [première cliente] hors entourage, tu l'as trouvée comment ?","Ton histoire peut aider celles qui démarrent.",88),
   ('15-annulations-fetes','C',"Les annulations de dernière minute [avant les fêtes]…","Tu remplis comment les créneaux libérés ?",96),
   ('16-agenda-janvier','N',"Ton agenda de janvier, il est déjà plein ou c'est [le calme plat] ?","Tu prépares comment la rentrée ?",92)]
ONLY=None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,bg,t,s,z in V:
            if ONLY and n not in ONLY: continue
            await pg.set_content(page(bg,t,s,z)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=93)
        await b.close()
import sys
ONLY=sys.argv[1:] or None
asyncio.run(main())
