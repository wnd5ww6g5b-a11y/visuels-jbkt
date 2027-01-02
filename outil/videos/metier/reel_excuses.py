"""Reel Instagram « Les excuses de dernière minute » (humour, niveau 1) : animation sans voix, musique."""
import asyncio,sys,os
sys.path.insert(0,os.path.dirname(__file__))
import reel_metier as rm
from reel_metier import NOIR,BE,RO,ROSEV,FRAMB,FN,past,bulle
def big(t,at,top,fg,sz=128): return f'<div data-in="{at}" data-fx="up" style="position:absolute;left:70px;right:70px;top:{top}px;font:400 {sz}px/1.04 J;letter-spacing:-.045em;color:{fg}">{t}</div>'
rm.SC=[
(0,3.4,NOIR,f'''{past("Pros de la beauté",0.1,330,dk=True)}{big('Les excuses de <span style="color:'+ROSEV+'">dernière minute.</span>',0.35,470,"#fff",140)}
<div data-in="1.5" data-fx="up" style="position:absolute;left:70px;right:70px;top:1010px;font:400 52px/1.3 J;color:rgba(255,255,255,.75)">Tu en as reçu combien cette semaine ?</div>'''),
(3.4,18.05,BE,f'''{past("Rendez-vous à 9 h",3.45,250)}
{bulle("Ma voiture démarre pas 😅",3.93,390,h="08:52")}
{bulle("Attends… c'était pas demain ?",7.14,610,h="08:55")}
{bulle("Mon chat a caché mes clés.",10.34,830,h="08:57")}
{bulle("J'arrive dans 5 minutes !",13.55,1050,h="09:20")}
<div data-in="16.2" data-fx="pop" style="position:absolute;right:70px;top:1270px;padding:26px 36px;border-radius:44px 44px 12px 44px;background:{NOIR};color:#fff;font:500 46px J">… 🙃</div>'''),
(18.05,23.5,RO,f'''{big("Laquelle tu as déjà reçue ?",18.15,430,NOIR,124)}
<div data-in="20.0" data-fx="pop" style="position:absolute;left:70px;right:70px;top:860px;padding:44px;border-radius:48px;background:{NOIR};color:#fff;text-align:center;font:500 58px/1.25 J">On déballe tout<br>en commentaire 👇</div>
<div data-in="20.8" data-fx="up" style="position:absolute;left:0;right:0;top:1230px;display:flex;justify-content:center;align-items:center;gap:16px"><img src="{FN}" style="height:56px"><span style="font:800 52px J;letter-spacing:-.03em;color:{NOIR}">Gloova</span></div>'''),
]
rm.ST=[]; rm.DUR=23.5
if __name__=='__main__':
    os.makedirs('/tmp/rm',exist_ok=True)
    if '--images' in sys.argv: asyncio.run(rm.run('x','malice',[float(x) for x in sys.argv[sys.argv.index('--images')+1].split(',')]))
    elif '--voix' in sys.argv:
        v=sys.argv[sys.argv.index('--voix')+1]; asyncio.run(rm.run(sys.argv[1],'aucune',None,True,v,v.replace('.wav','.json')))
    else: asyncio.run(rm.run(sys.argv[1],'mixkit-327-excuses'))
