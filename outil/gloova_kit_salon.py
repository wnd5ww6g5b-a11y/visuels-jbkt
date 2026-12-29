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
def html_photo(nom,photo,k='C',ton='vous',pos='center'):
    """Version avec la photo du salon en haut (photo fournie par le salon)."""
    dk=k=='N'; fg='#fff' if dk else NOIR; gr='rgba(255,255,255,.72)' if dk else '#5E5A57'
    a,b,s1,s2=T[ton]; hlc='#A3455B' if dk else ROSEV; inv='filter:invert(1);' if dk else ''
    return f'''<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{BG[k]};font-family:J;color:{fg}}}</style></head><body>
<div style="position:absolute;left:0;top:0;width:1080px;height:730px;background:url({b64(photo)}) {pos}/cover"></div>
<div style="position:absolute;left:60px;right:60px;top:60px;padding:24px 28px;border-radius:32px;background:#fff;color:{NOIR};box-shadow:0 18px 50px rgba(29,31,32,.18);display:flex;align-items:center;gap:22px">
<div style="width:78px;height:78px;border-radius:20px;background:#F3E2E0;display:flex;align-items:center;justify-content:center"><img src="{FN}" style="height:46px"></div>
<div><div style="font:700 30px J;letter-spacing:-.02em">Nouveau rendez-vous · 21:47</div><div style="font:400 27px J;color:#5E5A57;margin-top:4px">Réservé en ligne</div></div></div>
<div style="position:absolute;left:70px;right:70px;top:786px">
<div style="font:700 22px J;letter-spacing:.14em;text-transform:uppercase;color:{'#F4B6C2' if dk else FRAMB}">Nouveau chez {nom}</div>
<h1 style="margin-top:20px;font:400 88px/1.04 J;letter-spacing:-.045em;white-space:nowrap">{a} <span style="background:linear-gradient(180deg,transparent 58%,{hlc} 58%,{hlc} 93%,transparent 93%)"><br>{b}</span></h1>
<p style="margin-top:28px;font:400 34px/1.35 J;color:{gr}">{s1}<br>{s2}</p></div>
<div style="position:absolute;left:70px;right:70px;bottom:54px;display:flex;justify-content:space-between;align-items:center">
<div style="font:600 30px J;letter-spacing:-.02em">{nom}</div>
<div style="display:flex;align-items:center;gap:10px;font:500 24px J;color:{gr}">Réservation avec <img src="{FN}" style="height:28px;{inv}"><b style="font-weight:700;color:{fg}">Gloova</b></div></div>
</body></html>'''
def html_tel(nom,capture,k='C',ton='vous'):
    """Version iPhone : capture de la page de réservation du salon dans un téléphone."""
    from gloova_style_c import tel
    dk=k=='N'; fg='#fff' if dk else NOIR; gr='rgba(255,255,255,.72)' if dk else '#5E5A57'
    hlc='#A3455B' if dk else ROSEV; inv='filter:invert(1);' if dk else ''
    a='Prenez' if ton=='vous' else 'Prends'; s2='si vous préférez' if ton=='vous' else 'si tu préfères'
    return f'''<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{BG[k]};font-family:J;color:{fg}}}</style></head><body>
<div style="position:absolute;left:70px;top:150px;width:470px">
<div style="font:700 22px J;letter-spacing:.14em;text-transform:uppercase;color:{'#F4B6C2' if dk else FRAMB}">Nouveau chez {nom}</div>
<h1 style="margin-top:26px;font:400 78px/1.06 J;letter-spacing:-.045em;white-space:nowrap">{a}<br>rendez-vous<br><span style="background:linear-gradient(180deg,transparent 58%,{hlc} 58%,{hlc} 93%,transparent 93%)">en ligne.</span></h1>
<p style="margin-top:36px;font:400 34px/1.35 J;color:{gr}">À toute heure, en quelques clics.</p>
<p style="margin-top:18px;font:400 34px/1.35 J;color:{gr}">Le lien est dans notre bio.</p>
<p style="margin-top:18px;font:400 34px/1.35 J;color:{gr}">Et toujours par téléphone, {s2}.</p></div>
<div style="position:absolute;left:590px;top:150px">{tel(b64(capture),430).replace('background:'+NOIR+';padding','background:#45474A;padding') if dk else tel(b64(capture),430)}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:{BG[k]}"></div>
<div style="position:absolute;left:70px;right:70px;bottom:54px;display:flex;justify-content:space-between;align-items:center">
<div style="font:600 30px J;letter-spacing:-.02em">{nom}</div>
<div style="display:flex;align-items:center;gap:10px;font:500 24px J;color:{gr}">Réservation avec <img src="{FN}" style="height:28px;{inv}"><b style="font-weight:700;color:{fg}">Gloova</b></div></div>
</body></html>'''
async def rendu(nom,k,ton,out,photo=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.set_content(html_tel(nom,photo[4:],k,ton) if photo and photo.startswith('tel:') else html_photo(nom,photo,k,ton) if photo else html(nom,k,ton)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
        await pg.screenshot(path=out,type='jpeg',quality=93); await b.close()
if __name__=='__main__':
    nom=sys.argv[1]; k=sys.argv[2] if len(sys.argv)>2 else 'C'; ton=sys.argv[3] if len(sys.argv)>3 else 'vous'
    os.makedirs('/home/claude/visuels-jbkt/images/gloova-kit-salon',exist_ok=True)
    out=f"/home/claude/visuels-jbkt/images/gloova-kit-salon/{re.sub(r'[^a-z0-9]+','-',nom.lower()).strip('-')}-{k}.jpg"
    photo=sys.argv[4] if len(sys.argv)>4 else None
    if photo: out=out.replace('.jpg','-iphone.jpg' if photo.startswith('tel:') else '-photo.jpg')
    asyncio.run(rendu(nom,k,ton,out,photo)); print(out)
