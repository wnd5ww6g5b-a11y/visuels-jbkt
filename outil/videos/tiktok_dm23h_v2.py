"""TikTok Gloova v2, 16,5 s, 120 bpm : hook 3 DM, chute, mots sur le temps, démo qui défile dans le téléphone (sans zoom), notifs de nuit, fin rythmée."""
import asyncio, base64, os, subprocess, numpy as np, wave
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; A=R+'/outil/assets'; B=R+'/banque'
OUT=R+'/videos/gloova/tiktok-1212'; FR='/home/claude/frames_tt2'; os.makedirs(FR,exist_ok=True)
DUR=16.5; FPS=30
def b64(p):
    m='image/png' if p.endswith('png') else ('font/woff2' if p.endswith('woff2') else 'image/jpeg')
    return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2')})}}" for w in (500,700,800))
PS=b64(B+'/site-gloova-C/1-site/telephone/06-page-salon.jpg'); LOCK=b64(B+'/ecrans-app-F/1-iphone/27-ecran-verrouille.png')
FN=b64(A+'/logos/gloova-fleur-noire.png'); FB=b64(A+'/logos/gloova-fleur-blanche.png')
K=560/390
def notif(id_,h,l1,l2,top): return (f'<div id="{id_}" class="nt" style="top:{top}px"><div class="ic"><img src="{FB}" style="height:44px"></div>'
  f'<div style="flex:1"><div style="display:flex;justify-content:space-between;font:700 26px J;color:#1D1F20"><span>Gloova</span><span style="opacity:.5">{h}</span></div>'
  f'<div style="margin-top:4px;font:600 31px/1.25 J;color:#1D1F20">{l1}<br><span style="font-weight:500;opacity:.75">{l2}</span></div></div></div>')
