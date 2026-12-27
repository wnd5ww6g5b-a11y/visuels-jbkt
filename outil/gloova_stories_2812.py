"""Stories Instagram Gloova des jours sans story (28, 30, 31/12/2026, 1, 2, 3/01/2027), même DA que gloova_stories_2312.py. Tutoiement, sans sticker, sans parler de l'app. À valider par Karim."""
import asyncio, os, re, json
src=open('/home/claude/visuels-jbkt/outil/gloova_concours_stories.py').read()
exec(src.split('ST0={')[0])
O='/home/claude/visuels-jbkt/images/gloova-stories-suite'; os.makedirs(O,exist_ok=True)
def story2(bg,sur_,t,p,zone='',big=False):
    h=story(bg,sur_,t,p,zone,big)
    return h.replace('Règlement : gloova.fr/concours · Ni organisé ni sponsorisé par Instagram ou Meta','gloova.fr · lien en bio')
L=[
 ('2026-12-28T18:30','astuce-clientes-automne',story2('C',"Astuce","Écris aux clientes [de l'automne].","Celles venues en octobre ou en novembre : un petit message pour leur dire que les créneaux de janvier sont ouverts.")),
 ('2026-12-30T18:30','astuce-jour-off',story2('N',"Astuce","Bloque tes [jours off] de janvier.","Note tes jours de repos maintenant, avant que l'agenda se remplisse. Après, c'est toujours trop tard.")),
 ('2026-12-31T18:30','merci-annee',story2('R',"Dernier jour de l'année","Une story pour [dire merci].","Merci à tes clientes pour cette année, et la date à laquelle tu rouvres. Simple, et elles adorent.")),
 ('2027-01-01T18:30','bonne-annee-repos',story2('N',"Bonne année 🥂","Aujourd'hui, [repose-toi].","Les messages et les réservations peuvent attendre demain. Belle année 2027 !")),
 ('2027-01-02T18:30','astuce-tarifs',story2('C',"Astuce","Tes tarifs changent [en janvier] ?","Préviens en story et sur ta page avant les premiers rendez-vous. Jamais au moment de payer.")),
 ('2027-01-03T18:30','astuce-premiere-semaine',story2('R',"Astuce","Ta première semaine [en 3 stories].","Lundi : tes créneaux libres. Mercredi : ton travail du jour. Vendredi : tes dispos du week-end.")),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for t,n,h in L:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}-auto.jpg',type='jpeg',quality=92)
        await b.close()
    json.dump([dict(t=t,n=n) for t,n,_ in L],open(O+'/plan-2812.json','w'))
asyncio.run(main())
