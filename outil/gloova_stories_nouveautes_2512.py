"""Stories Instagram Gloova : nouveautés de la semaine du 21/12/2026 (rendez-vous récurrents, campagnes e-mail par groupe), avec un exemple visuel. À valider par Karim."""
import asyncio, os
src=open('/home/claude/visuels-jbkt/outil/gloova_concours_stories.py').read()
exec(src.split('ST0={')[0])
O='/home/claude/visuels-jbkt/images/gloova-stories-suite'
def base(bg,sur_,t,p,bloc,pied):
    dk=bg=='N'; c='#fff' if dk else NOIR
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>
<div style="position:absolute;left:90px;top:230px;display:flex;align-items:center;gap:14px"><img src="{FB if dk else FN}" style="height:52px"><span style="font:800 40px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;right:90px;top:350px">{surx(sur_,dk)}<div style="margin-top:24px;font:500 100px/1.0 J;letter-spacing:-.05em">{H(t,dk)}</div>{para(p,dk,38)}<div style="margin-top:54px">{bloc}</div></div>
<div style="position:absolute;left:90px;right:90px;bottom:250px;font:600 28px J;color:{"rgba(255,255,255,.6)" if dk else GRIS2}">{pied}</div></body></html>"""
def ligne(d,etat):
    ok=etat=='ok'
    b=f'<span style="font:700 24px J;color:#2F7D57;background:#E4F3EA;padding:8px 18px;border-radius:99px">Créé</span>' if ok else f'<span style="font:700 24px J;color:#9A5B00;background:#FFEFC9;padding:8px 18px;border-radius:99px">Date déjà prise</span>'
    return f'<div style="display:flex;justify-content:space-between;align-items:center;padding:17px 0;border-top:2px solid #F0E9E6"><span style="font:600 34px J;color:{NOIR}">{d} <span style="color:{GRIS2};font-weight:500">· 10 h</span></span>{b}</div>'
D=[('Mar. 5 janvier','ok'),('Mar. 26 janvier','ok'),('Mar. 16 février','ok'),('Mar. 9 mars','pris'),('Mar. 30 mars','ok'),('Mar. 20 avril','ok')]
carte1=f'''<div style="background:#fff;border-radius:40px;padding:36px 44px 20px;box-shadow:0 20px 50px rgba(29,31,32,.08)">
<div style="display:flex;justify-content:space-between;align-items:baseline;padding-bottom:20px"><span style="font:700 36px J;color:{NOIR}">Toutes les 3 semaines</span><span style="font:600 30px J;color:{FRAMB}">6 rendez-vous</span></div>
{''.join(ligne(*x) for x in D)}</div><div style="margin-top:18px;font:500 24px J;color:{GRIS2}">Exemple · données fictives</div>'''
def grp(t,s,sel=False):
    return f'<div style="display:flex;align-items:center;gap:26px;padding:30px 36px;border-radius:32px;margin-bottom:20px;background:{"#fff" if sel else "rgba(255,255,255,.08)"};color:{NOIR if sel else "#fff"}"><div style="width:40px;height:40px;border-radius:99px;border:4px solid {FRAMB if sel else "rgba(255,255,255,.4)"};display:flex;align-items:center;justify-content:center"><div style="width:18px;height:18px;border-radius:99px;background:{FRAMB if sel else "transparent"}"></div></div><div><div style="font:700 38px J;letter-spacing:-.02em">{t}</div>{f'<div style="margin-top:4px;font:500 28px J;opacity:.7">{s}</div>' if s else ''}</div></div>'
carte2=grp('Nouveaux clients','')+grp('Clients fidèles','')+grp('Clients à faire revenir','Pas venus depuis 60 jours',True)
L=[
 ('nouveau-rdv-recurrents',base('R',"Nouveau sur Gloova","Un client qui revient [toutes les 3 semaines] ?","Crée tous ses rendez-vous en une seule fois, au lieu de les saisir un par un.",carte1,"Sur gloova.fr, dans ton espace pro")),
 ('nouveau-campagnes-email',base('N',"Nouveau sur Gloova","Un e-mail, juste au [bon groupe] de clients.","Choisis le groupe, regarde combien de clients il contient, puis envoie.",carte2,"Réservé aux abonnés · Sur gloova.fr, dans ton espace pro")),
]

# ---------- versions B (avant / maintenant) et C (très simple, gros chiffres / étapes) ----------
def avm(dk,av_t,av_l,mt_t,mt_l):
    g="rgba(255,255,255,.08)" if dk else "rgba(29,31,32,.05)"; gc="rgba(255,255,255,.55)" if dk else GRIS2
    li=lambda x,col,barre: ''.join(f'<div style="font:{"500" if barre else "600"} 34px/1.25 J;margin-top:12px;color:{col};{"text-decoration:line-through" if barre else ""}">{i}</div>' for i in x)
    return f'<div style="background:{g};border-radius:36px;padding:34px 40px 38px"><div style="font:700 24px J;letter-spacing:.14em;text-transform:uppercase;color:{gc}">{av_t}</div>{li(av_l,gc,True)}</div><div style="background:#fff;border-radius:36px;padding:34px 40px 38px;margin-top:22px;box-shadow:0 20px 50px rgba(29,31,32,.08)"><div style="font:700 24px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">{mt_t}</div>{li(mt_l,NOIR,False)}</div>'
def etapes(dk,E):
    c='#fff' if dk else NOIR; gc="rgba(255,255,255,.6)" if dk else GRIS2
    return ''.join(f'<div style="display:flex;gap:30px;align-items:flex-start;margin-bottom:38px"><div style="flex:none;width:76px;height:76px;border-radius:99px;background:{ROSEV if dk else NOIR};color:{NOIR if dk else "#fff"};font:700 38px J;display:flex;align-items:center;justify-content:center">{i+1}</div><div><div style="font:700 44px J;letter-spacing:-.02em;color:{c}">{a}</div><div style="margin-top:6px;font:500 32px/1.25 J;color:{gc}">{b}</div></div></div>' for i,(a,b) in enumerate(E))
L+=[
 ('nouveau-rdv-recurrents-b',base('R',"Nouveau sur Gloova","Les rendez-vous [récurrents] arrivent.","Pour les clients qui reviennent à intervalle régulier.",
   avm(False,"Avant",["6 rendez-vous à saisir","un par un"],"Maintenant",["Tu choisis « toutes les 3 semaines »","Les 6 rendez-vous sont créés d'un coup","Une date déjà prise ? Gloova te prévient"]),"Sur gloova.fr, dans ton espace pro")),
 ('nouveau-campagnes-email-b',base('N',"Nouveau sur Gloova","Tes e-mails, [groupe par groupe].","Chaque groupe de clients reçoit le message qui le concerne.",
   avm(True,"Avant",["Le même e-mail","pour tous tes clients"],"Maintenant",["Un e-mail pour tes nouveaux clients","Un autre pour tes clients fidèles","Un autre pour ceux pas venus depuis 60 jours"]),"Réservé aux abonnés · Sur gloova.fr, dans ton espace pro")),
 ('nouveau-rdv-recurrents-c',base('C',"Nouveau sur Gloova","6 rendez-vous. [1 seule fois.]","Les rendez-vous récurrents sont là.",
   etapes(False,[("Choisis le rythme","Par exemple toutes les 3 semaines"),("Choisis le nombre","Par exemple 6 rendez-vous"),("C'est créé","Si une date est déjà prise, Gloova te le signale")]),"Sur gloova.fr, dans ton espace pro")),
 ('nouveau-campagnes-email-c',base('N',"Nouveau sur Gloova","Fais revenir tes clients [par e-mail].","Les campagnes e-mail par groupe de clients sont là.",
   etapes(True,[("Choisis un groupe","Nouveaux, fidèles, ou pas venus depuis 60 jours"),("Vérifie","Tu vois combien de clients sont dans le groupe"),("Envoie","Ton e-mail part à ce groupe uniquement")]),"Réservé aux abonnés · Sur gloova.fr, dans ton espace pro")),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for n,h in L:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
