"""Reel « Si j'étais <métier> » : animation en dessin/texte/écrans, sans personnage ni visage.
Usage : python3 reel_metier.py sortie.mp4 [--musique elan] [--images 2,8,14]"""
import asyncio,sys,os,subprocess,json
sys.path.insert(0,'/home/claude/visuels-jbkt/outil')
from gloova_style_c import b64,A,NOIR,ROSEV,FRAMB,FN,tel
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt/'
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (400,500,600,700,800))
BE,RO='#F6F2EC','#F4DFDF'
PAGE=b64(R+'banque/site-gloova-C/crop-page-salon-tel.jpg')
def notif(t1,t2,at,dk=False,top=300):
    bg='#2A2C2D' if dk else '#fff'; fg='#fff' if dk else NOIR; gr='rgba(255,255,255,.7)' if dk else '#5E5A57'
    return f'<div data-in="{at}" data-fx="drop" style="position:absolute;left:70px;right:70px;top:{top}px;padding:30px 34px;border-radius:38px;background:{bg};color:{fg};box-shadow:0 20px 60px rgba(29,31,32,.16);display:flex;align-items:center;gap:26px"><div style="width:96px;height:96px;border-radius:26px;background:#F3E2E0;display:flex;align-items:center;justify-content:center;flex:none"><img src="{FN}" style="height:56px"></div><div><div style="font:700 38px J;letter-spacing:-.02em">{t1}</div><div style="font:400 33px J;color:{gr};margin-top:6px">{t2}</div></div></div>'
def past(t,at,top,dk=False,c=None):
    return f'<div data-in="{at}" data-fx="pop" style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="display:inline-block;padding:16px 30px;border-radius:999px;background:{c or (NOIR if not dk else "#fff")};color:{"#fff" if not dk else NOIR};font:700 30px J;letter-spacing:.1em;text-transform:uppercase">{t}</span></div>'
def gros(n,at,col):
    return f'<div data-in="{at}" data-fx="pop" style="position:absolute;left:70px;top:250px;width:150px;height:150px;border-radius:44px;background:{col};color:#fff;font:700 96px/150px J;text-align:center">{n}</div>'
def titre(t,at,top,fg=NOIR,sz=104):
    return f'<h1 data-in="{at}" data-fx="up" style="position:absolute;left:70px;right:70px;top:{top}px;font:500 {sz}px/1.04 J;letter-spacing:-.045em;color:{fg}">{t}</h1>'
def hl(t,c=ROSEV): return f'<span style="background:linear-gradient(180deg,transparent 58%,{c} 58%,{c} 93%,transparent 93%)">{t}</span>'
def bulle(t,at,top,moi=False,h=''):
    al='right:70px;background:'+NOIR+';color:#fff;border-bottom-right-radius:12px' if moi else 'left:70px;background:#fff;color:'+NOIR+';border-bottom-left-radius:12px'
    return f'<div data-in="{at}" data-fx="pop" style="position:absolute;top:{top}px;{al};max-width:860px;white-space:nowrap;padding:30px 38px;border-radius:44px;font:500 46px/1.25 J;box-shadow:0 12px 40px rgba(29,31,32,.08)">{t}<div style="font:400 26px J;opacity:.55;margin-top:8px">{h}</div></div>'
JOURS=['Lun','Mar','Mer','Jeu','Ven','Sam']
def agenda(at):
    import random; random.seed(4); c=''
    for j in range(6):
        c+=f'<div style="font:600 26px J;color:rgba(255,255,255,.6);text-align:center">{JOURS[j]}</div>'
    k=0
    for r in range(4):
        for j in range(6):
            k+=1; c+=f'<div style="height:92px;border-radius:20px;background:rgba(255,255,255,.07);position:relative"><div data-in="{at+0.09*k:.2f}" data-fx="pop" style="position:absolute;inset:0;border-radius:20px;background:{ROSEV}"></div></div>'
    return f'<div data-in="{at-0.3}" data-fx="up" style="position:absolute;left:70px;right:70px;top:760px;padding:34px;border-radius:44px;background:#2A2C2D"><div style="font:700 34px J;color:#fff;margin-bottom:22px">Cette semaine</div><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:14px">{c}</div></div>'