HTML=f"""<html><head><style>{FONT}
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;font-family:J;position:relative}}
.sc{{position:absolute;inset:0;display:none}} .t{{position:absolute;left:80px;right:80px;font:800 104px/1.02 J;letter-spacing:-.04em}}
.b{{position:absolute;max-width:760px;padding:28px 38px;border-radius:44px;font:600 54px/1.25 J;box-shadow:0 20px 50px rgba(0,0,0,.3);opacity:0}}
.h{{display:block;margin-top:6px;font:500 28px J;opacity:.6;text-align:right}}
.tel{{position:absolute;left:240px;width:600px;border-radius:96px;background:#1D1F20;padding:20px;box-shadow:0 50px 100px rgba(0,0,0,.25)}}
.scr{{width:560px;height:1212px;border-radius:78px;overflow:hidden;position:relative;background:#fff}}
.big{{position:absolute;left:70px;right:70px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;text-align:center;font:800 170px/1 J;letter-spacing:-.05em}}
.nt{{position:absolute;left:150px;right:150px;padding:26px 30px;border-radius:38px;background:rgba(255,255,255,.96);display:flex;gap:22px;align-items:center;box-shadow:0 30px 60px rgba(0,0,0,.35);opacity:0}}
.ic{{width:84px;height:84px;border-radius:20px;background:#1D1F20;display:flex;align-items:center;justify-content:center;flex:none}}
.tap{{position:absolute;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;background:rgba(163,69,91,.35);border:5px solid #A3455B;opacity:0}}
.fic{{position:absolute;left:80px;font:500 26px J}}
</style></head><body>
<div class="sc" id="s1" style="background:#1D1F20">
 <div class="t" id="t1" style="top:240px;color:#fff;font-size:132px">Elle t'écrit à <span style="color:#F4B6C2">23&nbsp;h</span>…</div>
 <div class="b" id="b1" style="left:80px;top:720px;background:#2B2E38;color:#fff">T'as une dispo samedi&nbsp;? 🙏<span class="h">23:04</span></div>
 <div class="b" id="b2" style="left:80px;top:990px;background:#2B2E38;color:#fff">Tu fais les cils aussi&nbsp;?<span class="h">23:05</span></div>
 <div class="b" id="b3" style="left:80px;top:1230px;background:#2B2E38;color:#fff">C'est combien la pose&nbsp;? 💅<span class="h">23:05</span></div>
</div>
<div class="sc" id="s2" style="background:#1D1F20">
 <div class="t" id="t2" style="top:240px;color:#fff">Tu réponds le lendemain…</div>
 <div class="b" id="r1" style="right:80px;top:720px;background:#F4B6C2;color:#1D1F20">Coucou&nbsp;! Samedi 10&nbsp;h&nbsp;?<span class="h">08:12</span></div>
 <div class="b" id="r2" style="left:80px;top:990px;background:#2B2E38;color:#fff">Désolée, j'ai réservé ailleurs 😕<span class="h">08:15</span></div>
</div>
<div class="sc" id="s3" style="background:#F3E2E0"><div class="big" id="w3" style="color:#1D1F20"></div></div>
<div class="sc" id="s4" style="background:#F6F2EE">
 <div class="t" id="t4" style="top:200px;color:#1D1F20">Elle choisit…</div>
 <div class="fic" style="top:470px;color:#8A8580">Écran du site, données fictives</div>
 <div class="tel" style="top:560px"><div class="scr"><img id="ps" src="{PS}" style="position:absolute;left:0;top:0;width:560px">
  <div class="tap" id="tap"></div></div></div>
</div>
<div class="sc" id="s5" style="background:#1D1F20"><div class="big" id="w5" style="color:#fff;flex-direction:column;gap:30px"><div style="font-size:220px;color:#F4B6C2">✓</div><div>Réservé.</div></div></div>
<div class="sc" id="s6" style="background:#1D1F20">
 <div class="t" style="top:200px;color:#fff">Pendant que tu <span style="color:#F4B6C2">dors</span>&nbsp;😴</div>
 <div class="fic" style="top:470px;color:rgba(255,255,255,.5)">Écran de l'app, données fictives</div>
 <div class="tel" style="top:560px"><div class="scr"><img src="{LOCK}" style="width:560px"></div></div>
 {notif('n1','23:12','Nouveau rendez-vous','Samedi 10:00 · Pose gel',700)}
 {notif('n2','01:47','Nouveau rendez-vous','Mardi 14:00 · Soin visage',900)}
 {notif('n3','06:30','Nouveau rendez-vous','Jeudi 18:30 · Rehaussement de cils',1100)}
</div>
<div class="sc" id="s7" style="background:#1D1F20"><div class="big" id="w7" style="color:#fff;font-size:150px"></div></div>
<div class="sc" id="s8" style="background:#F6F2EE">
 <div style="position:absolute;left:0;right:0;top:520px;display:flex;justify-content:center;align-items:center;gap:26px"><img src="{FN}" style="height:120px"><span style="font:800 110px J;letter-spacing:-.04em;color:#1D1F20">Gloova</span></div>
 <div id="e8" style="position:absolute;left:0;right:0;top:760px;text-align:center;font:800 96px/1.05 J;letter-spacing:-.04em;color:#1D1F20">Essai gratuit.<br><span style="color:#A3455B">Dès 9,99&nbsp;€ / mois.</span></div>
 <div id="c8" style="position:absolute;left:0;right:0;top:1080px;display:flex;justify-content:center"><div style="display:inline-flex;align-items:center;height:130px;padding:0 60px;border-radius:999px;background:#1D1F20;color:#fff;font:800 54px J">gloova.fr · lien en bio</div></div>
</div>
<div id="flash" style="position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none"></div>
<script>
const S=[[0,2],[2,4],[4,5],[5,8.5],[8.5,9.5],[9.5,12],[12,14],[14,16.5]];
const cl=x=>Math.min(Math.max(x,0),1), ease=x=>1-Math.pow(1-cl(x),3);
const pop=(el,t,t0,d=.16)=>{{const k=ease((t-t0)/d);el.style.opacity=t<t0?0:1;el.style.transform=`scale(${{t<t0?.6:(.6+.4*k+(k<1?.1*Math.sin(k*Math.PI):0))}})`;}};
const words=(id,t,list)=>{{let w='';let t0=0;for(const [tt,s] of list) if(t>=tt){{w=s;t0=tt;}} const el=document.getElementById(id); if(el.dataset.w!==w){{el.innerHTML=w;el.dataset.w=w;}} pop(el,t,t0,.12);}};
const K={K};
function setT(t){{
 S.forEach((r,i)=>document.getElementById('s'+(i+1)).style.display=(t>=r[0]&&t<r[1])?'block':'none');
 // hook
 ['b1','b2','b3'].forEach((id,i)=>pop(document.getElementById(id),t,.2+i*.5));
 let sh=0; [.2,.7,1.2].forEach(x=>{{if(t>=x&&t<x+.15) sh=Math.sin((t-x)*90)*14;}}); document.getElementById('t1').style.transform=`translateX(${{sh}}px)`;
 pop(document.getElementById('r1'),t,2.5); pop(document.getElementById('r2'),t,3.0);
 document.getElementById('t2').innerHTML=t<3.5?'Tu réponds le lendemain…':'…<span style="color:#F4B6C2">trop tard</span>.';
 words('w3',t,[[4,'Et si'],[4.25,'elle'],[4.5,'réservait'],[4.75,'seule&nbsp;?']]);
 // démo qui défile
 const stops=[[5,0],[5.5,470],[6.5,760],[7.25,1030],[7.75,1240]];
 let y=0; for(let i=0;i<stops.length;i++){{const [a,v]=stops[i]; if(t>=a){{const prev=i?stops[i-1][1]:0; y=prev+(v-prev)*ease((t-a)/.3);}}}}
 document.getElementById('ps').style.transform=`translateY(${{-y*K}}px)`;
 const taps=[[6.0,105,650,470],[7.0,312,894,760],[7.5,104,1150,1030],[8.1,194,1638,1240]];
 const tp=document.getElementById('tap'); tp.style.opacity=0;
 for(const [a,x,yy,sc] of taps) if(t>=a&&t<a+.35){{const k=(t-a)/.35; tp.style.left=(x*K)+'px'; tp.style.top=((yy-sc)*K)+'px'; tp.style.opacity=1-k; tp.style.transform=`scale(${{.6+.6*k}})`;}}
 const t4=document.getElementById('t4'); t4.innerHTML=t<6.5?'Elle choisit son <span style="color:#A3455B">soin</span>…':(t<7.25?'…son <span style="color:#A3455B">jour</span>…':(t<7.75?'…son <span style="color:#A3455B">heure</span>…':'…et <span style="color:#A3455B">confirme</span>.'));
 pop(document.getElementById('w5'),t,8.5,.2);
 ['n1','n2','n3'].forEach((id,i)=>{{const a=9.75+i*.5;const el=document.getElementById(id);const k=ease((t-a)/.2);el.style.opacity=t<a?0:1;el.style.transform=`translateY(${{-160*(1-k)}}px)`;}});
 words('w7',t,[[12,'0&nbsp;commission.'],[12.5,'0&nbsp;engagement.'],[13,'0&nbsp;carte bancaire.'],[13.5,'Essai <span style="color:#F4B6C2">gratuit</span>.']]);
 pop(document.getElementById('e8'),t,14,.2);
 const c=document.getElementById('c8'); const bt=(t-14.5)%.5; c.style.opacity=t<14.5?0:1; c.style.transform=`scale(${{t<14.5?1:1+.05*Math.max(0,1-bt/.2)}})`;
 let f=0; for(const x of [4,8.5,12,14]) if(t>=x&&t<x+.12) f=.55*(1-(t-x)/.12); document.getElementById('flash').style.opacity=f;
}}
</script></body></html>"""
async def frames():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(HTML); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        for i in range(int(DUR*FPS)):
            await pg.evaluate(f'setT({i/FPS})')
            await pg.screenshot(path=f'{FR}/f{i:04d}.jpg',type='jpeg',quality=90)
        await b.close()
