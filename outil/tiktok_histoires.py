"""Moteur de vidéos TikTok « histoire » : photo + notifications, conversation, écran de l'app surligné, compteur, gros texte, logo de fin."""
import asyncio, base64, os, json, subprocess, wave, sys, numpy as np
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; A=R+'/outil/assets'; O=R+'/tiktok/natif'; FPS=30
PH=R+'/banque/photos-unsplash/tt/'; I=R+'/banque/ecrans-app-F/1-iphone/'
def b64(p):
    m='image/png' if p.endswith('png') else ('font/woff2' if p.endswith('woff2') else 'image/jpeg')
    return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2')})}}" for w in (300,500,700,800) if os.path.exists(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2'))
FW=b64(A+'/logos/gloova-fleur-blanche.png')
CSS=f"""{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:J;position:relative}}
.sc{{position:absolute;inset:0;display:none;overflow:hidden}}
.cap{{position:absolute;left:70px;right:70px;top:300px;text-align:center;z-index:30}}
.cap span{{display:inline;background:#fff;color:#111;font:800 66px/1.45 J;padding:.06em .25em;border-radius:.16em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.w{{opacity:0;display:inline-block;font-weight:800}}
.bub{{max-width:800px;padding:30px 40px;border-radius:50px;font:500 52px/1.3 J;margin:16px 0;opacity:0}}
.in{{background:#2C2C2E;color:#fff;border-bottom-left-radius:12px;transform-origin:left bottom}}
.out{{background:#F4B6C2;color:#1D1F20;margin-left:auto;border-bottom-right-radius:12px;transform-origin:right bottom}}
.tm{{display:block;font:500 28px J;opacity:.55;margin-top:6px}}
.nt{{position:absolute;left:60px;right:60px;padding:28px 32px;border-radius:40px;display:flex;gap:24px;align-items:center;opacity:0;box-shadow:0 20px 60px rgba(0,0,0,.35)}}
.nt .ic{{width:84px;height:84px;border-radius:22px;display:flex;align-items:center;justify-content:center;font:800 40px J;flex:none}}
.hdr{{position:absolute;left:0;right:0;top:0;height:220px;background:#1C1C1E;display:flex;align-items:flex-end;padding:0 50px 30px;gap:24px;color:#fff;z-index:5}}
.fic{{position:absolute;left:0;right:0;bottom:140px;text-align:center;color:rgba(255,255,255,.5);font:500 24px J;z-index:6}}
#fl{{position:absolute;inset:0;background:#fff;opacity:0;z-index:50}}"""
def esc(s): return s
def notif_html(n,i):
    if n.get('app')=='gloova':
        ic=f'<div class="ic" style="background:#1D1F20"><img src="{FW}" style="height:48px"></div>'; st='background:rgba(246,242,238,.97);color:#1D1F20'
    else:
        ic=f'<div class="ic" style="background:#6E6E73;color:#fff">{n["title"][0]}</div>'; st='background:rgba(40,40,42,.93);color:#fff'
    return f'<div class="nt" id="{i}" style="{st}">{ic}<div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font:700 36px J"><span>{n["title"]}</span><span style="font:500 28px J;opacity:.6">{n.get("time","maintenant")}</span></div><div style="font:500 36px/1.3 J;opacity:.85;margin-top:6px">{n["body"]}</div></div></div>'
