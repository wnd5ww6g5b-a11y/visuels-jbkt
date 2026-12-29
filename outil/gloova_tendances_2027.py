"""Gloova - couvertures « Tendances du mois » pour toute l'annee 2027 (ongles, maquillage, coiffure), DA « campagne » retenue par Karim le 29/12/2026.
Photos IA (Higgsfield Soul 2.0, gratuites) dans banque/photos-ia/tendances-campagne/2027/<mois>-<ongles|maq|coif>.jpg.
Les pages interieures (les tendances elles-memes) se font chaque mois avec gloova_tendances.py, a partir de vraies sources.
Usage : python3 outil/gloova_tendances_2027.py"""
import asyncio, os
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-tendances-2027'; os.makedirs(O,exist_ok=True)
PH='/home/claude/visuels-jbkt/banque/photos-ia/tendances-campagne/2027/'
MOIS=[('janv','janvier'),('fev','février'),('mars','mars'),('avr','avril'),('mai','mai'),('juin','juin'),('juil','juillet'),('aout','août'),('sept','septembre'),('oct','octobre'),('nov','novembre'),('dec','décembre')]
TH=[('ongles','Tendances ongles','Les ongles'),('maq','Tendances maquillage','Les maquillages'),('coif','Tendances coiffure','Les coiffures')]
POS={'mars-ongles':'60% center'}
def page(html): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:J}}</style></head><body>{html}</body></html>'
LOGO=f'<div style="position:absolute;left:44px;top:44px;padding:14px 22px;border-radius:999px;background:rgba(255,255,255,.92);display:flex;align-items:center;gap:12px"><img src="{FN}" style="height:40px"><span style="font:800 32px J;letter-spacing:-.03em;color:{NOIR}">Gloova</span></div>'
def cover(k,sur,titre,mois):
    de="d'" if mois[0] in 'aoAO' else 'de '
    return page(f"""<div style="position:absolute;inset:0;background:url({b64(PH+k+'.jpg')}) {POS.get(k,'center top')}/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(29,31,32,0) 50%,rgba(29,31,32,.60) 90%)"></div>{LOGO}
<div style="position:absolute;left:72px;right:72px;bottom:120px;color:#fff;text-shadow:0 2px 22px rgba(29,31,32,.55)"><div style="font:700 24px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV}">{sur} · {mois} 2027</div>
<div style="margin-top:18px;font:500 116px/0.98 J;letter-spacing:-.05em">{H(f'{titre} {de}[{mois}].',True)}</div></div>
<div style="position:absolute;left:72px;bottom:56px;font:700 28px J;color:#fff">Glisse 👉</div>""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for m,nom in MOIS:
            for t,sur,ti in TH:
                await pg.set_content(cover(f'{m}-{t}',sur,ti,nom)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'{O}/{m}-{t}-couverture.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