def audio(path,sr=44100,bpm=120,musique=True,souffle=True):
    n=int(DUR*sr); out=np.zeros(n); beat=60/bpm; rng=np.random.default_rng(3)
    tt=lambda d: np.arange(int(d*sr))/sr
    def add(sig,t,g=1):
        i=int(t*sr); e=min(n,i+len(sig)); 
        if i<n: out[i:e]+=g*sig[:e-i]
    x=tt(.4); kick=np.sin(2*np.pi*(42+110*np.exp(-x*30))*x)*np.exp(-x*8)
    x=tt(.22); clap=sum(rng.standard_normal(len(x))*np.exp(-np.maximum(x-d,0)*28)*(x>=d) for d in (0,.012,.024))*.22
    x=tt(.04); hat=rng.standard_normal(len(x))*np.exp(-x*110)*.09
    x=tt(.7); ding=(np.sin(2*np.pi*1318*x)+.5*np.sin(2*np.pi*1976*x))*np.exp(-x*7)*.3
    x=tt(.1); pop=np.sin(2*np.pi*(500+1400*x/.1)*x)*np.exp(-x*35)*.28
    x=tt(.03); tap=rng.standard_normal(len(x))*np.exp(-x*200)*.25
    x=tt(.9); boom=np.sin(2*np.pi*(38+60*np.exp(-x*6))*x)*np.exp(-x*3)*1.0+rng.standard_normal(len(x))*np.exp(-x*5)*.15
    x=tt(.3); whoosh=rng.standard_normal(len(x))*np.sin(np.pi*x/.3)**2*.12
    notes=[55,55,51.9,49]  # 808 : La, La, Sol#, Sol
    def b808(f,d): 
        x=tt(d); return np.tanh(2.2*np.sin(2*np.pi*f*x))*np.exp(-x*1.8)*.32
    for k in (range(int(DUR/beat)) if musique else []):
        t=k*beat
        if t<2.0:   # hook : kick sourd + hats pour tenir l'attention
            if k%2==0: add(kick,t,.6)
            add(hat,t+.25)
            continue
        if 3.75<=t<4.0: continue
        if 8.5<=t<9.5 and k%2: continue
        if k%2==0: add(kick,t)
        if k%2==1: add(clap,t)
        roll = (k%8==7)
        for h in ((0,.25,.5,.75,.875) if roll else (0,.5)): add(hat,t+h*beat)
        if k%2==0: add(b808(notes[(k//4)%4],beat*1.8),t)
    # montée avant la chute
    x=tt(.75); riser=rng.standard_normal(len(x))*(x/.75)**2*.18
    if souffle: add(riser,3.0)
    else:
        boom=np.sin(2*np.pi*(38+60*np.exp(-tt(.9)*6))*tt(.9))*np.exp(-tt(.9)*3)
        x=tt(.04); tap=np.sin(2*np.pi*1800*x)*np.exp(-x*120)*.25
    add(boom,4.0); add(boom,12.0,.7)
    for a in (.2,.7,1.2,9.75,10.25,10.75): add(ding,a)
    for a in (2.5,3.0,4,4.25,4.5,4.75,8.5,12,12.5,13,13.5,14): add(pop,a)
    for a in (6.0,7.0,7.5,8.1): add(tap,a)
    for a in ((2.0,5.0,9.5,14.0) if souffle else ()): add(whoosh,a-.15)
    out[int(16.2*sr):]*=np.linspace(1,0,n-int(16.2*sr))
    out=np.tanh(out*1.3); out=out/np.max(np.abs(out))*.9
    with wave.open(path,'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes())
import sys
if 'audio' not in sys.argv: asyncio.run(frames())
audio('/home/claude/tt2.wav'); audio('/home/claude/tt2-sfx.wav',musique=False); audio('/home/claude/tt2-sfx-propre.wav',musique=False,souffle=False)
tmp=OUT+'/tiktok-dm-23h-v2.tmp.mp4'
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{FR}/f%04d.jpg','-i','/home/claude/tt2.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',tmp],check=True)
os.replace(tmp,OUT+'/tiktok-dm-23h-v2.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUT+'/tiktok-dm-23h-v2.mp4','-i','/home/claude/tt2-sfx.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',OUT+'/tiktok-dm-23h-v2-bruitages.tmp.mp4'],check=True)
os.replace(OUT+'/tiktok-dm-23h-v2-bruitages.tmp.mp4',OUT+'/tiktok-dm-23h-v2-bruitages.mp4')

subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUT+'/tiktok-dm-23h-v2.mp4','-i','/home/claude/tt2-sfx-propre.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',OUT+'/tiktok-dm-23h-v4.tmp.mp4'],check=True)
os.replace(OUT+'/tiktok-dm-23h-v4.tmp.mp4',OUT+'/tiktok-dm-23h-v4.mp4')
