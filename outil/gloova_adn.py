"""Post + story « Notre ADN » (14/12) : une fonction demandée et réalisable est ajoutée sans surcoût."""
import asyncio
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
g={}; exec(open('/home/claude/visuels-jbkt/outil/gloova_stories_suite.py').read().split('S=')[0],g)
def bulle(t,me,c):
    return f'<div style="align-self:{"flex-end" if me else "flex-start"};max-width:640px;padding:26px 34px;border-radius:34px;background:{c};font:500 38px/1.3 J;color:{NOIR}">{t}</div>'
T1=H("Tu as besoin d'une [fonction] ? On la construit.",False)
P1=para("Gloova évolue avec ses pros. Quand tu nous demandes une option et qu'elle est réalisable, on l'ajoute, sans surcoût sur ton abonnement.",False,34)
B1=bulle("Ce serait possible d'avoir une option pour… ?",False,'#fff')
B2=bulle("On l'ajoute à Gloova. Sans supplément ✅",True,ROSEV)
ex=f'<div style="display:flex;flex-direction:column;gap:18px">{B1}{B2}</div>'
post=base('R',f"""<div style="position:absolute;left:80px;right:80px;top:200px">{surx('Notre ADN',False)}<div style="margin-top:20px;font:500 96px/1.03 J;letter-spacing:-.045em">{T1}</div>{P1}</div>
<div style="position:absolute;left:80px;right:80px;top:860px">{ex}</div>
<div style="position:absolute;left:80px;bottom:70px;font:700 30px J">gloova.fr · lien en bio</div><div style="position:absolute;right:80px;bottom:72px;font:500 24px J;color:{GRIS2}">Illustration</div>""")
story=g['story2']('C',"Notre ADN","Besoin d'une fonction ? [On la construit.]","Quand tu nous demandes une option et qu'elle est réalisable, on l'ajoute à Gloova. Sans surcoût sur ton abonnement.","")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.set_content(post); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
        await pg.screenshot(path='/home/claude/visuels-jbkt/images/gloova-suite/r-adn.jpg',type='jpeg',quality=92)
        await pg.set_viewport_size({'width':1080,'height':1920})
        await pg.set_content(story); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
        await pg.screenshot(path='/home/claude/visuels-jbkt/images/gloova-stories-suite/adn-auto.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
