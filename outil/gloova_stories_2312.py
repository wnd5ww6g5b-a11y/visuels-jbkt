"""Stories Instagram Gloova des jours sans story (23, 25, 26, 27/12/2026), même DA que gloova_stories_suite.py. À valider par Karim."""
import asyncio, os, re, json
src=open('/home/claude/visuels-jbkt/outil/gloova_concours_stories.py').read()
exec(src.split('ST0={')[0])
O='/home/claude/visuels-jbkt/images/gloova-stories-suite'; os.makedirs(O,exist_ok=True)
def story2(bg,sur_,t,p,zone='',big=False):
    h=story(bg,sur_,t,p,zone,big)
    return h.replace('Règlement : gloova.fr/concours · Ni organisé ni sponsorisé par Instagram ou Meta','gloova.fr · lien en bio')
L=[
 ('2026-12-23T18:30','astuce-horaires-fetes',story2('R',"Astuce","Tes horaires des fêtes, [en une story].","Ouvert, fermé, à partir de quand en janvier : une seule story claire, et tu n'as plus à répondre à chaque message.")),
 ('2026-12-25T18:30','noel-notifs',story2('N',"Joyeux Noël","Aujourd'hui, [coupe les notifs].","Les messages de tes clientes attendront demain. Profite de ta journée 🎄")),
 ('2026-12-26T18:30','astuce-cartes-recues',story2('C',"Astuce","Une carte cadeau à Noël ? [Rappelle-le.]","Une petite story pour dire à celles qui ont reçu une carte cadeau de réserver tôt : les premières semaines de janvier partent vite.")),
 ('2026-12-27T18:30','astuce-reprise',story2('R',"Astuce","Prépare ta [semaine de reprise].","Note dès aujourd'hui tes créneaux libres de début janvier et partage-les en story avant la reprise.")),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for t,n,h in L:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}-auto.jpg',type='jpeg',quality=92)
        await b.close()
    json.dump([dict(t=t,n=n) for t,n,_ in L],open(O+'/plan-2312.json','w'))
asyncio.run(main())
