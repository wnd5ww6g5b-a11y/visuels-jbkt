"""TikTok Gloova 15 s, 1080x1920, 30 i/s : hook 0-2 s, coupes sur le temps (120 bpm). Images rendues par Playwright, son synthétisé."""
import asyncio, base64, os, subprocess, numpy as np, wave
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; A=R+'/outil/assets'; B=R+'/banque'
OUT=R+'/videos/gloova/tiktok-1212'; FR='/home/claude/frames_tt'; os.makedirs(FR,exist_ok=True)
def b64(p):
    m='image/png' if p.endswith('png') else ('font/woff2' if p.endswith('woff2') else 'image/jpeg')
    return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2')})}}" for w in (500,700,800))
IM={k:b64(v) for k,v in {'mapage':B+'/ecrans-app-F/1-iphone/14-ma-page.png','salon':B+'/site-gloova-C/crop-page-salon-tel.jpg',
 'lock':B+'/ecrans-app-F/1-iphone/27-ecran-verrouille.png','accueil':B+'/ecrans-app-F/1-iphone/02-accueil.png',
 'fleurN':A+'/logos/gloova-fleur-noire.png','fleurB':A+'/logos/gloova-fleur-blanche.png'}.items()}
HTML=f"""<html><head><style>{FONT}
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;font-family:J;position:relative}}
.sc{{position:absolute;inset:0;display:none}} .t{{position:absolute;left:80px;right:80px;font:800 104px/1.02 J;letter-spacing:-.04em}}
.hl{{background:linear-gradient(180deg,transparent 56%,#F4B6C2 56%,#F4B6C2 92%,transparent 92%)}}
.b{{position:absolute;max-width:720px;padding:30px 38px;border-radius:44px;font:600 50px/1.25 J;box-shadow:0 20px 50px rgba(0,0,0,.25)}}
.h{{display:block;margin-top:8px;font:500 30px J;opacity:.6;text-align:right}}
.tel{{position:absolute;left:50%;width:600px;border-radius:96px;background:#1D1F20;padding:20px;box-shadow:0 50px 100px rgba(0,0,0,.25)}}
.tel img{{display:block;width:560px;border-radius:78px}}
</style></head><body>
<div class="sc" id="s1" style="background:#11131A">
 <div class="t" id="t1" style="top:300px;color:#fff;font-size:136px">Elle t'écrit à <span style="color:#F4B6C2">23&nbsp;h</span>…</div>
 <div class="b" id="b1" style="left:80px;top:820px;font-size:60px;background:#2B2E38;color:#fff">T'as une dispo samedi&nbsp;? 🙏<span class="h">23:04</span></div>
</div>
<div class="sc" id="s2" style="background:#11131A">
 <div class="t" id="t2" style="top:250px;color:#fff">Tu réponds le lendemain…</div>
 <div class="b" style="left:80px;top:700px;background:#2B2E38;color:#fff;opacity:.45">T'as une dispo samedi&nbsp;? 🙏<span class="h">23:04</span></div>
 <div class="b" id="b2" style="right:80px;top:960px;background:#F4B6C2;color:#1D1F20">Oui&nbsp;! 10&nbsp;h ça te va&nbsp;?<span class="h">08:12</span></div>
 <div class="b" id="b3" style="left:80px;top:1220px;background:#2B2E38;color:#fff">Désolée, j'ai réservé ailleurs 😕<span class="h">08:15</span></div>
</div>
<div class="sc" id="s3" style="background:#F4F1EE">
 <div class="t" style="top:200px;color:#1D1F20">Avec <span class="hl">Gloova</span>, ton lien est en bio 👇</div>
 <div class="tel" id="p3" style="top:700px"><img src="{IM['mapage']}"></div>
</div>
<div class="sc" id="s4" style="background:#F3E2E0">
 <div class="t" style="top:200px;color:#1D1F20">Elle voit tes créneaux et réserve <span class="hl" style="background:linear-gradient(180deg,transparent 56%,#fff 56%,#fff 92%,transparent 92%)">seule</span>.</div>
 <div class="tel" id="p4" style="top:700px"><img src="{IM['salon']}"></div>
</div>
<div class="sc" id="s5" style="background:#11131A">
 <div class="t" style="top:200px;color:#fff">Même quand tu <span style="color:#F4B6C2">dors</span> 😴</div>
 <div class="tel" id="p5" style="top:700px"><img src="{IM['lock']}"></div>
 <div id="notif" style="position:absolute;left:150px;right:150px;top:820px;padding:30px 34px;border-radius:40px;background:rgba(255,255,255,.96);display:flex;gap:24px;align-items:center;box-shadow:0 30px 60px rgba(0,0,0,.35)">
  <div style="width:90px;height:90px;border-radius:22px;background:#1D1F20;display:flex;align-items:center;justify-content:center;flex:none"><img src="{IM['fleurB']}" style="height:52px"></div>
  <div><div style="font:700 30px J;color:#1D1F20">Gloova · maintenant</div><div style="margin-top:4px;font:600 34px/1.25 J;color:#1D1F20">Nouveau rendez-vous<br>Samedi 10:00 · Pose gel</div></div></div>
</div>
<div class="sc" id="s6" style="background:#F4F1EE">
 <div style="position:absolute;left:80px;top:260px;display:flex;align-items:center;gap:20px"><img src="{IM['fleurN']}" style="height:84px"><span style="font:800 66px J;letter-spacing:-.03em;color:#1D1F20">Gloova</span></div>
 <div class="t" id="t6" style="top:470px;color:#1D1F20;font-size:150px">Essai <span class="hl">gratuit</span>.</div>
 <div id="l6" style="position:absolute;left:80px;right:80px;top:840px;font:600 54px/1.4 J;color:#5E5A57">Sans carte bancaire.<br>Sans commission.<br>Dès 9,99&nbsp;€ par mois.</div>
 <div id="c6" style="position:absolute;left:80px;top:1180px;display:inline-flex;align-items:center;height:130px;padding:0 56px;border-radius:999px;background:#1D1F20;color:#fff;font:800 52px J">gloova.fr · lien en bio</div>
</div>
<div id="fic" style="position:absolute;left:80px;font:500 26px J;display:none">Écrans de l'app et du site, données fictives</div>
<script>
const S=[[0,2],[2,4],[4,6.5],[6.5,9],[9,11.5],[11.5,15]];
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
const pop=(el,t,t0,d=.18)=>{{const k=ease((t-t0)/d);el.style.opacity=t<t0?0:1;el.style.transform=`scale(${{.6+.4*k+(k<1?.08*Math.sin(k*Math.PI):0)}})`;}};
function setT(t){{
 S.forEach((r,i)=>document.getElementById('s'+(i+1)).style.display=(t>=r[0]&&t<r[1])?'block':'none');
 const f=document.getElementById('fic'); f.style.display=(t>=4&&t<11.5)?'block':'none'; f.style.top=(t<6.5?545:(t<9?585:545))+'px'; f.style.color=(t>=9?'rgba(255,255,255,.55)':'#8A8580');
 const sh=t<1.6?Math.sin(t*60)*Math.max(0,.35-t)*30:0; document.getElementById('t1').style.transform=`translateX(${{sh}}px)`;
 pop(document.getElementById('b1'),t,.25);
 pop(document.getElementById('b2'),t,2.35); pop(document.getElementById('b3'),t,3.0);
 const t2=document.getElementById('t2'); t2.innerHTML=t<3.0?'Tu réponds le lendemain…':'…<span style="color:#F4B6C2">trop tard</span>.';
 const z=(id,t0,t1,y0,y1,s0,s1)=>{{const k=ease((t-t0)/(t1-t0));const el=document.getElementById(id);el.style.transform=`translateX(-50%) translateY(${{y0+(y1-y0)*k}}px) scale(${{s0+(s1-s0)*((t-t0)/(t1-t0))}})`;}};
 ['p3','p4','p5'].forEach(id=>document.getElementById(id).style.transform='translateX(-50%)');
 const n=document.getElementById('notif'); const kn=ease((t-9.6)/.25); n.style.opacity=t<9.6?0:1; n.style.transform=`translateY(${{-200*(1-kn)}}px)`;
 pop(document.getElementById('t6'),t,11.5,.2); pop(document.getElementById('l6'),t,12.0,.2); pop(document.getElementById('c6'),t,12.5,.2);
}}
</script></body></html>"""
async def frames():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(HTML); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        for i in range(450):
            await pg.evaluate(f'setT({i/30})')
            await pg.screenshot(path=f'{FR}/f{i:04d}.jpg',type='jpeg',quality=90)
        await b.close()