def build(story):
    S=[]; html=''; t=0
    for si,sc in enumerate(story['scenes']):
        a=t; b=t+sc['d']; t=b; sid=f's{si}'; d=dict(id=sid,a=a,b=b,type=sc['type'])
        inner=''
        if sc.get('img'):
            inner+=f'<img class="bg" src="{b64(sc["img"])}" style="position:absolute;inset:-5%;width:110%;height:110%;object-fit:cover;filter:brightness({1-sc.get("dim",.45)}) blur({sc.get("blur",0)}px)">'
        if sc['type']=='photo':
            if sc.get('clock'): inner+=f'<div class="clk" style="position:absolute;left:0;right:0;top:{sc.get("clocky",560)}px;text-align:center;color:#fff;font:300 210px/1 J;opacity:.92">{sc["clock"][0] if isinstance(sc["clock"],list) else sc["clock"]}</div>'
            d['clock']=sc.get('clock') if isinstance(sc.get('clock'),list) else None
            d['notifs']=[]
            for k,n in enumerate(sc.get('notifs',[])):
                nid=f'{sid}n{k}'; inner+=notif_html(n,nid); d['notifs'].append(dict(id=nid,t=a+n['t'],stack=sc.get('stack',False),y=sc.get('ny',860)))
        if sc['type']=='chat':
            inner+=f'<div class="hdr"><div style="width:88px;height:88px;border-radius:50%;background:#6E6E73;display:flex;align-items:center;justify-content:center;font:800 40px J">{sc["name"][0]}</div><div><div style="font:700 40px J">{sc["name"]}</div><div style="font:500 28px J;opacity:.55">{sc.get("sub","cliente")}</div></div></div>'
            ms=''; d['msgs']=[]
            for k,m in enumerate(sc['msgs']):
                mid=f'{sid}m{k}'; tm=f'<span class="tm">{m["tm"]}</span>' if m.get('tm') else ''
                ms+=f'<div class="bub {m["side"]}" id="{mid}">{m["text"]}{tm}</div>'; d['msgs'].append(dict(id=mid,t=a+m['t'],side=m['side']))
            if sc.get('typing'):
                ms+=f'<div class="bub in" id="{sid}ty" style="width:150px;font-size:60px;line-height:.6">•</div>'; d['typing']=[a+sc['typing'][0],a+sc['typing'][1]]
            inner+=f'<div style="position:absolute;left:50px;right:50px;bottom:300px">{ms}</div>'
            inner='<div style="position:absolute;inset:0;background:#000"></div>'+inner
        if sc['type']=='screen':
            w=sc.get('w',900); h=w*1688/780; fy=sc.get('fy',.3); x=(1080-w)/2
            ctop=620; ch=1700-ctop
            off=max(0,min(h-ch,fy*h-ch*0.55)) if fy>.3 else 0
            g=sc.get('glow'); gl=''
            if g:
                gl=f'<div class="glow" style="position:absolute;left:{g[0]*w-10}px;top:{g[1]*h-off-10}px;width:{g[2]*w+20}px;height:{g[3]*h+20}px;border:6px solid #F4B6C2;border-radius:30px;box-shadow:0 0 60px rgba(244,182,194,.9);opacity:0"></div>'
                d['glow']=a+sc.get('gt',.6)
            inner=(f'<div style="position:absolute;inset:0;background:#1D1F20"></div>'
                   f'<div class="scr" style="position:absolute;left:{x}px;top:{ctop}px;width:{w}px;height:{ch}px;border-radius:48px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.5)">'
                   f'<img src="{b64(sc["img"])}" style="position:absolute;left:0;top:{-off}px;width:{w}px">{gl}</div>'
                   f'<div style="position:absolute;left:0;right:0;top:550px;text-align:center;color:rgba(255,255,255,.55);font:500 26px J;z-index:6">Écran de l\'app, données fictives</div>')
        if sc['type']=='big':
            inner+=(f'<div style="position:absolute;inset:0;background:{sc.get("bg","#1D1F20")}"></div>' if not sc.get('img') else '')+f'<div class="bt" style="position:absolute;left:60px;right:60px;top:50%;transform:translateY(-50%);text-align:center;color:{sc.get("color","#fff")};font:800 {sc.get("size",140)}px/1.05 J;letter-spacing:-.03em">{sc["text"]}</div>'
            d['shake']=sc.get('shake',False)
        if sc['type']=='counter':
            inner+=f'<div style="position:absolute;left:0;right:0;top:760px;text-align:center"><div class="cnt" style="font:800 220px/1 J;color:{sc.get("color","#F4B6C2")};letter-spacing:-.04em">{sc["fmt"].format(sc["from"])}</div><div style="margin-top:30px;font:700 52px J;color:#fff">{sc.get("label","")}</div></div>'
            d.update(cfrom=sc['from'],cto=sc['to'],fmt=sc['fmt'],ct=[a+sc.get('c0',.3),a+sc.get('c1',sc['d']-.4)])
        if sc['type']=='card':
            inner+=(f'<div style="position:absolute;inset:0;background:{sc.get("bg","#F6F2EE")}"></div>' if not sc.get('img') else '')+f'<div class="cardx" style="position:absolute;left:0;right:0;top:{sc.get("top",640)}px;display:flex;flex-direction:column;align-items:center;gap:26px;opacity:0">{sc["html"]}</div>'
            d['card']=a+sc.get('ct',.25)
            if sc.get('fic'): inner+=f'<div class="fic" style="color:{sc.get("ficc","rgba(29,31,32,.5)")}">{sc["fic"]}</div>'
        if sc['type']=='end':
            inner=(f'<img class="bg" src="{b64(sc["img"])}" style="position:absolute;inset:-5%;width:110%;height:110%;object-fit:cover;filter:brightness(.4) blur(14px)">' if sc.get('img') else '<div style="position:absolute;inset:0;background:#1D1F20"></div>')
            inner+=(f'<div class="e" id="{sid}e1" style="position:absolute;left:0;right:0;top:660px;text-align:center;color:#fff;font:700 50px J;opacity:0">{sc.get("pre","L&#39;app qu&#39;on utilise :")}</div>'
                    f'<div class="e" id="{sid}e2" style="position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;align-items:center;gap:26px;opacity:0"><img src="{FW}" style="height:132px"><span style="font:800 128px J;letter-spacing:-.04em;color:#fff">Gloova</span></div>'
                    f'<div class="e" id="{sid}e3" style="position:absolute;left:0;right:0;top:1030px;text-align:center;opacity:0"><span style="display:inline;background:#F4B6C2;color:#1D1F20;font:800 60px/1.4 J;padding:.06em .3em;border-radius:.16em">lien en bio 👆</span></div>')
            d['e']=[[f'{sid}e1',a+.15],[f'{sid}e2',a+.65],[f'{sid}e3',a+1.15]]
        if sc.get('fic'): inner+=f'<div class="fic">{sc["fic"]}</div>'
        html+=f'<div class="sc" id="{sid}">{inner}</div>'; S.append(d)
    dur=t
    caps=[[c[0],c[1],c[2]] for c in story['caps']]
    js=f"""<script>
const S={json.dumps(S)}, CAPS={json.dumps(caps,ensure_ascii=False)}, ZOOM={json.dumps(story.get('zoom',[]))};
const cl=x=>Math.min(Math.max(x,0),1), eo=x=>1-Math.pow(1-cl(x),3), bo=x=>{{x=cl(x);return 1+Math.sin(x*Math.PI)*.14*(1-x)}};
function pop(e,t0,t){{const k=cl((t-t0)/.18); e.style.opacity=k>0?1:0; e.style.transform=`scale(${{(.5+.5*eo(k))*(k<1?bo(k):1)}})`;}}
let ck='';
function setT(t){{
 let cur=S.findIndex(s=>t>=s.a&&t<s.b); if(cur<0) cur=S.length-1; const s=S[cur], u=t-s.a, D=s.b-s.a;
 S.forEach((x,j)=>document.getElementById(x.id).style.display=j==cur?'block':'none');
 const el=document.getElementById(s.id); const bg=el.querySelector('.bg'); if(bg) bg.style.transform=`scale(${{1+.06*u/D}}) translateX(${{(cur%2?-1:1)*1.5*u/D}}%)`;
 if(s.notifs){{ let vis=s.notifs.filter(n=>t>=n.t); s.notifs.forEach((n,k)=>{{const e=document.getElementById(n.id); const kk=cl((t-n.t)/.22);
    if(n.stack){{const rank=vis.length-1-vis.indexOf(n); e.style.top=(560+rank*215)+'px'; e.style.opacity=kk>0?(rank>4?Math.max(0,1-(rank-4)*.5):1):0; e.style.transform=`translateY(${{(1-eo(kk))*-180}}px) scale(${{rank>5?.9:1}})`;}}
    else {{e.style.top=n.y+'px'; e.style.opacity=kk>0?1:0; e.style.transform=`translateY(${{(1-eo(kk))*-200}}px) translateX(${{(t>n.t+.25&&t<n.t+.75)?Math.sin(t*120)*12:0}}px)`;}} }}); }}
 if(s.clock){{const [c0,c1]=s.clock; const p=cl(u/(D-.3)); const m0=+c0.split(':')[0]*60+ +c0.split(':')[1], m1=+c1.split(':')[0]*60+ +c1.split(':')[1]; const m=Math.round(m0+(m1-m0)*p); el.querySelector('.clk').innerText=String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');}}
 if(s.msgs){{s.msgs.forEach(m=>pop(document.getElementById(m.id),m.t,t)); if(s.typing){{const ty=document.getElementById(s.id+'ty'); ty.style.display=(t>=s.typing[0]&&t<s.typing[1])?'block':'none'; ty.style.opacity=1; ty.innerText='•••'.slice(0,1+Math.floor((t*6)%3));}}}}
 const sc=el.querySelector('.scr'); if(sc){{const k=eo(u/.35); sc.style.transform=`translateY(${{(1-k)*160}}px)`; sc.style.opacity=k;}}
 if(s.glow){{const g=el.querySelector('.glow'); const k=cl((t-s.glow)/.2); g.style.opacity=k>0?(.75+.25*Math.sin((t-s.glow)*8)):0; g.style.transform=`scale(${{1.15-.15*eo(k)}})`;}}
 if(s.type=='big'){{const b=el.querySelector('.bt'); const k=cl(u/.2); b.style.transform=`translateY(-50%) scale(${{2-eo(k)}}) translateX(${{s.shake&&u>.2&&u<.55?Math.sin(u*90)*16*(1-(u-.2)/.35):0}}px)`;}}
 if(s.type=='counter'){{const p=eo(cl((t-s.ct[0])/(s.ct[1]-s.ct[0]))); const v=Math.round(s.cfrom+(s.cto-s.cfrom)*p); el.querySelector('.cnt').innerText=s.fmt.replace('{{}}',v); }}
 if(s.card){{const cx=el.querySelector('.cardx'); const k=cl((t-s.card)/.22); cx.style.opacity=k>0?1:0; cx.style.transform=`translateY(${{(1-eo(k))*120}}px) scale(${{.9+.1*eo(k)}})`;}}
 if(s.e) s.e.forEach(([id,t0])=>pop(document.getElementById(id),t0,t));
 let z=1; ZOOM.forEach(([a,d])=>{{if(t>=a&&t<a+d) z=1+.05*(1-(t-a)/d)}}); el.style.transform=`scale(${{z}})`;
 const c=CAPS.find(c=>t>=c[0]&&t<c[1]); const cap=document.getElementById('cap');
 if(!c){{cap.innerHTML='';ck='';}} else {{if(ck!==c[2]){{ck=c[2]; cap.innerHTML='<span>'+c[2].split(' ').map(w=>'<b class="w">'+w+'</b>').join(' ')+'</span>';}}
   cap.querySelectorAll('.w').forEach((w,i)=>{{const kk=cl((t-c[0]-i*.1)/.12); w.style.opacity=kk>0?1:0; w.style.transform=`scale(${{.6+.4*eo(kk)}})`;}});}}
 let f=0; S.forEach((x,j)=>{{if(j>0&&t>=x.a&&t<x.a+.08)f=.4*(1-(t-x.a)/.08)}}); document.getElementById('fl').style.opacity=f;
}}</script>"""
    return f'<html><head><style>{CSS}</style></head><body>{html}<div class="cap" id="cap"></div><div id="fl"></div>{js}</body></html>', S, dur
