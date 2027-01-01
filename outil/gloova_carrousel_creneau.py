"""Carrousel « Votre prochain créneau libre, en premier » (4 visuels), DA damier, police fine."""
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from gloova_style_c import b64,FONT,NOIR,ROSEV,FRAMB,FN
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt/'; O=R+'images/gloova-creneau-libre/'; os.makedirs(O,exist_ok=True)
CAP=R+'banque/captures-site-reel/'
BG={'C':'#F6F2EC','R':'#F4DFDF','N':NOIR}
def hl(t,c=ROSEV): return f'<span style="background:linear-gradient(180deg,transparent 58%,{c} 58%,{c} 93%,transparent 93%)">{t}</span>'
def page(b,k):
    dk=k=='N'
    return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{BG[k]};font-family:J;color:{"#fff" if dk else NOIR}}}</style></head><body>{b}</body></html>'
def logo(dk=False): return f'<div style="position:absolute;left:72px;top:70px;display:flex;align-items:center;gap:12px"><img src="{FN}" style="height:44px;{"filter:invert(1)" if dk else ""}"><span style="font:700 36px J;letter-spacing:-.03em">Gloova</span></div>'
def num(i): return f'<div style="position:absolute;right:72px;top:78px;font:600 30px J;opacity:.55">{i}/4</div>'
def tel(img,w,crop_h,dy=0):
    # capture 1170x2532 affichée en largeur w, coupée à crop_h
    return f'<div style="width:{w+28}px;border-radius:78px 78px 0 0;background:{NOIR};padding:14px 14px 0"><div style="width:{w}px;height:{crop_h}px;border-radius:64px 64px 0 0;overflow:hidden;background:#fff"><img src="{b64(img)}" style="display:block;width:{w}px;margin-top:-{dy}px"></div></div>'
S1=page(f'''{logo()}{num(1)}<div style="position:absolute;left:72px;right:72px;top:360px"><div style="font:700 36px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">Sur votre page Gloova</div>
<div style="margin-top:36px;font:400 132px/1.03 J;letter-spacing:-.045em">Votre prochain créneau libre, {hl("en premier.")}</div></div>
<div style="position:absolute;left:72px;bottom:66px;font:700 40px J;opacity:.8">Faites défiler 👉</div>''','C')
S2=page(f'''{logo()}{num(2)}<div style="position:absolute;left:72px;right:72px;top:190px;font:400 84px/1.05 J;letter-spacing:-.04em">Votre client {hl("choisit son soin.")}</div>
<div style="position:absolute;left:206px;top:470px">{tel(CAP+"page-salon-soin-choisi-2027-01-02.png",640,900,330)}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:76px;background:#F6F2EC;text-align:center;font:500 24px/76px J;color:#5E5A57">Page de réservation Gloova · salon d'exemple</div>''','C')
S3=page(f'''{logo()}{num(3)}<div style="position:absolute;left:72px;right:72px;top:170px;font:400 66px/1.08 J;letter-spacing:-.035em">Il voit tout de suite votre {hl("prochaine place libre,",ROSEV)} et il la prend en un geste.</div>
<div style="position:absolute;left:206px;top:520px">{tel(CAP+"prochain-creneau-libre-nouvelle-version.png",640,850)}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:76px;background:#F4DFDF;text-align:center;font:500 24px/76px J;color:#5E5A57">Page de réservation Gloova · salon d'exemple</div>''','R')
S4=page(f'''{num(4)}<div style="position:absolute;left:72px;right:72px;top:330px;font:400 112px/1.05 J;letter-spacing:-.045em">Moins de recherche pour lui, <span style="color:{ROSEV}">plus de rendez-vous pour vous.</span></div>
<div style="position:absolute;left:72px;bottom:150px;display:flex;align-items:center;gap:18px"><img src="{FN}" style="height:84px;filter:invert(1)"><span style="font:700 80px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:72px;bottom:66px;font:700 40px J;opacity:.8">gloova.fr · lien en bio</div>''','N')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([S1,S2,S3,S4],1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{O}creneau-libre-{i}.jpg',type='jpeg',quality=93)
        await b.close()
asyncio.run(main())
from PIL import Image
s=Image.new('RGB',(4*444-12,540),'white')
for i in range(4): s.paste(Image.open(f'{O}creneau-libre-{i+1}.jpg').resize((432,540)),(i*444,0))
s.save('/mnt/user-data/outputs/carrousel-prochain-creneau-libre.jpg',quality=90)
