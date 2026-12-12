"""Vidéos TikTok natives animées : texte qui arrive ligne par ligne (pop), photo qui bouge doucement, coupes franches, logo Gloova à la fin."""
import asyncio, base64, os, json, subprocess, wave, re, sys, numpy as np
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; A=R+'/outil/assets'
src=open(R+'/outil/tiktok_natif.py').read()
head=src.split('# ---------- VIDÉOS ----------')[0]
body=src.split('# ---------- VIDÉOS ----------')[1].split('# ---------- CARROUSELS')[0]
exec(head.replace("def card(","def _card_html("))
def card(bg,lines,pos='mid',dim=.35,blur=0,screen=None,note=''): return dict(bg=bg,lines=lines,pos=pos,dim=dim,blur=blur,screen=screen,note=note,kind='card')
FIN=lambda bg: dict(bg=bg,kind='fin',dim=.6,blur=14,lines=[],pos='mid',screen=None,note='')
exec(body)
FW=b64(A+'/logos/gloova-fleur-blanche.png')
O=R+'/tiktok/natif'; FPS=30
STAG=.32  # délai entre deux lignes
def words(c): return sum(len(re.sub('<[^>]+>','',t).split()) for t,_ in c['lines'])
def timing(cards):
    out=[]; t=0
    for i,c in enumerate(cards):
        if c['kind']=='fin': d=2.6
        else:
            n=len(c['lines']); d=0.35+STAG*(n-1)+0.55+words(c)*0.17
            d=max(1.5,min(3.2,d))
            if i==0: d=max(d,1.7)
        out.append((t,t+d)); t+=d
    return out
CSS={'box':'display:inline;background:#fff;color:#111;padding:.08em .28em;border-radius:.18em;box-decoration-break:clone;-webkit-box-decoration-break:clone;font:800 66px/1.42 J',
     'w':'color:#fff;font:800 64px/1.2 J;text-shadow:0 3px 18px rgba(0,0,0,.55)',
     'big':'color:#fff;font:800 96px/1.08 J;letter-spacing:-.02em;text-shadow:0 3px 22px rgba(0,0,0,.6)',
     'small':'color:#fff;font:600 42px/1.35 J;text-shadow:0 2px 12px rgba(0,0,0,.6)',
     'pink':'display:inline;background:#F4B6C2;color:#1D1F20;padding:.08em .28em;border-radius:.18em;box-decoration-break:clone;-webkit-box-decoration-break:clone;font:800 66px/1.42 J'}
