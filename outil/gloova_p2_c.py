import asyncio
src=open('/home/claude/visuels-jbkt/outil/gloova_plan_c.py').read()
exec(src[:src.index('# Nouveau look')])
P2=post("Le problème",f"Tes produits dorment sur l'{hl('étagère')}&nbsp;?",
 sol("Tes clients les achètent en ligne et viennent les chercher au salon.")+txt("Ton stock se met à jour tout seul, et tu reçois une notification à chaque commande. Inclus dans Pro+ et Ultra."),T('23-stock'))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.set_content(P2); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{O}/n-p2.jpg',type='jpeg',quality=92); await b.close()
asyncio.run(main())
