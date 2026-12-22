"""Couvertures de reel Gloova v2 (photo pleine page). Styles : A carte couleur en bas, B dégradé + titre blanc, C bandeau couleur en haut + photo bord à bord.
python3 outil/gloova_cover_reel2.py <photo.jpg> <C|N|R> "<titre [surligné]>" <sortie.jpg> <A|B|C>"""
import asyncio, sys, base64
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
img,bg,t,out,sty=sys.argv[1:6]
dk=bg=='N'; c='#fff' if dk else NOIR
b=base64.b64encode(open(img,'rb').read()).decode()
photo=f'background:url(data:image/jpeg;base64,{b}) center/cover'
logo=lambda col,dark: f'<div style="display:flex;align-items:center;gap:12px"><img src="{FB if dark else FN}" style="height:40px"><span style="font:800 32px J;letter-spacing:-.03em;color:{col}">Gloova</span></div>'
if sty=='A':
    body=f'''<div style="position:absolute;inset:0;{photo}"></div>
<div style="position:absolute;left:60px;right:60px;top:1180px;padding:48px 52px 52px;border-radius:44px;background:{COL[bg]};color:{c}">{logo(c,dk)}<div style="margin-top:26px;font:500 84px/1.03 J;letter-spacing:-.045em">{H(t,dk)}</div></div>'''
elif sty=='B':
    body=f'''<div style="position:absolute;inset:0;{photo}"></div>
<div style="position:absolute;left:0;right:0;top:960px;height:960px;background:linear-gradient(180deg,rgba(29,31,32,0),rgba(29,31,32,.82) 55%)"></div>
<div style="position:absolute;left:80px;right:80px;top:1260px;color:#fff">{logo('#fff',True)}<div style="margin-top:24px;font:500 92px/1.03 J;letter-spacing:-.045em">{H(t,True)}</div></div>
<div style="position:absolute;inset:0;border:22px solid {COL[bg]};pointer-events:none"></div>'''
else:
    body=f'''<div style="position:absolute;left:0;right:0;top:0;height:720px;background:{COL[bg]}"></div>
<div style="position:absolute;left:80px;right:80px;top:300px;color:{c}">{logo(c,dk)}<div style="margin-top:26px;font:500 86px/1.03 J;letter-spacing:-.045em">{H(t,dk)}</div></div>
<div style="position:absolute;left:0;right:0;top:720px;bottom:0;{photo}"></div>'''
h=f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:J}}</style></head><body>{body}</body></html>'
async def m():
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
        await pg.screenshot(path=out,type='jpeg',quality=92); await br.close()
asyncio.run(m())
