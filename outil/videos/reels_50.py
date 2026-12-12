"""6 reels (série 50) Instagram (9:16, 30 i/s) qui présentent la nouvelle app Gloova. Téléphone fixe (pas de zoom), coupes franches sur le temps (120 bpm), bruitages d'apparition sans souffle."""
import asyncio, base64, os, subprocess, json, numpy as np, wave
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; A=R+'/outil/assets'; I=R+'/banque/ecrans-app-F/1-iphone/'; C=R+'/banque/ecrans-app-F/3-iphone-couleurs/'
OUT=R+'/videos/gloova/reels-50'; os.makedirs(OUT,exist_ok=True); FPS=30
def b64(p):
    m='image/png' if p.endswith('png') else ('font/woff2' if p.endswith('woff2') else 'image/jpeg')
    return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2')})}}" for w in (500,700,800))
FN=b64(A+'/logos/gloova-fleur-noire.png')
NUIT,CREME,ROSE,NOIR='#1D1F20','#F6F2EE','#F3E2E0','#1D1F20'
# segments : (début, fin, type, fond, texte, image)
SITE='/home/claude/'
from PIL import Image as _I
def cs(name,y=0):
    out=f'/home/claude/crop_{name}_{y}.jpg'
    if not os.path.exists(out):
        _I.open(R+'/banque/site-gloova-D/2-site-telephone/'+name+'.jpg').crop((0,y,390,y+844)).resize((780,1688)).save(out,quality=94)
    return out