def audio(S,dur,story,path):
    sr=44100; n=int(dur*sr); a=np.zeros(n); T=lambda d: np.arange(int(d*sr))/sr
    def add(s,t,g=1):
        k=int(t*sr); e=min(n,k+len(s))
        if 0<=k<n: a[k:e]+=g*s[:e-k]
    x=T(.9); boom=np.sin(2*np.pi*(38+60*np.exp(-x*6))*x)*np.exp(-x*3)*.85
    x=T(.12); thud=np.sin(2*np.pi*(90+120*np.exp(-x*30))*x)*np.exp(-x*25)*.6
    x=T(.1); pop=np.sin(2*np.pi*(500+1400*x/.1)*x)*np.exp(-x*35)*.3
    x=T(.8); ding=(np.sin(2*np.pi*1318*x)+.5*np.sin(2*np.pi*1976*x))*np.exp(-x*6)*.3
    mi=np.concatenate([np.sin(2*np.pi*880*T(.07))*np.exp(-T(.07)*30),np.sin(2*np.pi*1320*T(.09))*np.exp(-T(.09)*25)])*.3
    mo=np.concatenate([np.sin(2*np.pi*1320*T(.06))*np.exp(-T(.06)*35),np.sin(2*np.pi*990*T(.08))*np.exp(-T(.08)*30)])*.25
    x=T(.5); buzz=np.sin(2*np.pi*150*x)*np.sign(np.sin(2*np.pi*22*x)).clip(0)*np.exp(-x*3)*.35
    x=T(.03); tap=np.sin(2*np.pi*2400*x)*np.exp(-x*150)*.12
    x=T(.04); tick=np.sin(2*np.pi*1700*x)*np.exp(-x*90)*.16
    for j,s in enumerate(S):
        add(boom if j==0 else thud,s['a'],1 if j==0 else .7)
        for nt in s.get('notifs') or []: add(buzz if not nt['stack'] else pop,nt['t']); add(mi,nt['t']+.04,.8)
        for m in s.get('msgs') or []: add(mi if m['side']=='in' else mo,m['t'])
        if s.get('typing'):
            tt=s['typing'][0]
            while tt<s['typing'][1]: add(tap,tt); tt+=.11
        if s['type']=='big': add(boom,s['a'],.8)
        if s.get('clock'):
            tt=s['a']+.1
            while tt<s['b']-.2: add(tick,tt); tt+=.25
        if s['type']=='counter':
            tt=s['ct'][0]
            while tt<s['ct'][1]: add(tick,tt); tt+=.07
        if s.get('glow'): add(ding,s['glow'],.6)
        if s.get('card'): add(pop,s['card'])
        if s.get('e'):
            add(pop,s['e'][0][1]); add(pop,s['e'][1][1]); add(ding,s['e'][2][1])
    a[int((dur-.3)*sr):]*=np.linspace(1,0,n-int((dur-.3)*sr))
    a=np.tanh(a*1.2); a=a/np.max(np.abs(a))*.9
    with wave.open(path,'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
async def render(name,story,preview=False):
    html,S,dur=build(story)
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        fr=f'/home/claude/tth_{name}'; os.makedirs(fr,exist_ok=True)
        times=[min(s['b']-.05,s['a']+max(1.0,(s['b']-s['a'])*.8)) for s in S] if preview else [i/FPS for i in range(int(dur*FPS))]
        for i,t in enumerate(times):
            await pg.evaluate(f'setT({t})'); await pg.screenshot(path=f'{fr}/f{i:04d}.jpg',type='jpeg',quality=88)
        await br.close()
    if preview: return fr
    audio(S,dur,story,fr+'/a.wav'); tmp=f'{O}/{name}.tmp.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/f%04d.jpg','-i',fr+'/a.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',tmp],check=True)
    os.replace(tmp,f'{O}/{name}.mp4'); subprocess.run(['rm','-rf',fr])
