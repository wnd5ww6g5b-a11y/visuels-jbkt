"""Prototypes TikTok plus « natifs » : conversation qui s'anime, notifications, sous-titres mot à mot, coups de zoom."""
import asyncio, base64, os, json, subprocess, wave, sys, numpy as np
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; A=R+'/outil/assets'; O=R+'/tiktok/natif'; FPS=30
def b64(p):
    m='image/png' if p.endswith('png') else ('font/woff2' if p.endswith('woff2') else 'image/jpeg')
    return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2')})}}" for w in (500,700,800))
FW=b64(A+'/logos/gloova-fleur-blanche.png'); FN=b64(A+'/logos/gloova-fleur-noire.png')
TEL=b64(R+"/banque/photos-unsplash/tt/tel-lit.jpg"); LIT=b64(R+'/banque/photos-unsplash/tt/lit-nuit.jpg')
BASE=f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:J;position:relative}}
.cap{{position:absolute;left:70px;right:70px;top:300px;text-align:center;z-index:20}}
.cap span{{display:inline;background:#fff;color:#111;font:800 68px/1.45 J;padding:.06em .25em;border-radius:.16em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.w{{opacity:0;display:inline-block}}
.bub{{max-width:780px;padding:30px 40px;border-radius:50px;font:500 52px/1.3 J;margin:16px 0;opacity:0;transform-origin:left bottom}}
.in{{background:#2C2C2E;color:#fff;border-bottom-left-radius:12px}}
.out{{background:#F4B6C2;color:#1D1F20;margin-left:auto;border-bottom-right-radius:12px;transform-origin:right bottom}}
#fl{{position:absolute;inset:0;background:#fff;opacity:0;z-index:50}}
</style></head><body>"""
# ---------- Prototype 1 : POV 23 h 47, conversation ----------
P1=BASE+f"""
<div id="world" style="position:absolute;inset:0">
 <div id="s1" style="position:absolute;inset:0"><img src="{LIT}" id="bg1" style="position:absolute;inset:-5%;width:110%;height:110%;object-fit:cover;filter:brightness(.55)"></div>
 <div id="notif" style="position:absolute;left:60px;right:60px;top:820px;padding:30px 34px;border-radius:40px;background:rgba(40,40,42,.92);color:#fff;display:flex;gap:24px;align-items:center;opacity:0;z-index:5">
   <div style="width:84px;height:84px;border-radius:22px;background:#6E6E73;display:flex;align-items:center;justify-content:center;font:800 40px J">I</div>
   <div style="flex:1"><div style="display:flex;justify-content:space-between;font:700 34px J"><span>Inès (cliente)</span><span style="font:500 28px J;opacity:.6">23:47</span></div><div style="font:500 34px/1.3 J;opacity:.85;margin-top:6px">Coucou 😊 t'aurais une place demain…</div></div></div>
 <div id="s2" style="position:absolute;inset:0;background:#000;opacity:0">
   <div style="position:absolute;left:0;right:0;top:0;height:220px;background:#1C1C1E;display:flex;align-items:flex-end;padding:0 50px 30px;gap:24px;color:#fff">
     <div style="width:88px;height:88px;border-radius:50%;background:#6E6E73;display:flex;align-items:center;justify-content:center;font:800 40px J">I</div><div><div style="font:700 40px J">Inès</div><div style="font:500 28px J;opacity:.55">cliente · en ligne</div></div></div>
   <div id="chat" style="position:absolute;left:50px;right:50px;bottom:300px">
     <div class="bub in" id="m1">Coucou 😊</div>
     <div class="bub in" id="m2">t'aurais une place demain 8 h ?</div>
     <div class="bub in" id="m3">c'est pour un soin visage</div>
     <div class="bub in" id="m4">stp 🙏🙏🙏</div>
     <div class="bub in" id="typ" style="width:150px;font-size:60px;line-height:.6;letter-spacing:6px">•••</div>
     <div class="bub out" id="r1">Je regarde demain matin et je te dis 😴</div>
     <div class="bub in" id="m5">ah ok 😕 je vais voir ailleurs alors</div>
   </div></div>
 <div id="s3" style="position:absolute;inset:0;background:#1D1F20;opacity:0;display:flex;align-items:center;justify-content:center">
   <div id="t3" style="font:800 150px/1 J;color:#fff;letter-spacing:-.03em">Ou alors…</div></div>
 <div id="s4" style="position:absolute;inset:0;background:#000;opacity:0">
   <img src="{TEL}" id="bg4" style="position:absolute;inset:-5%;width:110%;height:110%;object-fit:cover;filter:brightness(.5)">
   <div id="clock" style="position:absolute;left:0;right:0;top:560px;text-align:center;color:#fff;font:300 210px/1 J;letter-spacing:-.02em;opacity:.9">23:48</div>
   <div id="notif2" style="position:absolute;left:60px;right:60px;top:860px;padding:30px 34px;border-radius:40px;background:rgba(246,242,238,.97);color:#1D1F20;display:flex;gap:24px;align-items:center;opacity:0;box-shadow:0 20px 60px rgba(0,0,0,.4)">
     <div style="width:84px;height:84px;border-radius:22px;background:#1D1F20;display:flex;align-items:center;justify-content:center"><img src="{FW}" style="height:48px"></div>
     <div style="flex:1"><div style="display:flex;justify-content:space-between;font:700 36px J"><span>Nouvelle réservation</span><span style="font:500 28px J;opacity:.6">maintenant</span></div><div style="font:500 36px/1.3 J;opacity:.85;margin-top:6px">Inès · Soin visage · demain 8:00</div></div></div>
   <div style="position:absolute;left:0;right:0;bottom:200px;text-align:center;color:rgba(255,255,255,.5);font:500 24px J">Exemple fictif</div></div>
 <div id="s5" style="position:absolute;inset:0;background:#1D1F20;opacity:0">
   <div id="e1" style="position:absolute;left:0;right:0;top:640px;text-align:center;color:#fff;font:800 70px/1.25 J">Et toi tu dors 😴</div>
   <div id="e2" style="position:absolute;left:0;right:0;top:900px;display:flex;justify-content:center;align-items:center;gap:26px"><img src="{FW}" style="height:132px"><span style="font:800 128px J;letter-spacing:-.04em;color:#fff">Gloova</span></div>
   <div id="e3" style="position:absolute;left:0;right:0;top:1120px;text-align:center"><span style="display:inline;background:#F4B6C2;color:#1D1F20;font:800 60px/1.4 J;padding:.06em .3em;border-radius:.16em">lien en bio 👆</span></div></div>
</div>
<div class="cap" id="cap"></div><div id="fl"></div>
<script>
const CAPS=[[0,2.6,"POV : t'es ENFIN au lit"],[2.6,7.8,"et ta cliente t'écrit 🙃"],[7.8,9.6,"résultat : elle réserve ailleurs 💀"],[10.6,14.6,"elle réserve seule, via ton lien en bio 🙌"]];
const cl=x=>Math.min(Math.max(x,0),1), eo=x=>1-Math.pow(1-cl(x),3), bo=x=>{{x=cl(x);return 1+Math.sin(x*Math.PI)*.15*(1-x)}};
function show(id,t0,t){{const e=document.getElementById(id); const k=cl((t-t0)/.18); e.style.opacity=k>0?1:0; e.style.transform=`scale(${{(.5+.5*eo(k))*(k<1?bo(k):1)}})`;}}
function hide(id,t0,t){{if(t>=t0)document.getElementById(id).style.display='none'}}
let capKey='';
function setT(t){{
 const sc=(id,a,b)=>document.getElementById(id).style.opacity=(t>=a&&t<b)?1:0;
 sc('s1',0,2.6); sc('s2',2.6,9.6); sc('s3',9.6,10.6); sc('s4',10.6,14.6); sc('s5',14.6,99);
 // photo qui bouge + notif qui vibre
 document.getElementById('bg1').style.transform=`scale(${{1+.05*t/2.6}})`;
 const n=document.getElementById('notif'); const k=cl((t-.9)/.25); n.style.opacity=(t<2.6&&k>0)?1:0; n.style.transform=`translateY(${{(1-eo(k))*-200}}px) translateX(${{t>1.15&&t<1.7?Math.sin(t*120)*12:0}}px)`;
 // conversation
 [['m1',3.0],['m2',3.6],['m3',4.3],['m4',5.0]].forEach(([i,a])=>show(i,a,t));
 const ty=document.getElementById('typ'); ty.style.display=(t>=5.7&&t<6.6)?'block':'none'; if(t>=5.7) {{ty.style.opacity=1; ty.innerText='•••'.slice(0,1+Math.floor((t*6)%3));}}
 show('r1',6.6,t); show('m5',8.0,t);
 // ou alors (punch)
 const t3=document.getElementById('t3'); const k3=cl((t-9.6)/.2); t3.style.transform=`scale(${{2.2-1.2*eo(k3)}})`;
 document.getElementById('bg4').style.transform=`scale(${{1+.05*cl((t-10.6)/4)}})`;
 const n2=document.getElementById('notif2'); const k2=cl((t-11.6)/.25); n2.style.opacity=k2>0?1:0; n2.style.transform=`translateY(${{(1-eo(k2))*-260}}px) translateX(${{t>11.85&&t<12.4?Math.sin(t*120)*12:0}}px)`;
 show('e1',14.75,t); show('e2',15.4,t); show('e3',15.9,t);
 // coups de zoom sur le monde aux moments forts
 let z=1; [[1.0,.25],[5.0,.2],[8.0,.2],[11.6,.25]].forEach(([a,d])=>{{if(t>=a&&t<a+d) z=1+.05*(1-(t-a)/d)}}); document.getElementById('world').style.transform=`scale(${{z}})`;
 // sous-titres mot à mot
 const c=CAPS.find(c=>t>=c[0]&&t<c[1]); const cap=document.getElementById('cap');
 if(!c){{cap.innerHTML='';capKey='';}} else {{ if(capKey!==c[2]){{capKey=c[2]; cap.innerHTML='<span>'+c[2].split(' ').map(w=>'<b class="w" style="font-weight:800">'+w+'</b>').join(' ')+'</span>';}}
   cap.querySelectorAll('.w').forEach((w,i)=>{{const kk=cl((t-c[0]-i*.11)/.12); w.style.opacity=kk>0?1:0; w.style.transform=`scale(${{.6+.4*eo(kk)}})`;}});}}
 const cuts=[2.6,9.6,10.6,14.6]; let f=0; cuts.forEach(x=>{{if(t>=x&&t<x+.08)f=.4*(1-(t-x)/.08)}}); document.getElementById('fl').style.opacity=f;
}}
</script></body></html>"""
EV1={'dur':17.2,'boom':[0,9.6],'notif':[1.0,11.6],'msg_in':[3.0,3.6,4.3,5.0,8.0],'msg_out':[6.6],'typing':(5.7,6.6),'cut':[2.6,10.6,14.6],'pop':[14.75,15.4],'ding':15.9,'word':[]}
def audio(ev,path):
    sr=44100; n=int(ev['dur']*sr); a=np.zeros(n); T=lambda d: np.arange(int(d*sr))/sr
    def add(s,t,g=1):
        k=int(t*sr); e=min(n,k+len(s))
        if 0<=k<n: a[k:e]+=g*s[:e-k]
    x=T(.9); boom=np.sin(2*np.pi*(38+60*np.exp(-x*6))*x)*np.exp(-x*3)*.85
    x=T(.12); thud=np.sin(2*np.pi*(90+120*np.exp(-x*30))*x)*np.exp(-x*25)*.6
    x=T(.1); pop=np.sin(2*np.pi*(500+1400*x/.1)*x)*np.exp(-x*35)*.3
    x=T(.8); ding=(np.sin(2*np.pi*1318*x)+.5*np.sin(2*np.pi*1976*x))*np.exp(-x*6)*.3
    x=T(.16); min_=np.concatenate([np.sin(2*np.pi*880*T(.07))*np.exp(-T(.07)*30),np.sin(2*np.pi*1320*T(.09))*np.exp(-T(.09)*25)])*.3  # message reçu
    mout=np.concatenate([np.sin(2*np.pi*1320*T(.06))*np.exp(-T(.06)*35),np.sin(2*np.pi*990*T(.08))*np.exp(-T(.08)*30)])*.25
    x=T(.5); buzz=np.sin(2*np.pi*150*x)*np.sign(np.sin(2*np.pi*22*x)).clip(0)*np.exp(-x*3)*.35  # vibreur
    x=T(.03); tap=np.sin(2*np.pi*2400*x)*np.exp(-x*150)*.12
    for t in ev['boom']: add(boom,t)
    for t in ev['cut']: add(thud,t,.7)
    for t in ev['notif']: add(buzz,t); add(min_,t+.05)
    for t in ev['msg_in']: add(min_,t)
    for t in ev['msg_out']: add(mout,t)
    a0,a1=ev['typing']; t=a0
    while t<a1: add(tap,t); t+=.11
    for t in ev['pop']: add(pop,t)
    add(ding,ev['ding'])
    a[int((ev['dur']-.3)*sr):]*=np.linspace(1,0,n-int((ev['dur']-.3)*sr))
    a=np.tanh(a*1.2); a=a/np.max(np.abs(a))*.9
    with wave.open(path,'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
async def render(name,html,ev,preview=None):
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        fr=f'/home/claude/ttp_{name}'; os.makedirs(fr,exist_ok=True)
        times=preview or [i/FPS for i in range(int(ev['dur']*FPS))]
        for i,t in enumerate(times):
            await pg.evaluate(f'setT({t})'); await pg.screenshot(path=f'{fr}/f{i:04d}.jpg',type='jpeg',quality=88)
        await br.close()
        if preview: return
        audio(ev,fr+'/a.wav'); tmp=f'{O}/{name}.tmp.mp4'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/f%04d.jpg','-i',fr+'/a.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',tmp],check=True)
        os.replace(tmp,f'{O}/{name}.mp4'); subprocess.run(['rm','-rf',fr])
if __name__=='__main__':
    if '--preview' in sys.argv: asyncio.run(render('pov-23h-v2',P1,EV1,[1.5,5.4,6.2,7.0,8.5,9.9,12.2,16.2]))
    else: asyncio.run(render('pov-23h-v2',P1,EV1))
