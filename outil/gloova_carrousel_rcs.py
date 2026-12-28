"""Carrousel Instagram Gloova « rappel de rendez-vous nouvelle génération (RCS) », 4 visuels 1080x1350. BIENTÔT : aucune date, aucun prix.
Illustrations = données fictives (Institut Belle & Zen = salon de démonstration). À valider par Karim.  python3 outil/gloova_carrousel_rcs.py [C|R|N]"""
import asyncio, os, sys
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-rcs'; os.makedirs(O,exist_ok=True)
BG=sys.argv[1] if len(sys.argv)>1 else 'R'
ILL="Illustration, données fictives"
VERT='#1F8A5B'
def badge(sz=26): return f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{sz}px;height:{sz}px;border-radius:50%;background:{VERT};color:#fff;font:800 {int(sz*.62)}px J">✓</span>'
def entete(k=1,nom='Gloova',verif=True):
    av=(f'<img src="{FB}" style="height:{int(40*k)}px">' if nom=='Gloova' else f'<span style="font:700 {int(26*k)}px J;color:#fff;letter-spacing:.02em">B&amp;Z</span>')
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:{int(8*k)}px;padding:{int(22*k)}px 0 {int(18*k)}px;border-bottom:1px solid #ECE6E3">'
      f'<div style="width:{int(72*k)}px;height:{int(72*k)}px;border-radius:50%;background:{NOIR if nom=="Gloova" else FRAMB};display:flex;align-items:center;justify-content:center">{av}</div>'
      f'<div style="display:flex;align-items:center;gap:{int(8*k)}px;font:700 {int(28*k)}px J;color:{NOIR}">{nom} {badge(int(26*k)) if verif else ""}</div>'
      f'<div style="font:600 {int(19*k)}px J;color:{VERT if verif else GRIS2}">{"Expéditeur vérifié" if verif else "&nbsp;"}</div></div>')
def carte_rcs(k=1):
    b=lambda t,i: f'<div style="display:flex;align-items:center;justify-content:center;gap:{int(12*k)}px;padding:{int(19*k)}px 0;border-top:1px solid #ECE6E3;font:700 {int(27*k)}px J;color:#2563C9"><span style="font-size:{int(26*k)}px">{i}</span>{t}</div>'
    return (f'<div style="border-radius:{int(30*k)}px;overflow:hidden;background:#fff;border:1px solid #ECE6E3;box-shadow:0 {int(14*k)}px {int(34*k)}px rgba(29,31,32,.10);color:{NOIR}">'
      f'<div style="height:{int(210*k)}px;background:linear-gradient(135deg,{ROSEP},{ROSEV});display:flex;align-items:center;justify-content:center"><img src="{FN}" style="height:{int(92*k)}px;opacity:.9"></div>'
      f'<div style="padding:{int(24*k)}px {int(28*k)}px {int(22*k)}px"><div style="font:700 {int(20*k)}px J;letter-spacing:.12em;text-transform:uppercase;color:{FRAMB}">C\'est demain</div>'
      f'<div style="margin-top:{int(8*k)}px;font:700 {int(38*k)}px/1.1 J;letter-spacing:-.02em">Institut Belle &amp; Zen</div>'
      f'<div style="margin-top:{int(8*k)}px;font:600 {int(28*k)}px J">Mardi à 14:00</div><div style="margin-top:{int(4*k)}px;font:500 {int(26*k)}px J;color:{GRIS2}">Soin visage éclat</div></div>'
      +b('Itinéraire','📍')+b('Appeler le salon','📞')+b('Gérer mon rendez-vous','🗓️')+'</div>')
def tel(inner,w=470,h=900):
    return f'<div style="width:{w}px;height:{h}px;border-radius:64px;background:{NOIR};padding:13px;box-shadow:0 40px 80px rgba(29,31,32,.25)"><div style="width:100%;height:100%;border-radius:52px;background:#FAF7F5;overflow:hidden">{inner}</div></div>'
def sms(k=1):
    return (f'<div style="text-align:center;font:600 {int(22*k)}px J;color:{GRIS2};padding:{int(22*k)}px 0 {int(16*k)}px;border-bottom:1px solid #ECE6E3">38 200</div>'
      f'<div style="margin:{int(26*k)}px {int(20*k)}px 0;padding:{int(20*k)}px {int(22*k)}px;border-radius:{int(26*k)}px {int(26*k)}px {int(26*k)}px {int(6*k)}px;background:#E9E6E4;font:500 {int(25*k)}px/1.35 J;color:{NOIR}">Rappel : rendez-vous demain mardi à 14:00, Institut Belle &amp; Zen.</div>')
