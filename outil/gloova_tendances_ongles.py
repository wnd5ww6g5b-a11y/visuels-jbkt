"""Carrousel Gloova « Tendances ongles du mois » (janvier 2027), 1080x1350, photos IA (banque/photos-ia/ongles). Tendances relevées dans la presse beauté
et chez les marques (déc. 2026) : cerise noire, brun chocolat, french velours, blanc laiteux, fini mat. Maquette à valider par Karim."""
import asyncio, os
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-tendances'; os.makedirs(O,exist_ok=True)
PH='/home/claude/visuels-jbkt/banque/photos-ia/ongles/janv27-'
MOIS="Janvier 2027"; IA="Images créées par IA"
def ph(k,pos='center'): return f'background:url({b64(PH+k+".jpg")}) {pos}/cover'
def page(html): return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:J}}</style></head><body>{html}</body></html>'
def logo(dk): return f'<div style="display:flex;align-items:center;gap:12px"><img src="{FB if dk else FN}" style="height:40px"><span style="font:800 32px J;letter-spacing:-.03em;color:{"#fff" if dk else NOIR}">Gloova</span></div>'
def slide(bg,n,k,nom,quoi,astuce,pos='center'):
    dk=bg=='N'; c='#fff' if dk else NOIR
    return page(f"""<div style="position:absolute;left:0;right:0;top:0;height:910px;{ph(k,pos)}"></div>
<div style="position:absolute;left:44px;top:44px;padding:14px 22px;border-radius:999px;background:rgba(255,255,255,.92)">{logo(False)}</div>
<div style="position:absolute;right:44px;top:50px;padding:12px 22px;border-radius:999px;background:rgba(29,31,32,.62);color:#fff;font:700 24px J">{n}/7</div>
<div style="position:absolute;left:0;right:0;top:910px;bottom:0;background:{COL[bg]};color:{c};padding:46px 80px 0">
{surx(f"Tendance {n-1} · {MOIS}",dk)}<div style="margin-top:14px;font:500 92px/1.0 J;letter-spacing:-.05em">{H(nom,dk)}</div>
<p style="margin-top:18px;font:500 31px/1.35 J;color:{"rgba(255,255,255,.75)" if dk else GRIS2}">{quoi}</p>
<p style="margin-top:16px;font:600 29px/1.35 J"><span style="color:{ROSEV if dk else FRAMB}">Ton plus : </span>{astuce}</p></div>
<div style="position:absolute;right:44px;top:858px;font:500 19px J;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.6)">{IA}</div>""")
def cover():
    ks=['cerise-noire','french-velours','brun-chocolat','fini-mat']
    g=''.join(f'<div style="position:absolute;left:{(i%2)*544}px;top:{(i//2)*424}px;width:536px;height:416px;{ph(k)}"></div>' for i,k in enumerate(ks))
    return page(f"""<div style="position:absolute;inset:0;background:{FOND}"></div><div style="position:absolute;left:0;top:0;width:1080px;height:840px">{g}</div>
<div style="position:absolute;left:44px;top:44px;padding:14px 22px;border-radius:999px;background:rgba(255,255,255,.92)">{logo(False)}</div>
<div style="position:absolute;left:80px;right:80px;top:890px;color:{NOIR}">{surx(f"Tendances ongles · {MOIS}",False)}<div style="margin-top:16px;font:500 100px/0.98 J;letter-spacing:-.05em">{H("5 demandes que tu vas [entendre ce mois-ci].",False)}</div></div>
<div style="position:absolute;left:80px;bottom:56px;font:700 28px J;color:{NOIR}">Glisse 👉</div><div style="position:absolute;right:44px;bottom:56px;font:500 19px J;color:{GRIS2}">{IA}</div>""")
def fin(bg='R'):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;right:80px;top:78px;font:700 26px J;color:{ROSEV if dk else FRAMB}">7/7</div>
<div style="position:absolute;left:80px;right:80px;top:300px">{surx("À toi",dk)}<div style="margin-top:22px;font:500 112px/1.0 J;letter-spacing:-.05em">{H("Laquelle on te [demande déjà] ?",dk)}</div>{para("Dis-le en commentaire. Et enregistre ce post pour tes prochains rendez-vous.",dk,36)}</div>
<div style="position:absolute;left:80px;bottom:90px;font:700 30px J">gloova.fr · lien en bio</div>""")
P=[cover(),
 slide('C',2,'cerise-noire',"Cerise [noire]","Un rouge très profond, presque noir. La teinte des fêtes qui reste tout l'hiver.","superbe sur ongles courts, en fini très brillant."),
 slide('R',3,'brun-chocolat',"Brun [chocolat]","Les bruns chauds deviennent les nouveaux neutres de l'hiver.","propose-le à celles qui hésitent à quitter le nude."),
 slide('C',4,'french-velours',"French [velours]","La french revient, avec une pointe foncée au fini velouté.","une pointe fine suffit, sur une base nude."),
 slide('N',5,'blanc-laiteux',"Blanc [laiteux]","Un blanc doux, un peu transparent. Le « propre et soigné » de janvier.","idéal en première pose de l'année, ça va avec tout."),
 slide('C',6,'fini-mat',"Fini [mat]","Un top coat mat, effet velours, surtout sur les teintes profondes.","on change la finition, pas la couleur."),
 fin('R')]

# ---------- version B : photo plein cadre, texte posé dessus ----------
def slideB(n,k,nom,quoi,pos='center'):
    return page(f"""<div style="position:absolute;inset:0;{ph(k,pos)}"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(180deg,rgba(29,31,32,0),rgba(29,31,32,.78) 62%)"></div>