def audio(path,dur=15.0,sr=44100,bpm=120):
    n=int(dur*sr); out=np.zeros(n); beat=60/bpm
    def add(sig,t):
        i=int(t*sr); e=min(n,i+len(sig)); out[i:e]+=sig[:e-i]
    tt=lambda d: np.arange(int(d*sr))/sr
    x=tt(.35); kick=np.sin(2*np.pi*(45+90*np.exp(-x*25))*x)*np.exp(-x*9)*.9
    x=tt(.2); snare=(np.random.randn(len(x))*np.exp(-x*22)*.35+np.sin(2*np.pi*190*x)*np.exp(-x*20)*.25)
    x=tt(.05); hat=np.random.randn(len(x))*np.exp(-x*90)*.12
    x=tt(.6); ding=(np.sin(2*np.pi*1318*x)+.5*np.sin(2*np.pi*1976*x))*np.exp(-x*7)*.35
    x=tt(.12); popS=np.sin(2*np.pi*(600+900*x/.12)*x)*np.exp(-x*30)*.3
    bass_notes=[55,55,65.4,49]  # La, La, Do, Sol
    for k in range(int(dur/beat)):
        t=k*beat
        if t<2.0: 
            if k%2==0: add(kick*.7,t)   # intro plus légère pendant le hook
            continue
        if t>=11.5 and t<11.6: pass
        if k%4 in (0,2): add(kick,t)
        if k%4 in (1,3): add(snare,t)
        for h in (0,.5): add(hat,t+h*beat)
        f=bass_notes[(k//4)%4]; x=tt(beat*.9); add(np.sin(2*np.pi*f*x)*np.exp(-x*3)*.35,t)
        x=tt(beat*.9); add(np.sin(2*np.pi*f*4*x)*np.exp(-x*6)*.06,t+beat*.5)
    for t in (.25,9.6): add(ding,t)
    for t in (2.35,3.0,11.5,12.0,12.5): add(popS,t)
    # coupure sèche juste avant le CTA puis reprise
    out[int(11.25*sr):int(11.5*sr)]*=.15
    out=out/np.max(np.abs(out))*.85
    with wave.open(path,'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes())
asyncio.run(frames())
audio('/home/claude/tt.wav')
tmp=OUT+'/tiktok-dm-23h.tmp.mp4'
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{FR}/f%04d.jpg','-i','/home/claude/tt.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',tmp],check=True)
os.replace(tmp,OUT+'/tiktok-dm-23h.mp4')