SC=[
# 0 accroche
(0,4.6,NOIR,f'''{past("Si j'étais prothésiste ongulaire",0.1,300,dk=True)}
<div data-in="0.35" data-fx="pop" style="position:absolute;left:0;right:0;top:470px;text-align:center;font:700 430px/1 J;letter-spacing:-.06em;color:#F3E2C9" data-count="0,17,0.5,1.5">0</div>
<div data-in="0.7" data-fx="up" style="position:absolute;left:0;right:0;top:930px;text-align:center;font:600 54px J;letter-spacing:.16em;color:rgba(255,255,255,.75)">RDV / AN</div>
<div data-in="1.9" data-fx="pop" style="position:absolute;left:0;right:0;top:1040px;text-align:center"><span style="display:inline-block;padding:12px 24px;border-radius:999px;border:2px solid rgba(255,255,255,.35);color:rgba(255,255,255,.8);font:600 24px J;letter-spacing:.08em;text-transform:uppercase">1 client · exemple : un remplissage toutes les 3 semaines</span></div>'''),
# 1 le problème
(4.6,11.2,BE,f'''{past("Aujourd'hui",4.7,260)}
{bulle("Coucou, t'as une place samedi ?",5.0,400,h="23:04")}
{bulle("Oui ! 10 h ça te va ?",6.9,640,moi=True,h="Le lendemain, 9:12")}
{bulle("Ah mince, j'ai déjà pris ailleurs…",8.7,880,h="9:40")}'''),
# 2 ce que je ferais
(11.2,13.6,RO,f'''{past("Ce que je ferais",11.3,520,c=FRAMB)}
<div style="position:absolute;left:0;right:0;top:680px;display:flex;justify-content:center;gap:34px">{"".join(f'<div data-in="{11.6+i*0.25}" data-fx="pop" style="width:230px;height:230px;border-radius:60px;background:{NOIR};color:#fff;font:700 140px/230px J;text-align:center">{i+1}</div>' for i in range(3))}</div>'''),
# 3 lien bio
(13.6,20.2,BE,f'''{gros(1,13.7,FRAMB)}<div data-in="13.9" data-fx="up" style="position:absolute;left:250px;top:268px;font:500 58px/1.1 J;letter-spacing:-.03em;color:{NOIR}">Mon lien de réservation,<br>{hl("dans ma bio.")}</div>
<div data-in="14.3" data-fx="up" style="position:absolute;left:258px;top:470px">{tel(PAGE,540)}</div>
<div style="position:absolute;left:0;right:0;top:1230px;bottom:0;background:linear-gradient(180deg,rgba(246,242,236,0),{BE} 110px)"></div>
{notif("Nouveau rendez-vous · 23:04","Pose complète, demain à 10:00",16.6,top=610).replace("left:70px;right:70px","left:50px;right:50px")}'''),
# 4 rappel
(20.2,26.4,NOIR,f'''{gros(2,20.3,FRAMB)}<div data-in="20.5" data-fx="up" style="position:absolute;left:250px;top:268px;font:500 58px/1.1 J;letter-spacing:-.03em;color:#fff">Le rappel part<br>{hl("tout seul.",FRAMB)}</div>
{notif("Rappel envoyé","C'est demain, mardi à 14:00",21.3,dk=False,top=520)}
{agenda(22.6)}'''),
# 5 acompte
(26.4,31.6,RO,f'''{gros(3,26.5,NOIR)}<div data-in="26.7" data-fx="up" style="position:absolute;left:250px;top:268px;font:500 58px/1.1 J;letter-spacing:-.03em;color:{NOIR}">Un acompte,<br>{hl("à la réservation.","#fff")}</div>
{notif("Acompte reçu","Soin visage éclat, samedi à 11:00",27.5,top=560)}
<div data-in="28.6" data-fx="pop" style="position:absolute;left:0;right:0;top:800px;text-align:center"><div style="display:inline-block;width:300px;height:300px;border-radius:50%;background:#fff;box-shadow:0 20px 60px rgba(163,69,91,.18)"><svg viewBox="0 0 100 100" width="300" height="300"><path d="M30 52 L45 66 L72 36" fill="none" stroke="{FRAMB}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
{past("Dès la formule Pro+",29.2,1160)}'''),
# 6 gratuit
(31.6,35.4,BE,f'''{titre("Gratuit pour<br>"+hl("commencer."),31.8,520,sz=136)}
<div data-in="32.8" data-fx="up" style="position:absolute;left:70px;top:900px;font:400 54px/1.3 J;color:#5E5A57">0 % de commission Gloova.</div>'''),
# 7 fin
(35.4,41.0,NOIR,f'''<div data-in="35.6" data-fx="up" style="position:absolute;left:70px;right:70px;top:430px;text-align:center;font:500 112px/1.05 J;letter-spacing:-.045em;color:#fff">Envoie ça à<br><span style="color:{ROSEV}">ta prothésiste.</span></div>
<div data-in="37.0" data-fx="pop" style="position:absolute;left:90px;right:90px;top:800px;padding:44px;border-radius:48px;background:#2A2C2D;text-align:center;color:#fff"><div style="font:400 44px/1.3 J;color:rgba(255,255,255,.75)">Et si c'est toi, commente</div><div style="margin:22px 0;font:700 100px J;letter-spacing:.02em;color:{ROSEV}">AGENDA</div><div style="font:400 44px/1.3 J;color:rgba(255,255,255,.75)">On crée tes prestations pour toi.</div></div>
<div data-in="38.0" data-fx="up" style="position:absolute;left:0;right:0;top:1270px;display:flex;justify-content:center;align-items:center;gap:16px"><img src="{FN}" style="height:60px;filter:invert(1)"><span style="font:800 56px J;letter-spacing:-.03em;color:#fff">Gloova</span></div>'''),
]
# sous-titres : (début, fin, phrase)
ST=[(0.2,2.0,"Si j'étais prothésiste ongulaire,"),(2.0,3.6,"chaque client me prendrait 17 rendez-vous par an."),(3.6,4.6,"Sans un seul message."),
(4.8,6.8,"Ton client t'écrit à 23 h."),(6.8,8.6,"Tu réponds le lendemain."),(8.6,11.0,"Il a déjà réservé ailleurs."),
(11.3,13.5,"Moi, je ferais trois choses."),
(13.8,16.4,"Un. Mon lien de réservation dans ma bio."),(16.5,20.0,"Il réserve seul. Même à 23 h."),
(20.4,22.6,"Deux. Le rappel part tout seul, la veille."),(22.7,26.2,"Et l'agenda reste plein."),
(26.6,29.0,"Trois. Un acompte à la réservation."),(29.1,31.4,"Il s'engage avant de venir."),
(31.8,35.2,"Et c'est gratuit pour commencer."),
(35.6,38.0,"Envoie ça à ta prothésiste."),(38.1,40.8,"Ou commente AGENDA.")]
DUR=41.0
def html(sub=True):
    secs=''.join(f'<section data-s="{s}" data-e="{e}" data-dk="{1 if bg==NOIR else 0}" style="position:absolute;inset:0;background:{bg};overflow:hidden">{b}</section>' for s,e,bg,b in SC)
    return f'''<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{NOIR};font-family:J}}#st{{position:absolute;left:60px;right:60px;top:1410px;text-align:center;font:600 50px/1.25 J;letter-spacing:-.01em;z-index:9}}</style></head><body>{secs}<div id="st"></div>
<script>const ST={json.dumps(ST if sub else [])};const c=(x)=>Math.max(0,Math.min(1,x));const eo=p=>1-Math.pow(1-p,3);const back=p=>{{const k=1.70158;return 1+(k+1)*Math.pow(p-1,3)+k*Math.pow(p-1,2)}};
function seek(t,tau){{let dk=0;document.querySelectorAll('section').forEach(s=>{{const a=+s.dataset.s,b=+s.dataset.e;const on=t>=a&&t<b;s.style.display=on?'block':'none';if(on){{dk=+s.dataset.dk;s.style.opacity=eo(c((t-a)/0.25));s.style.transform='scale('+(1+0.025*(t-a)/(b-a))+')'}}}});
document.querySelectorAll('[data-in]').forEach(e=>{{const p=c((t-(+e.dataset.in))/0.5),q=eo(p),fx=e.dataset.fx;e.style.opacity=c(p*2.5);
if(fx=='up')e.style.transform='translateY('+(1-q)*60+'px)';if(fx=='drop')e.style.transform='translateY('+(q-1)*120+'px)';if(fx=='pop')e.style.transform='scale('+(p<=0?0.6:0.6+0.4*back(p))+')';}});
document.querySelectorAll('[data-count]').forEach(e=>{{const [a,b,s,d]=e.dataset.count.split(',').map(Number);e.textContent=Math.round(a+(b-a)*eo(c((t-s)/d)))}});
const st=document.getElementById('st');const L=window.STA||ST,T=window.STA?tau:t;const cur=L.find(x=>T>=x[0]&&T<x[1]+(window.STA?0.12:0));if(!cur){{st.innerHTML='';return}}
const w=cur[2].split(' ');const n=Math.min(w.length,Math.floor((T-cur[0])/(window.STA?(cur[1]-cur[0])/w.length:Math.min(0.28,(cur[1]-cur[0])*0.7/w.length)))+1);
st.style.color=dk?'#fff':'{NOIR}';st.innerHTML=w.map((x,i)=>'<span style="opacity:'+(i<n?1:0)+';'+(i==n-1?'color:'+(dk?'{ROSEV}':'{FRAMB}'):'')+'">'+x+'</span>').join(' ');}}</script></body></html>'''
def warp(align):
    a=json.load(open(align))
    if 'anchors' in a: pts=[tuple(x) for x in a['anchors']]+[(a['anchors'][-1][0]+1.0,DUR)]
    elif 'va' in a: pts=[(a['st'][i],a['va'][i]) for i in range(len(a['va']))]+[(a['en'][-1],a['vend']),(a['en'][-1]+1.0,DUR)]
    else: pts=[(0,0)]+[(a['st'][i],ST[i][0]) for i in range(len(ST))]+[(a['en'][-1],ST[-1][1]),(a['en'][-1]+0.9,DUR)]
    q=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        q.append((x0,y0))
        if x1-x0>0.3 and (y1-y0)/(x1-x0)<0.7 and y1-y0>0.02: q.append((x0+(y1-y0-0.01),y1-0.01))
    pts=q+[pts[-1]]
    def f(tau):
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            if tau<=x1: return y0+(y1-y0)*(tau-x0)/max(1e-6,x1-x0)
        return DUR
    return f,pts[-1][0]
