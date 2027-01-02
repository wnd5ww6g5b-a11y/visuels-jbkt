"""Les 4 posts de la série niveaux-2027, dans la DA damier (écriture fine)."""
import asyncio,os
s=open('/home/claude/visuels-jbkt/outil/gloova_janvier_2027.py').read().split("async def main():")[0]
exec(s)
O2=R+'images/gloova-niveaux-2027/'; os.makedirs(O2,exist_ok=True)
def sur(t,dk=False): return f'<div style="font:700 36px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV if dk else FRAMB}">{t}</div>'
PIED='<div style="position:absolute;left:72px;bottom:66px;font:700 40px J;opacity:.8">gloova.fr · lien en bio</div>'
N1=page(f'''<div style="position:absolute;left:56px;top:70px;max-width:800px;padding:34px 42px;border-radius:52px 52px 52px 14px;background:#fff;box-shadow:0 18px 50px rgba(29,31,32,.10)"><div style="font:400 46px/1.25 J">Coucou ! Tu as une place demain matin ?</div><div style="margin-top:8px;font:400 30px J;color:#777">Aujourd'hui, 22:31</div></div>
<div style="position:absolute;left:72px;right:72px;top:400px">{sur("Vie de pro")}<div style="margin-top:34px;font:400 100px/1.05 J;letter-spacing:-.045em">{H("Tu voulais plus de liberté. Pas répondre aux messages [à&nbsp;22&nbsp;h&nbsp;30].",False)}</div><div style="margin-top:40px;font:400 44px/1.35 J;opacity:.7">Si ça te parle, envoie-le à quelqu'un du métier.</div></div>''',BG['C'])
opts=[("A","Instagram"),("B","WhatsApp"),("C","Téléphone"),("D","Un peu partout")]
N2=page(f'''<div style="position:absolute;left:72px;right:72px;top:110px">{sur("Question")}<div style="margin-top:34px;font:400 116px/1.04 J;letter-spacing:-.045em">{H("Tes rendez-vous arrivent [par où] ?",False).replace(ROSEV,"#fff")}</div></div>
<div style="position:absolute;left:72px;right:72px;top:600px;display:flex;flex-direction:column;gap:22px">{"".join(f'<div style="display:flex;align-items:center;gap:30px;padding:26px 34px;border-radius:36px;background:#fff"><div style="width:76px;height:76px;border-radius:22px;background:{NOIR};color:#fff;font:700 40px/76px J;text-align:center">{a}</div><div style="font:500 50px J;letter-spacing:-.02em">{b}</div></div>' for a,b in opts)}</div>
<div style="position:absolute;left:72px;bottom:66px;font:700 40px J;opacity:.8">Réponds en commentaire 👇</div>''',BG['R'])
et=["Tu partages ton lien","Ton client choisit son créneau","Le rendez-vous arrive dans ton agenda"]
N3=page(f'''<div style="position:absolute;left:72px;right:72px;top:110px">{sur("L'idée",True)}<div style="margin-top:34px;font:400 112px/1.04 J;letter-spacing:-.045em">{H("Et si tes clients réservaient [sans t'écrire] ?",True)}</div><div style="margin-top:36px;font:400 42px/1.35 J;opacity:.75">La réservation en ligne, c'est un simple lien. Même à 23 h, pendant que tu dors.</div></div>
<div style="position:absolute;left:72px;right:72px;top:800px;display:flex;flex-direction:column;gap:20px">{"".join(f'<div style="display:flex;align-items:center;gap:30px;padding:24px 34px;border-radius:34px;background:#2B2E30"><div style="font:700 40px J;color:{ROSEV}">0{i+1}</div><div style="font:400 40px J">{t}</div></div>' for i,t in enumerate(et))}</div>{PIED}''',NOIR,'#fff')
N4=glv('C',"Pendant ta pose, ton agenda [se remplit].","Nouveau rendez-vous","Pose complète · jeudi à 14 h","Tes clients réservent seuls. Toi, tu gardes les mains libres.")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,h in [('niv1-liberte-22h30',N1),('niv2-rdv-par-ou',N2),('niv3-reserver-sans-ecrire',N3),('niv4-agenda-se-remplit',N4)]:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{O2}{n}.jpg',type='jpeg',quality=93)
        await b.close()
asyncio.run(main())
from PIL import Image
ns=['niv2-rdv-par-ou','niv1-liberte-22h30','niv3-reserver-sans-ecrire','niv4-agenda-se-remplit']
sh=Image.new('RGB',(4*444-12,540),'white')
for i,n in enumerate(ns): sh.paste(Image.open(f'{O2}{n}.jpg').resize((432,540)),(i*444,0))
sh.save('/mnt/user-data/outputs/posts-niveaux-fevrier.jpg',quality=90)
