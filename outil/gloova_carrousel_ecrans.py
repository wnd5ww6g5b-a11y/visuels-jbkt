import asyncio
src=open('/home/claude/visuels-jbkt/outil/gloova_grille_v2.py').read()
exec(src[:src.index("V={}")])
O2='/home/claude/visuels-jbkt/images/gloova-grille-v2/ecrans'; os.makedirs(O2,exist_ok=True)
def sl(n,eye,t,sub,vis,fic):
    return page(f"""<div style="position:absolute;right:80px;top:80px;font:600 26px J;color:{GRIS2}">{n}/5</div>
<div style="position:absolute;left:80px;right:80px;top:170px">{sur(eye)}{titre(t,88)}<p style="margin-top:22px;font:500 28px/1.5 J;color:{GRIS2}">{sub}</p></div>
{vis}<div style="position:absolute;left:80px;bottom:80px;font:600 26px J;color:{GRIS2}">Glisse →</div>{FIC(fic)}""")
S={}
S['e2']=sl(2,"Sur iPad",f"Ta semaine, en {hl('grand')}.","Toute ton équipe sur un seul écran, à l'accueil du salon.",f'<div style="position:absolute;left:140px;top:540px">{ipad(b64(B+"/ecrans-app-F/2-ipad/05-agenda-semaine.png"),800)}</div>',"Écran de l'app, données fictives")
S['e3']=sl(3,"Sur iPhone",f"Ton salon, dans ta {hl('poche')}.","Ta journée dès que tu ouvres l'app, entre deux clientes.",f'<div style="position:absolute;left:365px;top:515px">{tel(ecran("02-accueil"),330)}</div>',"Écran de l'app, données fictives")
S['e4']=sl(4,"Pour tes clients",f"Ils réservent depuis leur {hl('téléphone')}.","Ta page de réservation s'ouvre depuis ta bio Insta, 24 h/24.",f'<div style="position:absolute;left:365px;top:515px">{tel(b64("/home/claude/ps_d.jpg"),330)}</div>',"Écran du site, données fictives")
S['e5']=page(f"""<div style="position:absolute;right:80px;top:80px;font:600 26px J;color:{GRIS2}">5/5</div>
<div style="position:absolute;left:80px;right:80px;top:300px">{sur("Un seul compte")}{titre(f"Partout, tout le temps, {hl('synchronisé')}.",100)}
<div style="margin-top:50px;display:flex;flex-direction:column">{''.join(f'<div style="padding:26px 0;border-top:1px solid {TRAIT};font:600 38px J;color:{NOIR}">{t}</div>' for t in ["iPhone et iPad","Ordinateur","Ta page de réservation en ligne"])}</div></div>
{CTA()}""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,h in S.items():
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O2}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
