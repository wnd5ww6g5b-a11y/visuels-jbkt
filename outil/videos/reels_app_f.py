"""3 reels Instagram (9:16, 30 i/s) qui présentent la nouvelle app Gloova. Téléphone fixe (pas de zoom), coupes franches sur le temps (120 bpm), bruitages d'apparition sans souffle."""
import asyncio, base64, os, subprocess, json, numpy as np, wave
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; A=R+'/outil/assets'; I=R+'/banque/ecrans-app-F/1-iphone/'; C=R+'/banque/ecrans-app-F/3-iphone-couleurs/'
OUT=R+'/videos/gloova/reels-app-f'; os.makedirs(OUT,exist_ok=True); FPS=30
def b64(p):
    m='image/png' if p.endswith('png') else ('font/woff2' if p.endswith('woff2') else 'image/jpeg')
    return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2')})}}" for w in (500,700,800))
FN=b64(A+'/logos/gloova-fleur-noire.png')
NUIT,CREME,ROSE,NOIR='#11131A','#F4F1EE','#F3E2E0','#1D1F20'
# segments : (début, fin, type, fond, texte, image)
REELS={
'reel-app-tour':[
 (0,2,'big',NUIT,"Ton app Gloova<br>a <span style='color:#F4B6C2'>changé</span>&nbsp;👀",None),
 (2,3,'tel',CREME,"Ton salon, <span class=a>dès l'ouverture</span>",I+'02-accueil.png'),
 (3,4,'tel',CREME,"Ton agenda <span class=a>du jour</span>",I+'04-agenda-jour.png'),
 (4,5,'tel',CREME,"…de la <span class=a>semaine</span>",I+'05-agenda-semaine.png'),
 (5,6,'tel',ROSE,"Chaque rendez-vous, <span class=a>en détail</span>",I+'07-rendez-vous.png'),
 (6,7,'tel',ROSE,"Tes <span class=a>clientes</span>",I+'10-clientes.png'),
 (7,8,'tel',ROSE,"Leur <span class=a>fiche</span> complète",I+'11-fiche-cliente.png'),
 (8,9,'tel',CREME,"Tes <span class=a>finances</span> du mois",I+'17-finances.png'),
 (9,10,'tel',CREME,"La <span class=a>liste d'attente</span>",I+'22-liste-attente.png'),
 (10,11,'tel',CREME,"Les <span class=a>cartes cadeaux</span>",I+'24-cadeaux.png'),
 (11,12,'tel',ROSE,"Et l'app à <span class=a>ta couleur</span>",I+'28-couleurs-de-l-app.png'),
 (12,15,'cta',CREME,"",None)],
'reel-app-journee':[
 (0,2,'big',NUIT,"Le matin, tu jongles entre <span style='color:#F4B6C2'>3&nbsp;applis</span>&nbsp;?",None),
 (2,3,'big','#F4B6C2',"Une seule suffit.",None),
 (3,5,'tel',CREME,"Ta journée <span class=a>d'un coup d'œil</span>",I+'02-accueil.png'),
 (5,7,'tel',CREME,"Ton agenda, <span class=a>clair</span>",I+'04-agenda-jour.png'),
 (7,9,'tel',ROSE,"Les <span class=a>allergies</span>, avant le soin",I+'07-rendez-vous.png'),
 (9,11,'tel',NUIT,"Une <span class=a>notif</span> à chaque réservation",I+'27-ecran-verrouille.png'),
 (11,14,'cta',CREME,"",None)],
'reel-app-couleur':[
 (0,2,'big',NUIT,"Ton institut a son style.<br>Ton app <span style='color:#F4B6C2'>aussi</span>.",None)]+
 [(2+i*.5,2.5+i*.5,'tel',CREME,"<span class=a>"+n+"</span>",C+'accueil-'+f+'.png') for i,(n,f) in enumerate(
  [('Bordeaux','bordeaux'),('Noir','noir'),('Bleu nuit','bleu-nuit'),('Vert sapin','vert-sapin'),('Chocolat','chocolat'),('Prune','prune'),('Framboise','framboise'),('Bordeaux','bordeaux'),('Noir','noir'),('Bleu nuit','bleu-nuit'),('Vert sapin','vert-sapin'),('Chocolat','chocolat'),('Prune','prune'),('Framboise','framboise')])]+
 [(9,11,'tel',ROSE,"7 couleurs, <span class=a>à toi de choisir</span>",I+'28-couleurs-de-l-app.png'),(11,14,'cta',CREME,"",None)],
}
def html(segs):
    imgs={}; S=[]
    for a,b,typ,bg,txt,img in segs:
        k=None
        if img: k=os.path.basename(os.path.dirname(img))+os.path.basename(img); imgs[k]=b64(img)
        S.append(dict(a=a,b=b,t=typ,bg=bg,x=txt,k=k))
    tags=''.join(f'<img id="i_{k}" src="{v}" style="display:none;width:560px">' for k,v in imgs.items())
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:J;position:relative}}
#big{{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;align-items:center;font:800 128px/1.04 J;letter-spacing:-.045em}}
#ti{{position:absolute;left:80px;right:80px;top:200px;font:800 100px/1.04 J;letter-spacing:-.04em}}
.a{{color:#A3455B}} .dk .a{{color:#F4B6C2}}
#tel{{position:absolute;left:240px;top:600px;width:600px;border-radius:96px;background:#1D1F20;padding:20px;box-shadow:0 50px 100px rgba(0,0,0,.25)}}
#scr{{width:560px;height:1212px;border-radius:78px;overflow:hidden;background:#fff}}
#fic{{position:absolute;left:80px;top:520px;font:500 26px J}}
#cta{{position:absolute;inset:0;display:none}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0}}
</style></head><body><div id="big"></div><div id="ti"></div><div id="fic">Écran de l'app, données fictives</div>
<div id="tel"><div id="scr"></div></div>
<div id="cta"><div style="position:absolute;left:0;right:0;top:560px;display:flex;justify-content:center;align-items:center;gap:26px"><img src="{FN}" style="height:120px"><span style="font:800 110px J;letter-spacing:-.04em;color:#1D1F20">Gloova</span></div>
<div id="e" style="position:absolute;left:0;right:0;top:790px;text-align:center;font:800 92px/1.08 J;letter-spacing:-.04em;color:#1D1F20">Mets ton app à jour.<br><span style="color:#A3455B">Pas encore sur Gloova&nbsp;?</span></div>
<div id="c" style="position:absolute;left:0;right:0;top:1100px;display:flex;justify-content:center"><div style="display:inline-flex;align-items:center;height:130px;padding:0 60px;border-radius:999px;background:#1D1F20;color:#fff;font:800 50px J">Essai gratuit · lien en bio</div></div></div>
<div id="hid" style="display:none">{tags}</div><div id="flash"></div>
<script>
const S={json.dumps(S)};
const cl=x=>Math.min(Math.max(x,0),1), ease=x=>1-Math.pow(1-cl(x),3);
const pop=(el,t,t0,d=.14)=>{{const k=ease((t-t0)/d);el.style.transform=`scale(${{.7+.3*k+(k<1?.08*Math.sin(k*Math.PI):0)}})`;el.style.transformOrigin='left center';}};
let cur=-1;
function setT(t){{
 let i=S.findIndex(s=>t>=s.a&&t<s.b); if(i<0) i=S.length-1; const s=S[i];
 document.body.style.background=s.bg; const dk=(s.bg=='{NUIT}');
 document.body.className=dk?'dk':'';
 const big=document.getElementById('big'), ti=document.getElementById('ti'), tel=document.getElementById('tel'), fic=document.getElementById('fic'), cta=document.getElementById('cta');
 big.style.display=s.t=='big'?'flex':'none'; ti.style.display=s.t=='tel'?'block':'none'; tel.style.display=s.t=='tel'?'block':'none'; fic.style.display=s.t=='tel'?'block':'none'; cta.style.display=s.t=='cta'?'block':'none';
 big.style.color=dk?'#fff':'#1D1F20'; ti.style.color=dk?'#fff':'#1D1F20'; fic.style.color=dk?'rgba(255,255,255,.5)':'#8A8580';
 if(i!==cur){{cur=i; if(s.t=='big') big.innerHTML='<div>'+s.x+'</div>'; if(s.t=='tel'){{ti.innerHTML=s.x; const sc=document.getElementById('scr'); sc.innerHTML=''; const im=document.getElementById('i_'+s.k).cloneNode(); im.style.display='block'; im.removeAttribute('id'); sc.appendChild(im);}}}}
 if(s.t=='big') pop(big,t,s.a,.16); if(s.t=='tel') pop(ti,t,s.a,.12);
 if(s.t=='cta'){{const e=document.getElementById('e'),c=document.getElementById('c'); e.style.opacity=t<s.a+.1?0:1; c.style.opacity=t<s.a+.6?0:1; const bt=(t-s.a-.6)%.5; c.style.transform=`scale(${{t<s.a+.6?1:1+.05*Math.max(0,1-bt/.2)}})`;}}
 let f=0; for(const x of S.filter(z=>z.t!='tel'||z.a==S.find(y=>y.t=='tel').a).map(z=>z.a)) if(x>0&&t>=x&&t<x+.1) f=.5*(1-(t-x)/.1); document.getElementById('flash').style.opacity=f;
}}
</script></body></html>"""
def audio(segs,path,dur,sr=44100):
    n=int(dur*sr); out=np.zeros(n); tt=lambda d: np.arange(int(d*sr))/sr
    def add(sig,t,g=1):
        i=int(t*sr); e=min(n,i+len(sig))
        if i<n: out[i:e]+=g*sig[:e-i]
    x=tt(.7); ding=(np.sin(2*np.pi*1318*x)+.5*np.sin(2*np.pi*1976*x))*np.exp(-x*7)*.3
    x=tt(.1); pop=np.sin(2*np.pi*(500+1400*x/.1)*x)*np.exp(-x*35)*.3
    x=tt(.9); boom=np.sin(2*np.pi*(38+60*np.exp(-x*6))*x)*np.exp(-x*3)
    x=tt(.05); tick=np.sin(2*np.pi*1500*x)*np.exp(-x*90)*.22
    first=True
    for a,b,typ,bg,txt,img in segs:
        if typ=='big': add(ding if a==0 else pop,a+ (0.05 if a==0 else 0)); add(boom,a,.5 if a==0 else .8)
        elif typ=='tel': add(boom,a,.9) if first else add(tick if b-a<=.5 else pop,a); first=False
        else: add(boom,a,.8); add(pop,a+.1); add(pop,a+.6)
    out[int((dur-.3)*sr):]*=np.linspace(1,0,n-int((dur-.3)*sr))
    out=np.tanh(out*1.2); out=out/np.max(np.abs(out))*.9
    with wave.open(path,'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes())
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch()
        for name,segs in REELS.items():
            dur=segs[-1][1]; fr=f'/home/claude/fr_{name}'; os.makedirs(fr,exist_ok=True)
            pg=await br.new_page(viewport={'width':1080,'height':1920}); await pg.set_content(html(segs)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            for i in range(int(dur*FPS)):
                await pg.evaluate(f'setT({i/FPS})'); await pg.screenshot(path=f'{fr}/f{i:04d}.jpg',type='jpeg',quality=90)
            await pg.close(); audio(segs,f'/home/claude/{name}.wav',dur)
            tmp=f'{OUT}/{name}.tmp.mp4'
            subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/f%04d.jpg','-i',f'/home/claude/{name}.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',tmp],check=True)
            os.replace(tmp,f'{OUT}/{name}.mp4')
        await br.close()
asyncio.run(main())
