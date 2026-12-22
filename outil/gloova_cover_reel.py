"""Couverture de reel Gloova pour la grille : 1080x1920, zone utile 3:4 au centre (y 240-1680), même DA que le feed.
python3 outil/gloova_cover_reel.py <image_visage.jpg> <C|N|R> "<titre avec [surlignage]>" <sortie.jpg> [Étiquette]"""
import asyncio, sys, base64
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
img,bg,t,out=sys.argv[1:5]; lab=sys.argv[5] if len(sys.argv)>5 else 'Reel'
dk=bg=='N'; c='#fff' if dk else NOIR
b=base64.b64encode(open(img,'rb').read()).decode()
h=f'''<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>
<div style="position:absolute;left:80px;top:300px;display:flex;align-items:center;gap:12px"><img src="{FB if dk else FN}" style="height:44px"><span style="font:800 34px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:80px;right:80px;top:400px">{surx(lab,dk)}<div style="margin-top:20px;font:500 96px/1.02 J;letter-spacing:-.045em">{H(t,dk)}</div></div>
<div style="position:absolute;left:80px;right:80px;top:790px;height:830px;border-radius:44px;overflow:hidden;background:url(data:image/jpeg;base64,{b}) center 18%/cover"></div>
</body></html>'''
async def m():
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
        await pg.screenshot(path=out,type='jpeg',quality=92); await br.close()
asyncio.run(m())
