"""Carrousel Instagram Gloova « rappel de rendez-vous nouvelle génération (RCS) », 4 visuels 1080x1350. BIENTÔT : aucune date, aucun prix.
Illustrations = données fictives (Institut Belle & Zen = salon de démonstration). À valider par Karim.  python3 outil/gloova_carrousel_rcs.py [C|R|N]"""
import asyncio, os, sys
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-rappel-nouveau'; os.makedirs(O,exist_ok=True)
BG=sys.argv[1] if len(sys.argv)>1 else 'R'
ILL="Illustration, données fictives"
VERT='#1F8A5B'
def badge(sz=26): return f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{sz}px;height:{sz}px;border-radius:50%;background:{VERT};color:#fff;font:800 {int(sz*.62)}px J">✓</span>'
PHOTO=b64('/home/claude/visuels-jbkt/banque/photos-ia/gloova-acompte.jpg')
def statut(k):
    bat=f'<span style="display:inline-block;width:{int(40*k)}px;height:{int(19*k)}px;border:{max(2,int(2*k))}px solid {NOIR};border-radius:{int(6*k)}px;padding:{max(1,int(2*k))}px"><span style="display:block;width:78%;height:100%;background:{NOIR};border-radius:{int(3*k)}px"></span></span>'
    bars=''.join(f'<span style="display:inline-block;width:{int(5*k)}px;height:{int((7+4*i)*k)}px;background:{NOIR};border-radius:{int(2*k)}px;margin-right:{int(3*k)}px"></span>' for i in range(4))
    return f'<div style="display:flex;justify-content:space-between;align-items:center;padding:{int(20*k)}px {int(34*k)}px {int(6*k)}px;font:700 {int(24*k)}px J;color:{NOIR}"><span>9:41</span><span style="display:flex;align-items:flex-end;gap:{int(8*k)}px">{bars}{bat}</span></div>'
def entete(k=1,nom='Gloova',verif=True):
    av=(f'<img src="{FB}" style="height:{int(34*k)}px">' if nom=='Gloova' else f'<span style="font:700 {int(22*k)}px J;color:#fff">B&amp;Z</span>')
    return (statut(k)+f'<div style="position:relative;display:flex;flex-direction:column;align-items:center;gap:{int(5*k)}px;padding:{int(6*k)}px 0 {int(14*k)}px;border-bottom:1px solid #E6E1DE;background:#F7F4F2">'
      f'<span style="position:absolute;left:{int(24*k)}px;top:{int(14*k)}px;font:500 {int(44*k)}px J;color:#2563C9;line-height:1">‹</span>'
      f'<div style="width:{int(62*k)}px;height:{int(62*k)}px;border-radius:50%;background:{NOIR if nom=="Gloova" else FRAMB};display:flex;align-items:center;justify-content:center">{av}</div>'
      f'<div style="display:flex;align-items:center;gap:{int(7*k)}px;font:700 {int(24*k)}px J;color:{NOIR}">{nom} {badge(int(22*k)) if verif else ""}</div>'
      +(f'<div style="font:600 {int(17*k)}px J;color:{VERT}">Expéditeur vérifié</div>' if verif else '')+'</div>'
      f'<div style="text-align:center;padding:{int(14*k)}px 0 {int(2*k)}px;font:600 {int(17*k)}px J;color:#8E8A87">Aujourd\'hui 10:02</div>')
IC={'pin':'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.6"/>',
    'tel':'<path d="M6.5 3.5h3l1.5 4-2 1.5a12 12 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.700a2 2 0 0 1 2-2.2z"/>',
    'cal':'<rect x="3.5" y="5" width="17" height="15.500" rx="3"/><path d="M3.500 10h17M8 3v4M16 3v4"/>'}