async def run(out,musique='elan',images=None,sub=True,voix=None,align=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(html(sub)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        if images:
            for t in images:
                await pg.evaluate(f'seek({t})'); await pg.screenshot(path=f'/tmp/rm/i{t}.jpg',type='jpeg',quality=85)
            await b.close(); return
        f=(lambda x:x); D=DUR
        if voix:
            f,D=warp(align); a_=json.load(open(align))
            if 'S' in a_: await pg.evaluate('x=>{window.STA=x}',[[a_['st'][i],a_['en'][i],a_['S'][i]] for i in range(len(a_['S']))])
        au=['-stream_loop','-1','-i',f'{R}outil/videos/music/{musique}.m4a']
        if voix and musique=='aucune': au=['-i',voix,'-map','0:v','-map','1:a']
        elif voix: au+=['-i',voix,'-filter_complex',f'[1:a]volume=0.22,afade=t=in:d=0.5,afade=t=out:st={D-1.5}:d=1.5[m];[2:a]volume=1.0[v];[m][v]amix=inputs=2:duration=first:normalize=0[a]','-map','0:v','-map','[a]']
        else: au+=['-af',f'afade=t=in:d=0.5,afade=t=out:st={DUR-1.5}:d=1.5,volume=0.8']
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-']+au+['-t',str(D),'-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(int(D*30)):
            await pg.evaluate(f'seek({f(i/30)},{i/30})'); 
            try: ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            except BrokenPipeError: break
        try: ff.stdin.close()
        except BrokenPipeError: pass
        ff.wait(); await b.close()
        if ff.returncode==0: os.replace(out+'.tmp.mp4',out)
if __name__=='__main__':
    os.makedirs('/tmp/rm',exist_ok=True); a=sys.argv
    mus=a[a.index('--musique')+1] if '--musique' in a else 'elan'
    imgs=[float(x) for x in a[a.index('--images')+1].split(',')] if '--images' in a else None
    vx=a[a.index('--voix')+1] if '--voix' in a else None
    asyncio.run(run(a[1],mus,imgs,True,vx,vx.replace('.wav','.json') if vx else None))