P="<span style='color:#F4B6C2'>"; E="</span>"
REELS={
'reel-annulation':[
 (0,2,'big',NUIT,f"Une annulation<br>à {P}9 h{E}&nbsp;?",None),
 (2,3,'big',ROSE,"Pas de panique.",None),
 (3,5,'tel',CREME,"Gloova te <span class=a>prévient</span>",I+'12-notifications.png'),
 (5,7,'tel',CREME,"Qui attend <span class=a>ce créneau</span>&nbsp;?",I+'22-liste-attente.png'),
 (7,9,'tel',NUIT,"Tu préviens <span class=a>en un clic</span>",I+'27-ecran-verrouille.png'),
 (9,12,'cta',CREME,"",None)],
'reel-creer-salon':[
 (0,2,'big',NUIT,f"Ton salon en ligne<br>en {P}3 étapes{E}.",None),
 (2,3.5,'tel',CREME,"1. <span class=a>Toi</span>",I+'01b-creer-mon-salon-1-vous.png'),
 (3.5,5,'tel',CREME,"2. Ton <span class=a>salon</span>",I+'01c-creer-mon-salon-2-votre-salon.png'),
 (5,6.5,'tel',CREME,"3. Tes <span class=a>prestations</span>",I+'01d-creer-mon-salon-3-prestations.png'),
 (6.5,8.5,'tel',ROSE,"C'est <span class=a>en ligne</span>&nbsp;!",I+'01e-creer-mon-salon-c-est-pret.png'),
 (8.5,11.5,'cta',CREME,"",None)],
'reel-cloture':[
 (0,2,'big',NUIT,f"18 h 59.<br>Tu fermes la {P}caisse{E}.",None),
 (2,4,'tel',CREME,"Ta caisse <span class=a>du jour</span>",I+'09-cloturer.png'),
 (4,6,'tel',CREME,"Ton <span class=a>bénéfice</span> du mois",I+'17-finances.png'),
 (6,8,'tel',ROSE,"Tes jours <span class=a>calmes</span>",I+'18-statistiques.png'),
 (8,9.5,'big',NUIT,f"Et tu rentres {P}chez toi{E}.",None),
 (9.5,12.5,'cta',CREME,"",None)],
'reel-allergies':[
 (0,2,'big',NUIT,f"Ta cliente a une {P}allergie{E}&nbsp;?",None),
 (2,3,'big',ROSE,"Tu le sais avant le soin.",None),
 (3,5,'tel',CREME,"Visible <span class=a>dès la réservation</span>",I+'08-nouveau-rdv.png'),
 (5,7,'tel',CREME,"L'alerte sur <span class=a>le rendez-vous</span>",I+'07-rendez-vous.png'),
 (7,9,'tel',ROSE,"Et sur <span class=a>sa fiche</span>",I+'11-fiche-cliente.png'),
 (9,12,'cta',CREME,"",None)],
'reel-site':[
 (0,2,'big',NUIT,f"Tes futurs clients te {P}cherchent{E}.",None),
 (2,4,'tel',CREME,"Ils trouvent <span class=a>ton salon</span>",cs('05-trouver-un-salon')),
 (4,6,'tel',CREME,"Ils voient <span class=a>ta page</span>",cs('06-page-salon')),
 (6,8,'tel',ROSE,"Ils <span class=a>réservent</span>",cs('06-page-salon',280)),
 (8,10,'tel',NUIT,"Toi, tu reçois <span class=a>une notif</span>",I+'27-ecran-verrouille.png'),
 (10,13,'cta',CREME,"",None)],
'reel-equipe':[
 (0,2,'big',NUIT,f"Ton équipe,<br>{P}enfin{E} organisée.",None),
 (2,4,'tel',CREME,"Chacun <span class=a>son agenda</span>",I+'19-equipe.png'),
 (4,6,'tel',CREME,"Tes <span class=a>horaires</span>",I+'20-horaires.png'),
 (6,8,'tel',ROSE,"Tes <span class=a>congés</span>",I+'21-fermetures.png'),
 (8,10,'tel',CREME,"Toute l'équipe <span class=a>d'un coup d'œil</span>",I+'05-agenda-semaine.png'),
 (10,13,'cta',CREME,"",None)],
}
def html(segs):
    imgs={}; S=[]
    for a,b,typ,bg,txt,img in segs:
        k=None
        if img: k=os.path.basename(os.path.dirname(img))+os.path.basename(img); imgs[k]=b64(img)
        S.append(dict(a=a,b=b,t=typ,bg=bg,x=txt,k=k,f=("Écran du site, données fictives" if img and 'crop_' in img else "Écran de l'app, données fictives")))
    tags=''.join(f'<img id="i_{k}" src="{v}" style="display:none;width:560px">' for k,v in imgs.items())
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:J;position:relative}}
#big{{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;align-items:center;font:500 128px/1.04 J;letter-spacing:-.045em}}
#ti{{position:absolute;left:80px;right:80px;top:200px;font:500 100px/1.04 J;letter-spacing:-.04em}}
.a{{color:#A3455B}} .dk .a{{color:#F4B6C2}}
#tel{{position:absolute;left:240px;top:600px;width:600px;border-radius:96px;background:#1D1F20;padding:20px;box-shadow:0 50px 100px rgba(0,0,0,.25)}}
#scr{{width:560px;height:1212px;border-radius:78px;overflow:hidden;background:#fff}}
#fic{{position:absolute;left:80px;top:520px;font:500 26px J}}
#cta{{position:absolute;inset:0;display:none}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0}}
</style></head><body><div id="big"></div><div id="ti"></div><div id="fic">Écran de l'app, données fictives</div>
<div id="tel"><div id="scr"></div></div>
<div id="cta"><div style="position:absolute;left:0;right:0;top:560px;display:flex;justify-content:center;align-items:center;gap:26px"><img src="{FN}" style="height:120px"><span style="font:500 110px J;letter-spacing:-.04em;color:#1D1F20">Gloova</span></div>
<div id="e" style="position:absolute;left:0;right:0;top:790px;text-align:center;font:500 92px/1.08 J;letter-spacing:-.04em;color:#1D1F20">Gratuit pour commencer.<br><span style="color:#A3455B">14 jours de Pro offerts.</span></div>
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
 if(i!==cur){{cur=i; if(s.t=='big') big.innerHTML='<div>'+s.x+'</div>'; if(s.t=='tel'){{ti.innerHTML=s.x; const sc=document.getElementById('scr'); sc.innerHTML=''; fic.textContent=s.f; const im=document.getElementById('i_'+s.k).cloneNode(); im.style.display='block'; im.removeAttribute('id'); sc.appendChild(im);}}}}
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