def ico(n,sz): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="#2563C9" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round">{IC[n]}</svg>'
def carte_rcs(k=1):
    b=lambda t,i: f'<div style="display:flex;align-items:center;justify-content:center;gap:{int(12*k)}px;padding:{int(17*k)}px 0;border-top:1px solid #ECE6E3;font:600 {int(25*k)}px J;color:#2563C9"><span style="font-size:{int(27*k)}px;line-height:1">{i}</span>{t}</div>'
    return (f'<div style="width:90%;margin:0 auto"><div style="border-radius:{int(28*k)}px;overflow:hidden;background:#fff;border:1px solid #E6E1DE;box-shadow:0 {int(8*k)}px {int(22*k)}px rgba(29,31,32,.08);color:{NOIR}">'
      f'<div style="height:{int(175*k)}px;background:url({PHOTO}) center 60%/cover"></div>'
      f'<div style="padding:{int(20*k)}px {int(24*k)}px {int(18*k)}px"><div style="font:700 {int(17*k)}px J;letter-spacing:.12em;text-transform:uppercase;color:{FRAMB}">C\'est demain</div>'
      f'<div style="margin-top:{int(6*k)}px;font:700 {int(33*k)}px/1.1 J;letter-spacing:-.02em">Institut Belle &amp; Zen</div>'
      f'<div style="margin-top:{int(8*k)}px;font:600 {int(25*k)}px J">Mardi à 14:00</div><div style="margin-top:{int(3*k)}px;font:500 {int(23*k)}px J;color:{GRIS2}">Soin visage éclat</div></div>'
      +b('Itinéraire','📍')+b('Appeler le salon','📞')+b('Gérer mon rendez-vous','🗓️')+'</div></div>')
def tel(inner,w=470,h=900):
    k=w/470
    barre=f'<div style="position:absolute;left:0;right:0;bottom:0;padding:{int(12*k)}px {int(18*k)}px {int(30*k)}px;background:#fff;display:flex;align-items:center;gap:{int(12*k)}px"><span style="width:{int(44*k)}px;height:{int(44*k)}px;border-radius:50%;background:#EDEAE8;display:flex;align-items:center;justify-content:center;font:500 {int(30*k)}px J;color:#8E8A87">+</span><span style="flex:1;padding:{int(11*k)}px {int(20*k)}px;border-radius:999px;border:1px solid #DAD5D2;font:500 {int(21*k)}px J;color:#A8A4A1">Message</span></div>'
    btn=lambda side,top,hh: f'<div style="position:absolute;{side}:-{max(3,int(5*k))}px;top:{int(top*k)}px;width:{max(4,int(7*k))}px;height:{int(hh*k)}px;border-radius:{int(4*k)}px;background:linear-gradient(90deg,#1b1c1e,#6a6c71 45%,#2a2b2e)"></div>'
    metal='linear-gradient(135deg,#8e9096 0%,#3a3b3f 18%,#1d1e20 50%,#4b4d52 82%,#9a9ca2 100%)'
    return (f'<div style="position:relative;width:{w}px;height:{h}px;filter:drop-shadow(0 {int(46*k)}px {int(50*k)}px rgba(29,31,32,.30)) drop-shadow(0 {int(8*k)}px {int(12*k)}px rgba(29,31,32,.22))">'
      +btn('left',150,34)+btn('left',215,66)+btn('left',295,66)+btn('right',240,108)
      +f'<div style="position:absolute;inset:0;border-radius:{int(74*k)}px;background:{metal};padding:{max(4,int(6*k))}px"><div style="width:100%;height:100%;border-radius:{int(69*k)}px;background:#050506;padding:{int(11*k)}px">'
      f'<div style="position:relative;width:100%;height:100%;border-radius:{int(58*k)}px;background:#fff;overflow:hidden"><div style="position:absolute;left:50%;top:{int(14*k)}px;margin-left:-{int(50*k)}px;width:{int(100*k)}px;height:{int(30*k)}px;border-radius:999px;background:#050506;z-index:2"><span style="position:absolute;right:{int(12*k)}px;top:50%;margin-top:-{int(5*k)}px;width:{int(10*k)}px;height:{int(10*k)}px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#2b3550,#0a0b10 70%)"></span></div>{inner}{barre}'
      f'<div style="position:absolute;left:50%;bottom:{int(7*k)}px;margin-left:-{int(70*k)}px;width:{int(140*k)}px;height:{max(4,int(5*k))}px;border-radius:99px;background:#111;z-index:3"></div>'
      f'<div style="position:absolute;inset:0;background:linear-gradient(118deg,rgba(255,255,255,.16) 0%,rgba(255,255,255,.05) 22%,rgba(255,255,255,0) 38%);pointer-events:none;z-index:4"></div></div></div></div></div>')