<div style="position:absolute;left:44px;top:44px;padding:14px 22px;border-radius:999px;background:rgba(255,255,255,.92)">{logo(False)}</div>
<div style="position:absolute;right:44px;top:50px;padding:12px 22px;border-radius:999px;background:rgba(29,31,32,.55);color:#fff;font:700 24px J">{n}/7</div>
<div style="position:absolute;left:72px;right:72px;bottom:84px;color:#fff"><div style="display:flex;align-items:baseline;gap:22px"><span style="font:500 150px/0.9 J;letter-spacing:-.06em;color:{ROSEV}">{n-1:02d}</span><span style="font:500 96px/1.0 J;letter-spacing:-.05em">{nom}</span></div>
<p style="margin-top:20px;font:500 33px/1.35 J;color:rgba(255,255,255,.88)">{quoi}</p></div>
<div style="position:absolute;right:44px;bottom:30px;font:500 18px J;color:rgba(255,255,255,.7)">{IA}</div>""")
def coverB():
    return page(f"""<div style="position:absolute;inset:0;{ph('cerise-noire','center')}"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(29,31,32,.10),rgba(29,31,32,.80) 78%)"></div>
<div style="position:absolute;left:44px;top:44px;padding:14px 22px;border-radius:999px;background:rgba(255,255,255,.92)">{logo(False)}</div>
<div style="position:absolute;left:72px;right:72px;bottom:120px;color:#fff"><div style="font:700 24px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV}">Tendances ongles · {MOIS}</div>
<div style="margin-top:18px;font:500 118px/0.98 J;letter-spacing:-.05em">Les 5 demandes de <span style="color:{ROSEV}">janvier</span>.</div></div>
<div style="position:absolute;left:72px;bottom:56px;font:700 28px J;color:#fff">Glisse 👉</div><div style="position:absolute;right:44px;bottom:30px;font:500 18px J;color:rgba(255,255,255,.7)">{IA}</div>""")
PB=[coverB(),slideB(2,'cerise-noire',"Cerise noire","Un rouge très profond, presque noir."),slideB(3,'brun-chocolat',"Brun chocolat","Le nouveau neutre de l'hiver."),
 slideB(4,'french-velours',"French velours","Une pointe foncée, au fini velouté."),slideB(5,'blanc-laiteux',"Blanc laiteux","Doux, un peu transparent, il va avec tout."),
 slideB(6,'fini-mat',"Fini mat","Effet velours, sur les teintes profondes."),fin('R')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(P,1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'{O}/ongles-janvier-{i}.jpg',type='jpeg',quality=92)
        for i,h in enumerate(PB,1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'{O}/ongles-janvier-B{i}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