def page(cards,tm):
    imgs={}
    def key(p):
        if not p: return None
        k='i%d'%len(imgs) if p not in imgs else imgs[p][0]
        if p not in imgs: imgs[p]=(k,b64(p))
        return imgs[p][0]
    S=[]; layers=''
    for i,(c,(a,b)) in enumerate(zip(cards,tm)):
        kb=key(c['bg']); ks=key(c['screen'])
        top={'top':'300px','mid':'50%','low':'1150px'}[c['pos']]; tr='translateY(-50%)' if c['pos']=='mid' else 'none'
        if c['kind']=='fin':
            inner=(f'<div class="ln" style="margin-bottom:34px;text-align:center"><span style="{CSS["small"]}">L\'app qu\'on utilise :</span></div>'
                   f'<div class="ln" style="display:flex;justify-content:center;align-items:center;gap:26px"><img src="{FW}" style="height:132px"><span style="font:800 128px J;letter-spacing:-.04em;color:#fff">Gloova</span></div>'
                   f'<div class="ln" style="margin-top:40px;text-align:center"><span style="{CSS["pink"]}">lien en bio 👆</span></div>')
        else:
            inner=''.join(f'<div class="ln" style="margin:18px 0;text-align:center"><span style="{CSS[s]}">{t}</span></div>' for t,s in c['lines'])
        bgl=f'<img data-k="{kb}" class="bg" style="position:absolute;inset:-4%;width:108%;height:108%;object-fit:cover;filter:brightness({1-c["dim"]}) blur({c["blur"]}px)">' if kb else ''
        scr=f'<img data-k="{ks}" class="scr" style="position:absolute;left:90px;top:620px;width:900px;border-radius:48px;box-shadow:0 30px 80px rgba(0,0,0,.5)">' if ks else ''
        nt=f'<div style="position:absolute;left:0;right:0;top:540px;text-align:center;color:rgba(255,255,255,.6);font:500 26px J">{c["note"]}</div>' if c['note'] else ''
        layers+=f'<div class="cd" id="c{i}" style="display:none;position:absolute;inset:0;background:#1D1F20">{bgl}{scr}{nt}<div class="tx" style="position:absolute;left:80px;right:80px;top:{top};transform:{tr}">{inner}</div></div>'
        S.append(dict(a=a,b=b,n=(3 if c['kind']=='fin' else len(c['lines'])),punch=any(s in('pink','big') for _,s in c['lines']),fin=c['kind']=='fin',dir=1 if i%2==0 else -1))
    store=''.join(f'<img id="{k}" src="{v}" style="display:none">' for k,v in imgs.values())
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#1D1F20;font-family:J}}.ln{{opacity:0}}</style></head><body>{store}{layers}<div id="fl" style="position:absolute;inset:0;background:#fff;opacity:0"></div>
<script>
document.querySelectorAll('[data-k]').forEach(e=>e.src=document.getElementById(e.dataset.k).src);
const S={json.dumps(S)}, ST={STAG};
const cl=x=>Math.min(Math.max(x,0),1), eo=x=>1-Math.pow(1-cl(x),3);
function setT(t){{
 let i=S.findIndex(s=>t>=s.a&&t<s.b); if(i<0)i=S.length-1; const s=S[i], u=t-s.a, D=s.b-s.a;
 S.forEach((_,j)=>document.getElementById('c'+j).style.display=j==i?'block':'none');
 const c=document.getElementById('c'+i);
 const bg=c.querySelector('.bg'); if(bg){{const k=u/D; bg.style.transform=`scale(${{1+.06*k}}) translateX(${{s.dir*1.5*k}}%)`;}}
 const sc=c.querySelector('.scr'); if(sc){{const k=eo(u/.35); sc.style.transform=`translateY(${{(1-k)*140}}px)`; sc.style.opacity=k;}}
 c.querySelectorAll('.ln').forEach((ln,n)=>{{const t0=.12+n*ST; const k=cl((u-t0)/.22); const e=eo(k);
   const over=k<1?Math.sin(k*Math.PI)*.12:0; ln.style.opacity=k>0?1:0; ln.style.transform=`scale(${{.55+.45*e+over}}) translateY(${{(1-e)*30}}px)`;}});
 if(s.punch){{const lastT=.12+(s.n-1)*ST+.22; const v=u-lastT; const tx=c.querySelector('.tx'); const base=tx.style.transform.includes('-50%')?'translateY(-50%)':''; tx.style.transform=base+(v>0&&v<.25?` translateX(${{Math.sin(v*90)*10*(1-v/.25)}}px)`:'');}}
 document.getElementById('fl').style.opacity=(i>0&&u<.07)?.35*(1-u/.07):0;
}}
</script></body></html>"""
def audio(cards,tm,path):
    sr=44100; n=int(tm[-1][1]*sr); a=np.zeros(n); T=lambda d: np.arange(int(d*sr))/sr
    x=T(.1); pop=np.sin(2*np.pi*(500+1400*x/.1)*x)*np.exp(-x*35)*.32
    x=T(.06); tick=np.sin(2*np.pi*1700*x)*np.exp(-x*80)*.22
    x=T(.9); boom=np.sin(2*np.pi*(38+60*np.exp(-x*6))*x)*np.exp(-x*3)*.8
    x=T(.8); ding=(np.sin(2*np.pi*1318*x)+.5*np.sin(2*np.pi*1976*x))*np.exp(-x*6)*.28
    x=T(.12); thud=np.sin(2*np.pi*(90+120*np.exp(-x*30))*x)*np.exp(-x*25)*.6
    def add(s,t,g=1):
        k=int(t*sr); e=min(n,k+len(s));
        if k<n: a[k:e]+=g*s[:e-k]
    for i,(c,(t0,t1)) in enumerate(zip(cards,tm)):
        add(boom if i==0 else thud,t0,1 if i==0 else .7)
        nl=3 if c['kind']=='fin' else len(c['lines'])
        for j in range(nl): add(pop if j==0 else tick,t0+.12+j*STAG)
        if c['kind']=='fin': add(ding,t0+.12+2*STAG)
    a[int((tm[-1][1]-.25)*sr):]*=np.linspace(1,0,n-int((tm[-1][1]-.25)*sr))
    a=np.tanh(a*1.2); a=a/np.max(np.abs(a))*.9
    with wave.open(path,'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
async def render(names, preview=False):
    async with async_playwright() as p:
        br=await p.chromium.launch()
        for name in names:
            cards=VIDEOS[name]; tm=timing(cards); dur=tm[-1][1]
            pg=await br.new_page(viewport={'width':1080,'height':1920}); await pg.set_content(page(cards,tm)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            fr=f'/home/claude/tta_{name}'; os.makedirs(fr,exist_ok=True)
            times=[a+.9 for a,b in tm] if preview else [i/FPS for i in range(int(dur*FPS))]
            for i,t in enumerate(times):
                await pg.evaluate(f'setT({t})'); await pg.screenshot(path=f'{fr}/f{i:04d}.jpg',type='jpeg',quality=88)
            await pg.close()
            if preview: continue
            audio(cards,tm,fr+'/a.wav'); tmp=f'{O}/{name}.tmp.mp4'
            subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/f%04d.jpg','-i',fr+'/a.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',tmp],check=True)
            os.replace(tmp,f'{O}/{name}.mp4'); subprocess.run(['rm','-rf',fr])
        await br.close()
if __name__=='__main__':
    args=sys.argv[1:]; prev='--preview' in args; args=[a for a in args if a!='--preview'] or list(VIDEOS)
    asyncio.run(render(args,prev))