dk=BG=='N'
num=lambda n: f'<div style="position:absolute;right:80px;top:78px;font:700 26px J;color:{ROSEV if dk else FRAMB}">{n}/4</div>'
p1=base(BG,f"""{num(1)}<div style="position:absolute;left:80px;right:80px;top:330px">{surx("Bientôt sur Gloova",dk)}<div style="margin-top:24px;font:500 124px/1.0 J;letter-spacing:-.05em">{H("Le rappel de rendez-vous [change de dimension].",dk)}</div>{para("Ça arrive : fini le simple SMS. Glisse 👉",dk,36)}</div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J">gloova.fr</div>""")
p1b=base(BG,f"""{num(1)}<div style="position:absolute;left:80px;right:80px;top:160px">{surx("Bientôt sur Gloova",dk)}<div style="margin-top:20px;font:500 78px/1.0 J;letter-spacing:-.05em">{H("Le rappel de rendez-vous [change de dimension].",dk)}</div></div>
<div style="position:absolute;left:270px;top:385px">{tel(entete(1.05)+f'<div style="padding:22px 20px 0">{carte_rcs(1.05)}</div>',540,900)}</div>{fic(ILL,dk)}""")
p2=base(BG,f"""{num(2)}<div style="position:absolute;left:80px;top:200px;width:430px"><div style="font:500 70px/1.03 J;letter-spacing:-.045em">{H("Un vrai message [illustré].",dk)}</div>
{para("Le logo Gloova avec le badge « expéditeur vérifié », une image, le nom du salon, la date et l'heure.",dk,30)}
{para("Et sous le message, trois boutons.",dk,30)}
{para("Il arrive dans l'application Messages du téléphone, sur les iPhone et Android récents. [Rien à installer.]",dk,30)}</div>
<div style="position:absolute;left:540px;top:210px">{tel(entete()+f'<div style="padding:22px 18px 0">{carte_rcs(1.0)}</div>',470,960)}</div>{fic(ILL,dk)}""")
col=lambda t,inner,x: f'<div style="position:absolute;left:{x}px;top:400px;width:440px"><div style="font:700 24px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV if dk else FRAMB};margin-bottom:22px">{t}</div>{inner}</div>'
p3=base(BG,f"""{num(3)}<div style="position:absolute;left:80px;right:80px;top:170px"><div style="font:500 80px/1.03 J;letter-spacing:-.045em">{H("Avant, un SMS. Bientôt, [bien plus].",dk)}</div></div>
{col("Aujourd'hui",tel(sms(),440,560),80)}{col("Bientôt",tel(entete(.8)+f'<div style="padding:16px 14px 0">{carte_rcs(.74)}</div>',440,760),560)}{fic(ILL,dk)}""")
p4=base(BG,f"""{num(4)}<div style="position:absolute;left:80px;right:80px;top:300px">{surx("Ça arrive",dk)}<div style="margin-top:24px;font:500 108px/1.0 J;letter-spacing:-.05em">{H("Bientôt pour les formules [Pro+ et Ultra].",dk)}</div>
{para("La formule Pro garde ses rappels par SMS.",dk,34)}{para("Et si le téléphone du client n'affiche pas le nouveau message, il reçoit un SMS classique à la place.",dk,34)}</div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J">gloova.fr</div>""")

def story_rcs(bg):
    d=bg=='N'; c='#fff' if d else NOIR
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>
<div style="position:absolute;left:90px;top:230px;display:flex;align-items:center;gap:14px"><img src="{FB if d else FN}" style="height:52px"><span style="font:800 40px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;right:90px;top:320px">{surx("Bientôt sur Gloova",d)}<div style="margin-top:22px;font:500 92px/1.0 J;letter-spacing:-.05em">{H("Le rappel de rendez-vous [change de dimension].",d)}</div></div>
<div style="position:absolute;left:240px;top:705px">{tel(entete(1.05)+f'<div style="padding:24px 20px 0">{carte_rcs(1.05)}</div>',600,925)}</div>
<div style="position:absolute;left:90px;right:90px;bottom:215px;display:flex;justify-content:space-between;font:600 26px J;color:{"rgba(255,255,255,.6)" if d else GRIS2}"><span>Bientôt pour les formules Pro+ et Ultra</span><span>{ILL}</span></div></body></html>"""

def duo(bg):
    d=bg=='N'
    col=lambda t,nom,v,x: f'<div style="position:absolute;left:{x}px;top:430px;width:445px"><div style="font:700 24px J;letter-spacing:.12em;text-transform:uppercase;color:{ROSEV if d else FRAMB};margin-bottom:20px">{t}</div>{tel(entete(.8,nom,v)+f'<div style="padding:16px 14px 0">{carte_rcs(.76)}</div>',445,770)}</div>'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:160px">{surx("Bientôt sur Gloova",d)}<div style="margin-top:20px;font:500 74px/1.0 J;letter-spacing:-.05em">{H("Le rappel de rendez-vous [change de dimension].",d)}</div></div>
{col("Envoyé par Gloova","Gloova",True,80)}{col("Ou au nom de ton salon","Institut Belle &amp; Zen",False,555)}{fic(ILL,d)}""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate([p1,p2,p3,p4],1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{O}/rcs-{i}-{BG}.jpg',type='jpeg',quality=92)
        for n,h in [('1b',p1b),('duo',duo(BG))]:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{O}/rcs-{n}-{BG}.jpg',type='jpeg',quality=92)
        await pg.set_viewport_size({'width':1080,'height':1920})
        await pg.set_content(story_rcs(BG)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{O}/rcs-story-{BG}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