def sms(k=1):
    return (statut(k)+f'<div style="position:relative;text-align:center;padding:{int(8*k)}px 0 {int(14*k)}px;border-bottom:1px solid #E6E1DE;background:#F7F4F2"><span style="position:absolute;left:{int(24*k)}px;top:{int(8*k)}px;font:500 {int(44*k)}px J;color:#2563C9;line-height:1">‹</span><div style="margin:0 auto;width:{int(62*k)}px;height:{int(62*k)}px;border-radius:50%;background:#B9B5B2"></div><div style="margin-top:{int(5*k)}px;font:700 {int(24*k)}px J;color:{NOIR}">38 200</div></div>'
      f'<div style="text-align:center;padding:{int(14*k)}px 0 {int(6*k)}px;font:600 {int(17*k)}px J;color:#8E8A87">Aujourd\'hui 10:02</div>'
      f'<div style="margin:{int(8*k)}px {int(60*k)}px 0 {int(20*k)}px;padding:{int(16*k)}px {int(20*k)}px;border-radius:{int(26*k)}px {int(26*k)}px {int(26*k)}px {int(6*k)}px;background:#EDEAE8;font:500 {int(24*k)}px/1.35 J;color:{NOIR}">Rappel : rendez-vous demain mardi à 14:00, Institut Belle &amp; Zen.</div>')
dk=BG=='N'
num=lambda n: f'<div style="position:absolute;right:80px;top:78px;font:700 26px J;color:{ROSEV if dk else FRAMB}">{n}/4</div>'
p1=base(BG,f"""{num(1)}<div style="position:absolute;left:80px;right:80px;top:330px">{surx("Bientôt sur Gloova",dk)}<div style="margin-top:24px;font:500 124px/1.0 J;letter-spacing:-.05em">{H("Le rappel de rendez-vous [change de dimension].",dk)}</div>{para("Ça arrive : fini le simple SMS. Glisse 👉",dk,36)}</div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J">gloova.fr</div>""")
p1b=base(BG,f"""{num(1)}<div style="position:absolute;left:80px;right:80px;top:160px">{surx("Bientôt sur Gloova",dk)}<div style="margin-top:20px;font:500 78px/1.0 J;letter-spacing:-.05em">{H("Le rappel de rendez-vous [change de dimension].",dk)}</div></div>
<div style="position:absolute;left:270px;top:385px">{tel(entete(.9)+f'<div style="padding:8px 0 0">{carte_rcs(.9)}</div>',540,905)}</div>{fic(ILL,dk)}""")
p2=base(BG,f"""{num(2)}<div style="position:absolute;left:80px;top:200px;width:430px"><div style="font:500 70px/1.03 J;letter-spacing:-.045em">{H("Un vrai message [illustré].",dk)}</div>
{para("Le logo Gloova avec le badge « expéditeur vérifié », une image, le nom du salon, la date et l'heure.",dk,30)}
{para("Et sous le message, trois boutons.",dk,30)}
{para("Il arrive dans l'application Messages du téléphone, sur les iPhone et Android récents. [Rien à installer.]",dk,30)}</div>
<div style="position:absolute;left:540px;top:210px">{tel(entete()+f'<div style="padding:8px 0 0">{carte_rcs(1.0)}</div>',470,960)}</div>{fic(ILL,dk)}""")
col=lambda t,t2,inner,x: f'<div style="position:absolute;left:{x}px;top:455px;width:308px"><div style="font:700 21px J;letter-spacing:.12em;text-transform:uppercase;color:{ROSEV if dk else FRAMB}">{t}</div><div style="margin:6px 0 18px;font:600 25px J;height:32px">{t2}</div>{inner}</div>'
ecran=lambda nom,v: tel(entete(.56,nom,v)+f'<div style="padding:5px 0 0">{carte_rcs(.56)}</div>',308,550)
p3=base(BG,f"""{num(3)}<div style="position:absolute;left:80px;right:80px;top:170px"><div style="font:500 80px/1.03 J;letter-spacing:-.045em">{H("Avant, un SMS. Bientôt, [bien plus].",dk)}</div>{para("Envoyé par Gloova, ou au nom de ton salon avec son logo.",dk,30)}</div>
{col("Aujourd'hui","Un SMS",tel(sms(.6),308,420),70)}{col("Bientôt","Envoyé par Gloova",ecran("Gloova",True),386)}{col("Bientôt","Au nom de ton salon",ecran("Institut Belle &amp; Zen",False),702)}{fic(ILL,dk)}""")
p4=base(BG,f"""{num(4)}<div style="position:absolute;left:80px;right:80px;top:300px">{surx("Ça arrive",dk)}<div style="margin-top:24px;font:500 108px/1.0 J;letter-spacing:-.05em">{H("Bientôt pour les formules [Pro+ et Ultra].",dk)}</div>
{para("La formule Pro garde ses rappels par SMS.",dk,34)}{para("Et si le téléphone du client n'affiche pas le nouveau message, il reçoit un SMS classique à la place.",dk,34)}</div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J">gloova.fr</div>""")

