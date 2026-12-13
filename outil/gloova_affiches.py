"""Idées d'affiches mobilier urbain (abribus 120 x 176 cm) Gloova, nouvelle DA."""
import asyncio, os
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/affiches'; os.makedirs(O,exist_ok=True)
W,Hh=1200,1760
def aff(bg,body,small=''):
    dk=bg=='N'; c='#fff' if dk else NOIR
    logo=f'<div style="display:flex;align-items:center;gap:16px"><img src="{FB if dk else FN}" style="height:64px"><span style="font:800 56px J;letter-spacing:-.03em">Gloova</span></div>'
    foot=f'<div style="position:absolute;left:90px;right:90px;bottom:90px;display:flex;justify-content:space-between;align-items:flex-end">{logo}<div style="text-align:right;font:600 34px/1.4 J;color:{"rgba(255,255,255,.75)" if dk else GRIS2}">{small}<br><b style="color:{c};font-weight:800">gloova.fr</b></div></div>'
    return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{Hh}px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>{body}{foot}</body></html>'
def notif(t,b,time,dk=True):
    return f'<div style="padding:40px 44px;border-radius:52px;background:{"rgba(255,255,255,.1)" if dk else "#fff"};display:flex;gap:30px;align-items:center;box-shadow:0 30px 80px rgba(0,0,0,.25)"><div style="width:110px;height:110px;border-radius:30px;background:#6E6E73;color:#fff;display:flex;align-items:center;justify-content:center;font:800 52px J;flex:none">{t[0]}</div><div style="flex:1"><div style="display:flex;justify-content:space-between;font:700 44px J"><span>{t}</span><span style="font:500 34px J;opacity:.6">{time}</span></div><div style="font:500 44px/1.3 J;opacity:.85;margin-top:8px">{b}</div></div></div>'
A={
 '1-23h47':aff('N',f"""<div style="position:absolute;left:90px;right:90px;top:120px;font:300 300px/1 J;letter-spacing:-.03em">23:47</div>
<div style="position:absolute;left:90px;right:90px;top:480px">{notif("Inès","Coucou 😊 t'aurais une place demain 8 h ? 🙏","maintenant")}</div>
<div style="position:absolute;left:90px;right:90px;top:900px;font:500 150px/1.0 J;letter-spacing:-.05em">Elle réserve seule.<br>{hlx("Toi, tu dors.",True)}</div>""","Réservation en ligne pour les pros de la beauté"),
 '2a-phrase-5min':aff('C',f"""<div style="position:absolute;left:90px;right:90px;top:200px;font:500 300px/.8 J;color:{ROSEV}">“</div>
<div style="position:absolute;left:90px;right:90px;top:380px;font:500 170px/1.0 J;letter-spacing:-.05em">Je suis là<br>dans 5 min.</div>
<div style="position:absolute;left:90px;top:800px;font:500 56px J;color:{GRIS2}">(25 minutes plus tard)</div>
<div style="position:absolute;left:90px;right:90px;top:1100px;font:500 78px/1.1 J;letter-spacing:-.04em">Les pros de la beauté<br>ont {hl("leur app")}.</div>""","Rappel la veille · Réservation en ligne"),
 '2b-phrase-dispo':aff('R',f"""<div style="position:absolute;left:90px;right:90px;top:200px;font:500 300px/.8 J;color:{FRAMB}">“</div>
<div style="position:absolute;left:90px;right:90px;top:380px;font:500 170px/1.0 J;letter-spacing:-.05em">T'as une dispo<br>samedi ?</div>
<div style="position:absolute;left:90px;top:1000px;font:500 56px J;color:{GRIS2}">(le 15e message de la journée)</div>
<div style="position:absolute;left:90px;right:90px;top:1200px;font:500 78px/1.1 J;letter-spacing:-.04em">Les pros de la beauté<br>ont {hl("leur app")}.</div>""","Tes clientes réservent seules"),
 '3-24h':aff('R',f"""<div style="position:absolute;left:90px;right:90px;top:260px;font:500 200px/1.0 J;letter-spacing:-.05em">Ton institut<br>est ouvert<br>{hl("24 h/24.")}</div>
<div style="position:absolute;left:90px;right:90px;top:960px;font:500 200px/1 J;letter-spacing:-.05em;color:{FRAMB}">Toi, non.</div>""","Réservation en ligne · Gratuit pour commencer"),
 '4-zero-commission':aff('C',f"""<div style="position:absolute;left:90px;right:90px;top:150px;font:500 440px/.9 J;letter-spacing:-.07em">0 %</div>
<div style="position:absolute;left:90px;right:90px;top:600px;font:500 140px/1.0 J;letter-spacing:-.05em">de commission.<br>{hl("Sur tout.")}</div>
<div style="position:absolute;left:90px;right:90px;top:1000px;font:500 52px/1.4 J;color:{GRIS2}">Rendez-vous, acomptes, cartes cadeaux, boutique.<br>Prix fixe, sans engagement.</div>""","L'agenda des pros de la beauté"),
 '5-strasbourg':aff('N',f"""<div style="position:absolute;left:90px;right:90px;top:180px;font:700 40px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV}">Strasbourg</div>
<div style="position:absolute;left:90px;right:90px;top:260px;font:500 150px/1.0 J;letter-spacing:-.05em">Tes clientes réservent à {hlx("23&nbsp;h.",True)}</div>
<div style="position:absolute;left:90px;right:90px;top:820px">{notif("Nouvelle réservation","Soin visage · demain 8:00","23:47")}</div>
<div style="position:absolute;left:90px;right:90px;top:1150px;font:500 64px/1.2 J;color:rgba(255,255,255,.75)">Même quand ton institut est fermé.</div>""","Exemple fictif · Réservation en ligne"),
 '6-agenda':aff('N',f"""<div style="position:absolute;left:90px;right:90px;top:150px;font:500 130px/1.0 J;letter-spacing:-.05em">Ton agenda<br>{hlx("se remplit",True)}<br>pendant tes soins.</div>
<div style="position:absolute;left:400px;top:620px">{telx(S("04-agenda-jour"),380,True)}</div>
<div style="position:absolute;left:90px;top:1380px;font:500 26px J;color:rgba(255,255,255,.5);width:260px">Écran de l'app, données fictives</div>""","Gratuit pour commencer"),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':W,'height':Hh})
        for n,h in A.items():
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
