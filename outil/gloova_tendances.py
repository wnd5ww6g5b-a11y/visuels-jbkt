"""Carrousels Gloova « Tendances du mois » (janvier 2027) : ongles, maquillage, coiffure. 1080x1350, photo plein cadre + grand numéro (mise en page retenue par Karim le 29/12).
Photos IA dans banque/photos-ia/tendances. Tendances relevées dans la presse beauté et chez les marques (déc. 2026). À valider par Karim avant publication."""
import asyncio, os
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-tendances'; os.makedirs(O,exist_ok=True)
PH='/home/claude/visuels-jbkt/banque/photos-ia/tendances-soul/janv27-'
MOIS="Janvier 2027"; IA="Images créées par IA"
def ph(k,pos='center'): return f'background:url({b64(PH+k+".jpg")}) {pos}/cover'
def page(html): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:J}}</style></head><body>{html}</body></html>'
LOGO=f'<div style="position:absolute;left:44px;top:44px;padding:14px 22px;border-radius:999px;background:rgba(255,255,255,.92);display:flex;align-items:center;gap:12px"><img src="{FN}" style="height:40px"><span style="font:800 32px J;letter-spacing:-.03em;color:{NOIR}">Gloova</span></div>'
def slide(n,tot,k,nom,quoi,pos):
    sz=96 if len(nom)<=14 else 80
    return page(f"""<div style="position:absolute;inset:0;{ph(k,pos)}"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:620px;background:linear-gradient(180deg,rgba(29,31,32,0),rgba(29,31,32,.80) 64%)"></div>{LOGO}
<div style="position:absolute;right:44px;top:50px;padding:12px 22px;border-radius:999px;background:rgba(29,31,32,.55);color:#fff;font:700 24px J">{n}/{tot}</div>
<div style="position:absolute;left:72px;right:72px;bottom:84px;color:#fff"><div style="display:flex;align-items:baseline;gap:22px"><span style="font:500 150px/0.9 J;letter-spacing:-.06em;color:{ROSEV}">{n-1:02d}</span><span style="font:500 {sz}px/1.0 J;letter-spacing:-.05em">{nom}</span></div>
<p style="margin-top:20px;font:500 33px/1.35 J;color:rgba(255,255,255,.9)">{quoi}</p></div>
<div style="position:absolute;right:44px;bottom:30px;font:500 18px J;color:rgba(255,255,255,.7)">{IA}</div>""")
def cover(k,sur,titre,pos):
    return page(f"""<div style="position:absolute;inset:0;{ph(k,pos)}"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(29,31,32,.05) 30%,rgba(29,31,32,.82) 82%)"></div>{LOGO}
<div style="position:absolute;left:72px;right:72px;bottom:120px;color:#fff"><div style="font:700 24px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV}">{sur} · {MOIS}</div>
<div style="margin-top:18px;font:500 116px/0.98 J;letter-spacing:-.05em">{H(titre,True)}</div></div>
<div style="position:absolute;left:72px;bottom:56px;font:700 28px J;color:#fff">Glisse 👉</div><div style="position:absolute;right:44px;bottom:30px;font:500 18px J;color:rgba(255,255,255,.7)">{IA}</div>""")
def fin(tot,q,bg='R'):
    return base(bg,f"""<div style="position:absolute;right:80px;top:78px;font:700 26px J;color:{FRAMB}">{tot}/{tot}</div>
<div style="position:absolute;left:80px;right:80px;top:300px">{surx("À toi",False)}<div style="margin-top:22px;font:500 112px/1.0 J;letter-spacing:-.05em">{H(q,False)}</div>{para("Dis-le en commentaire. Et enregistre ce post pour tes prochains rendez-vous.",False,36)}</div>
<div style="position:absolute;left:80px;bottom:90px;font:700 30px J">gloova.fr · lien en bio</div>""")
S={
 'ongles':dict(cov=('ongles-cerise-noire',"Tendances ongles","Les 5 demandes de [janvier].",'center'),fin="Laquelle on te [demande déjà] ?",items=[
   ('ongles-cerise-noire',"Cerise noire","Un rouge très profond, presque noir.",'center'),('ongles-brun-chocolat',"Brun chocolat","Le nouveau neutre de l'hiver.",'center'),
   ('ongles-french-velours',"French velours","Une pointe foncée, au fini velouté.",'center'),('ongles-blanc-laiteux',"Blanc laiteux","Doux, un peu transparent, il va avec tout.",'center'),
   ('ongles-fini-mat',"Fini mat","Effet velours, sur les teintes profondes.",'center')]),
 'maquillage':dict(cov=('maq-regard-givre',"Tendances maquillage","Les 4 maquillages de [janvier].",'center top'),fin="Lequel on te [demande déjà] ?",items=[
   ('maq-levres-baies',"Lèvres baies","Mûre, cassis, cerise noire : la bouche s'assombrit.",'center top'),('maq-regard-givre',"Regard givré","Argent, nacre, champagne sur les paupières.",'center top'),
   ('maq-joues-terracotta',"Joues terracotta","Un blush chaud, posé haut sur les pommettes.",'center top'),('maq-smoky-fondu',"Smoky fondu","Un regard estompé, sans trait net.",'center top')]),
 'coiffure':dict(cov=('coif-bordeaux',"Tendances coiffure","Les 4 coiffures de [janvier].",'center top'),fin="Laquelle on te [demande déjà] ?",items=[
   ('coif-butterfly',"Butterfly cut","Longueurs dégradées, mouvement années 90.",'center top'),('coif-volume',"Volume généreux","Le brushing qui a du ressort revient.",'center top'),
   ('coif-tresses',"Tresses travaillées","Des tresses intégrées à un chignon bas.",'center top'),('coif-bordeaux',"Bordeaux","La couleur profonde de l'hiver.",'center top')]),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for nom,d in S.items():
            tot=len(d['items'])+2
            P=[cover(*d['cov'])]+[slide(i+2,tot,*it) for i,it in enumerate(d['items'])]+[fin(tot,d['fin'])]
            for i,h in enumerate(P,1):
                await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
                await pg.screenshot(path=f'{O}/{nom}-janvier-{i}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