def story_rcs(bg):
    d=bg=='N'; c='#fff' if d else NOIR
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>
<div style="position:absolute;left:90px;top:230px;display:flex;align-items:center;gap:14px"><img src="{FB if d else FN}" style="height:52px"><span style="font:800 40px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;right:90px;top:320px">{surx("Bientôt sur Gloova",d)}<div style="margin-top:22px;font:500 92px/1.0 J;letter-spacing:-.05em">{H("Le rappel de rendez-vous [change de dimension].",d)}</div></div>
<div style="position:absolute;left:240px;top:705px">{tel(entete(.92)+f'<div style="padding:8px 0 0">{carte_rcs(.92)}</div>',600,940)}</div>
<div style="position:absolute;left:90px;right:90px;bottom:215px;display:flex;justify-content:space-between;font:600 26px J;color:{"rgba(255,255,255,.6)" if d else GRIS2}"><span>Bientôt pour les formules Pro+ et Ultra</span><span>{ILL}</span></div></body></html>"""

def duo(bg):
    d=bg=='N'
    col=lambda t,nom,v,x: f'<div style="position:absolute;left:{x}px;top:430px;width:445px"><div style="font:700 24px J;letter-spacing:.12em;text-transform:uppercase;color:{ROSEV if d else FRAMB};margin-bottom:20px">{t}</div>{tel(entete(.8,nom,v)+f'<div style="padding:8px 0 0">{carte_rcs(.76)}</div>',445,770)}</div>'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:160px">{surx("Bientôt sur Gloova",d)}<div style="margin-top:20px;font:500 74px/1.0 J;letter-spacing:-.05em">{H("Le rappel de rendez-vous [change de dimension].",d)}</div></div>
{col("Envoyé par Gloova","Gloova",True,80)}{col("Ou au nom de ton salon","Institut Belle &amp; Zen",False,555)}{fic(ILL,d)}""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([p1,p2,p3,p4],1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{O}/rappel-{i}-{BG}.jpg',type='jpeg',quality=92)
        for n,h in [('1b',p1b),('duo',duo(BG)),('fb',p2.replace(num(2),'').replace('top:200px;width:430px"><div style="font:500 70px','top:190px;width:430px">'+surx("Bientôt sur Gloova",dk)+'<div style="margin-top:18px;font:500 70px',1))]:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{O}/rappel-{n}-{BG}.jpg',type='jpeg',quality=92)
        await pg.set_viewport_size({'width':1080,'height':1920})
        await pg.set_content(story_rcs(BG)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{O}/rappel-story-{BG}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
