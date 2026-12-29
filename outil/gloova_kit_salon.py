"""Kit « Je suis sur Gloova » : visuel d'annonce que chaque salon publie sur son Instagram.
Usage : python3 outil/gloova_kit_salon.py "Nom du salon" [C|R|N] [tu|vous]"""
import asyncio,sys,os,re
sys.path.insert(0,os.path.dirname(__file__))
from gloova_style_c import b64,A,NOIR,ROSEV,FRAMB,FN
from playwright.async_api import async_playwright
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (400,500,600,700))
BG={'C':'#F6F2EC','R':'#F4DFDF','N':NOIR}
T={'vous':("Prenez rendez-vous","en ligne.","À toute heure, en quelques clics. Le lien est dans notre bio.","Et toujours par téléphone, si vous préférez."),
   'tu':("Prends rendez-vous","en ligne.","À toute heure, en quelques clics. Le lien est dans notre bio.","Et toujours par téléphone, si tu préfères.")}
def html(nom,k='C',ton='vous'):
    dk=k=='N'; fg='#fff' if dk else NOIR; gr='rgba(255,255,255,.72)' if dk else '#5E5A57'
    card='#2A2C2D' if dk else '#fff'; a,b,s1,s2=T[ton]
    hlc='#A3455B' if dk else ROSEV
    inv='filter:invert(1);' if dk else ''
    return f'''<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{BG[k]};font-family:J;color:{fg}}}</style></head><body>
<div style="position:absolute;left:80px;right:80px;top:84px;padding:30px 34px;border-radius:36px;background:{card};box-shadow:0 18px 50px rgba(29,31,32,.10);display:flex;align-items:center;gap:26px">
<div style="width:92px;height:92px;border-radius:24px;background:#F3E2E0;display:flex;align-items:center;justify-content:center"><img src="{FN}" style="height:54px"></div>
<div><div style="font:700 34px J;letter-spacing:-.02em">Nouveau rendez-vous · 21:47</div><div style="font:400 30px J;color:{gr};margin-top:6px">Réservé en ligne</div></div></div>
<div style="position:absolute;left:80px;right:80px;top:400px">
<div style="font:700 24px J;letter-spacing:.14em;text-transform:uppercase;color:{'#F4B6C2' if dk else FRAMB}">Nouveau chez {nom}</div>
<h1 style="margin-top:30px;font:500 100px/1.04 J;letter-spacing:-.045em;white-space:nowrap">{a}<br><span style="background:linear-gradient(180deg,transparent 58%,{hlc} 58%,{hlc} 93%,transparent 93%)">{b}</span></h1>
<p style="margin-top:44px;font:400 40px/1.35 J;color:{gr};max-width:820px">{s1}</p>
<p style="margin-top:22px;font:400 40px/1.35 J;color:{gr}">{s2}</p></div>
<div style="position:absolute;left:80px;right:80px;bottom:76px;display:flex;justify-content:space-between;align-items:center">
<div style="font:600 34px J;letter-spacing:-.02em">{nom}</div>
<div style="display:flex;align-items:center;gap:12px;font:500 26px J;color:{gr}">Réservation avec <img src="{FN}" style="height:30px;{inv}"><b style="font-weight:700;color:{fg}">Gloova</b></div></div>
</body></html>'''
async def rendu(nom,k,ton,out):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.set_content(html(nom,k,ton)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
        await pg.screenshot(path=out,type='jpeg',quality=93); await b.close()
if __name__=='__main__':
    nom=sys.argv[1]; k=sys.argv[2] if len(sys.argv)>2 else 'C'; ton=sys.argv[3] if len(sys.argv)>3 else 'vous'
    os.makedirs('/home/claude/visuels-jbkt/images/gloova-kit-salon',exist_ok=True)
    out=f"/home/claude/visuels-jbkt/images/gloova-kit-salon/{re.sub(r'[^a-z0-9]+','-',nom.lower()).strip('-')}-{k}.jpg"
    asyncio.run(rendu(nom,k,ton,out)); print(out)
