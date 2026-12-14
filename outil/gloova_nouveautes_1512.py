"""Nouveautés (12/12) : espace client, parrainage récompensé, stats parrainage, SMS « c'est le moment de revenir ». Posts + stories, nouvelle DA."""
import asyncio, os, json, re
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-nouveautes-1512'; os.makedirs(O,exist_ok=True)
ILL="Illustration, données fictives"
FL=FN
# ---------- éléments d'interface (illustrations) ----------
def carte(inner,w=820,bg='#fff'):
    return f'<div style="width:{w}px;background:{bg};border-radius:44px;padding:44px 48px;box-shadow:0 30px 80px rgba(29,31,32,.16);color:{NOIR}">{inner}</div>'
def tampons(n=8,tot=10):
    c=''.join(f'<div style="width:118px;height:118px;border-radius:50%;display:flex;align-items:center;justify-content:center;{"background:"+NOIR if i<n else "border:3px dashed #D8CFCB"}">{"<img src=\""+FB+"\" style=\"height:56px\">" if i<n else ("🎁" if i==tot-1 else "")}</div>' for i in range(tot))
    return carte(f'<div style="font:700 26px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">Carte de fidélité</div><div style="margin-top:14px;font:600 46px/1.2 J">Plus que 2 visites avant votre {hl("soin offert")}</div><div style="margin-top:34px;display:grid;grid-template-columns:repeat(5,118px);gap:22px;justify-content:space-between;font-size:52px">{c}</div>')
def recompense():
    return carte(f'<div style="font:700 26px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">À utiliser</div><div style="margin-top:14px;display:flex;justify-content:space-between;align-items:center"><div><div style="font:700 48px J">Soin offert 🎁</div><div style="font:500 32px J;color:{GRIS2};margin-top:6px">Gagné avec votre carte de fidélité</div></div><div style="padding:18px 30px;border-radius:999px;background:{NOIR};color:#fff;font:700 30px J">Utiliser</div></div>',bg=ROSEP)
def parrainage(amies=True):
    li=''
    if amies:
        li=f'<div style="margin-top:34px;border-top:1px solid {TRAIT};padding-top:24px;font:600 34px J">' + ''.join(f'<div style="display:flex;justify-content:space-between;padding:14px 0"><span>{n}</span><span style="font:600 28px J;padding:8px 20px;border-radius:999px;background:{bg};color:{cc}">{s}</span></div>' for n,s,bg,cc in [("Emma","Rendez-vous à venir",FOND,GRIS2),("Chloé","Récompense gagnée",ROSEP,FRAMB)]) + '</div>'
    return carte(f'<div style="font:700 26px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">Parrainage</div><div style="margin-top:14px;font:600 46px/1.2 J">-10 % pour votre amie,<br>{hl("-10 % pour vous")}</div>'
      f'<div style="margin-top:30px;display:flex;gap:16px;align-items:center"><div style="flex:1;padding:24px 30px;border-radius:24px;border:2px dashed #D8CFCB;font:800 44px J;letter-spacing:.06em">JULIE-10</div><div style="padding:24px 30px;border-radius:24px;background:{FOND};font:700 30px J">Copier</div><div style="padding:24px 30px;border-radius:24px;background:{NOIR};color:#fff;font:700 30px J">Partager</div></div>{li}')
def prochain():
    return carte(f'<div style="font:700 26px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">Prochain rendez-vous</div><div style="margin-top:14px;font:700 46px J">Remplissage gel</div><div style="font:500 34px J;color:{GRIS2};margin-top:6px">Jeudi 8 janvier · 10:00</div><div style="margin-top:30px;padding:26px;border-radius:999px;background:{NOIR};color:#fff;text-align:center;font:700 34px J">Reprendre le même soin</div>')
def email():
    return carte(f'<div style="display:flex;gap:20px;align-items:center"><div style="width:84px;height:84px;border-radius:22px;background:{NOIR};display:flex;align-items:center;justify-content:center"><img src="{FB}" style="height:46px"></div><div><div style="font:700 34px J">Institut Belle &amp; Zen</div><div style="font:500 28px J;color:{GRIS2}">via Gloova</div></div></div><div style="margin-top:34px;font:600 52px/1.15 J">Bravo, Julie est venue {hl("grâce à vous")} 🎉</div><div style="margin-top:20px;font:500 34px/1.4 J;color:{GRIS2}">Voici votre code personnel : -10 % sur votre prochain soin, valable 6 mois.</div><div style="margin-top:28px;padding:24px 30px;border-radius:24px;border:2px dashed #D8CFCB;font:800 44px J;letter-spacing:.06em">MERCI-K7P2</div>')
def stats():
    return carte(f'<div style="font:700 26px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">Parrainage · ce mois-ci</div><div style="margin-top:20px;display:flex;gap:30px"><div style="flex:1;padding:34px;border-radius:30px;background:{ROSEP}"><div style="font:500 120px/1 J;letter-spacing:-.04em">5</div><div style="margin-top:10px;font:600 34px/1.25 J">nouvelles clientes parrainées</div></div><div style="flex:1;padding:34px;border-radius:30px;background:{FOND}"><div style="font:500 120px/1 J;letter-spacing:-.04em">12</div><div style="margin-top:10px;font:600 34px/1.25 J">récompenses gagnées</div></div></div>')
def sms(txt,dk=False):
    return f'<div style="width:840px;padding:36px 40px;border-radius:44px;background:{"rgba(255,255,255,.12)" if dk else "#fff"};color:{"#fff" if dk else NOIR};box-shadow:0 30px 80px rgba(0,0,0,.18)"><div style="display:flex;justify-content:space-between;font:700 32px J"><span>💬 Institut Belle &amp; Zen</span><span style="font:500 26px J;opacity:.6">SMS · maintenant</span></div><div style="margin-top:14px;font:500 40px/1.35 J">{txt}</div></div>'
def illu(bg,sur_,t,p,ill,top=640,note=ILL):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:170px">{surx(sur_,dk)}{tit(t,dk,80)}{para(p,dk)}</div>
<div style="position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;align-items:center;gap:26px">{ill}</div>{fic(note,dk)}""")
def s_ill(bg,n,tot,t,p,ill='',top=600):
    dk=bg=='N'
    num=f'<div style="position:absolute;right:80px;top:78px;font:700 26px J;color:{ROSEV if dk else FRAMB}">{n}/{tot}</div>'
    if not ill: return c_slide(bg,n,tot,t,p)
    return base(bg,f"""{num}<div style="position:absolute;left:80px;right:80px;top:170px"><div style="font:500 80px/1.03 J;letter-spacing:-.045em">{H(t,dk)}</div>{para(p,dk,30)}</div>
<div style="position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;align-items:center;gap:26px">{ill}</div>{fic(ILL,dk) if ill else ''}""")
END="\n\n👉 Gratuit pour commencer, 14 jours de Pro offerts sans carte bancaire. Lien en bio : gloova.fr"
HT='#estheticienne #institutdebeaute #prothesisteongulaire #fidelisation #gloova'
POSTS=[  # rangée A (R C N), rangée B (N R C), rangée C (C N R) ; gauche → droite
 ('A',[
  dict(id='car-espace-client',fmt='carousel',cap="Nouveau sur Gloova : l'espace perso de tes clientes 💗\n\nChaque cliente a son lien privé, reçu dans tous ses e-mails et sur la page « Réservation confirmée ». Elle y retrouve ses récompenses, sa carte de fidélité, son parrainage et ses prochains rendez-vous."+END,
   pages=lambda:[c_cover('R',"Nouveau","L'espace perso de [tes clientes].","Un lien privé, rien que pour elles. Glisse pour voir ce qu'elles y trouvent."),
     s_ill('R',1,4,"Ses [récompenses], en premier.","Elle voit tout de suite ce qu'elle peut utiliser.",recompense()),
     s_ill('R',2,4,"Sa carte de [fidélité].","Des tampons à chaque visite, et un soin offert au bout.",tampons()),
     s_ill('R',3,4,"Son [parrainage].","Son code à copier ou partager, et la liste de ses amies.",parrainage()),
     s_ill('R',4,4,"Ses prochains [rendez&#8209;vous].","Et un bouton pour reprendre le même soin en un geste.",prochain()),c_end('R')]),
  dict(id='fidelite-tampons',fmt='carousel',pages=lambda:[illu('C',"Carte de fidélité","« Plus que 2 visites avant votre [soin&nbsp;offert].&nbsp;»","Tes clientes suivent leurs tampons dans leur espace perso. Et elles reviennent.",tampons(),top=700),
     s_ill('C',1,3,"Un [tampon] à chaque visite.","Elle voit sa progression dans son espace perso."),
     s_ill('C',2,3,"Le soin offert arrive dans ses [récompenses].","Elle le voit en premier dans son espace perso.",recompense()),
     s_ill('C',3,3,"Elle sait où elle en est. [Elle revient].","Le lien de son espace est dans tous ses e-mails et sur la page « Réservation confirmée »."),c_end('C')],
   cap="« Plus que 2 visites avant votre soin offert. » 🎁\n\nLa carte de fidélité en tampons est dans l'espace perso de chaque cliente. Elle sait où elle en est, elle revient."+END),
  dict(id='reel-parrainage',fmt='reel',cap="Ta cliente parraine une amie. Et cette fois, elle gagne vraiment quelque chose 🎉\n\nDès que l'amie a fait son premier rendez-vous, la marraine reçoit automatiquement son code perso, valable 6 mois."+END)]),
 ('B',[
  dict(id='dk-marraine',fmt='carousel',pages=lambda:[g_txt('N',"La marraine gagne [vraiment] quelque chose.","Avant, seule l'amie avait une réduction. Maintenant, ta cliente qui parraine reçoit son propre code, automatiquement.",sz=112,sur_="Nouveau : parrainage"),
     s_ill('N',1,3,"Avant, seule [l'amie] gagnait.","Ta cliente parlait de toi… et ne recevait rien."),
     s_ill('N',2,3,"Maintenant, elle reçoit [son code].","Après le 1er rendez-vous de son amie : un code perso, valable 6 mois.",email()),
     s_ill('N',3,3,"Plus elle parraine, [plus elle gagne].","Et toi, tu gagnes de nouvelles clientes."),c_end('N')],
   cap="La marraine gagne vraiment quelque chose 💝\n\nAvant, seule l'amie avait une réduction. Maintenant, dès que l'amie a fait son premier rendez-vous, ta cliente reçoit son code personnel et un e-mail « Bravo, Julie est venue grâce à vous »."+END),
  dict(id='car-parrainage',fmt='carousel',cap="Le parrainage Gloova, étape par étape 👇\n\nTu choisis les deux réductions : celle de l'amie et celle de la marraine. Et les petits malins ne peuvent pas tricher."+END,
   pages=lambda:[c_cover('R',"Parrainage","Comment ça [marche] ?","4 étapes, tout se fait tout seul."),
     s_ill('R',1,4,"Ta cliente [partage] son code.","Depuis son espace perso : copier ou partager.",parrainage(False)),
     s_ill('R',2,4,"Son amie [réserve].","Avec sa réduction de bienvenue."),
     s_ill('R',3,4,"Après son 1er rendez&#8209;vous, la marraine [gagne].","Un code perso à usage unique, valable 6 mois, et un e-mail pour la remercier.",email()),
     s_ill('R',4,4,"C'est toi qui [choisis].","Les deux réductions. Et pas de triche : on ne se parraine pas soi-même, et une cliente déjà venue ne compte pas comme nouvelle amie."),c_end('R')]),
  dict(id='stats-parrainage',fmt='carousel',pages=lambda:[illu('C',"Dans ton espace pro","Ce que le parrainage [te rapporte].","Chaque mois, tu vois les nouvelles clientes arrivées grâce à tes clientes.",stats(),top=720),
     s_ill('C',1,2,"Les [nouvelles clientes] parrainées.","Celles qui sont venues grâce au code d'une de tes clientes."),
     s_ill('C',2,2,"Les [récompenses] gagnées.","Tu vois combien de récompenses tes clientes ont gagnées ce mois-ci."),c_end('C')],
   cap="Ce que le parrainage te rapporte, en un coup d'œil 📈\n\nDans ton espace pro : les nouvelles clientes parrainées du mois et les récompenses gagnées."+END)]),
 ('C',[
  dict(id='sms-ongles',fmt='carousel',pages=lambda:[illu('C',"Nouveau : SMS de retour","« Vos ongles ont repoussé&nbsp;?&nbsp;»","Quand le délai que tu as fixé est passé et que ta cliente n'a rien réservé, Gloova lui envoie un SMS.",sms("Bonjour Julie, vos ongles ont repoussé ? C'est le bon moment pour un remplissage chez Institut Belle &amp; Zen 💅 Réservez ici : gloova.fr/…"),top=720),
     s_ill('C',1,3,"Tu fixes le [délai].","Sur chaque prestation : 3 semaines pour un remplissage, 6 pour une coupe…"),
     s_ill('C',2,3,"Pas de réservation ? Le SMS [part tout seul].","Avec le lien pour réserver en un clic.",sms("Bonjour Léa, ça fait 6 semaines : on rafraîchit la coupe ? ✂️")),
     s_ill('C',3,3,"Seulement si elle a [accepté].","Elle l'accepte en réservant, avec une case à cocher. STOP automatique, rien le dimanche ni les jours fériés."),c_end('C')],
   cap="« Bonjour Julie, vos ongles ont repoussé ? » 💅\n\nNouveau : le SMS « c'est le moment de revenir ». Il part tout seul quand le délai que tu as fixé sur la prestation est passé et que ta cliente n'a rien réservé."+END),
  dict(id='reel-sms-retour',fmt='reel',cap="Le SMS qui fait revenir tes clientes au bon moment 📲\n\nUn texte adapté à ton métier (ongles, cils, coiffure, barbier, massage, institut, tatouage), ou le tien."+END),
  dict(id='car-sms-metier',fmt='carousel',cap="Un SMS de retour adapté à ton métier ✨\n\nEnvoyé seulement aux clientes qui ont accepté les SMS de ton salon. STOP ajouté automatiquement, rien le dimanche ni les jours fériés."+END,
   pages=lambda:[c_cover('R',"SMS de retour","Le bon message, [au bon moment].","Un texte pour chaque métier. Ou le tien."),
     s_ill('R',1,3,"[Ongles], cils, coiffure…","Chaque métier a son texte prêt. Tu peux écrire le tien.",sms("Bonjour Julie, vos ongles ont repoussé ? C'est le bon moment pour un remplissage 💅")+sms("Bonjour Emma, vos cils ont besoin d'un petit remplissage ? On vous attend ✨")),
     s_ill('R',2,3,"Il part [tout seul].","Quand le délai fixé sur la prestation est passé et que ta cliente n'a rien réservé."),
     s_ill('R',3,3,"Dans les [règles].","Seulement aux clientes qui ont accepté les SMS de ton salon. STOP automatique. Pas d'envoi le dimanche ni les jours fériés. Pris sur tes crédits SMS."),c_end('R')])]),
]
P=['N','R','C']
def plan():
    out=[]
    for ri,(nm,row) in enumerate(POSTS):
        r=-(ri+2)  # rangées 2, 3, 4 au-dessus de la grille (après celle du 13/12)
        for c,e in enumerate(row):
            e=dict(e); e['col']=P[(c+r)%3]; e['row']=nm; e['c']=c; out.append(e)
    return out
# ---------- stories ----------
exec(open('/home/claude/visuels-jbkt/outil/gloova_concours_stories.py').read().split('ST0={')[0].split("O='")[0])
O='/home/claude/visuels-jbkt/images/gloova-nouveautes-1512'
def story_ill(bg,sur_,t,p,ill):
    dk=bg=='N'; c='#fff' if dk else NOIR
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>
<div style="position:absolute;left:90px;top:230px;display:flex;align-items:center;gap:14px"><img src="{FB if dk else FN}" style="height:52px"><span style="font:800 40px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;right:90px;top:400px">{surx(sur_,dk)}<div style="margin-top:24px;font:500 104px/1.0 J;letter-spacing:-.05em">{H(t,dk)}</div>{para(p,dk,38)}</div>
<div style="position:absolute;left:0;right:0;top:1000px;display:flex;justify-content:center">{ill}</div>
<div style="position:absolute;left:90px;bottom:300px;font:600 26px J;color:{"rgba(255,255,255,.6)" if dk else GRIS2}">{ILL} · gloova.fr</div></body></html>"""
STORIES=[
 ('2026-12-15T19:45','st-espace-client',story_ill('C',"Nouveau","L'espace perso de [tes clientes].","Récompenses, fidélité, parrainage, prochains rendez-vous : tout au même endroit.",tampons())),
 ('2026-12-16T19:45','st-marraine',story_ill('N',"Nouveau : parrainage","La marraine [gagne] aussi.","Dès que son amie est venue, elle reçoit son code perso. Automatiquement.",email())),
 ('2026-12-17T19:45','st-sms-retour',story_ill('R',"Nouveau","« Vos ongles ont [repoussé]&nbsp;?&nbsp;»","Le SMS qui fait revenir tes clientes au bon moment.",sms("Bonjour Julie, vos ongles ont repoussé ? C'est le bon moment pour un remplissage 💅"))),
 ('2026-12-18T12:00','st-sondage-parrainage',story_ill('C',"Parrainage","Tes clientes te recommandent ? [Récompense-les].","Avec le parrainage Gloova, la marraine gagne aussi son propre code.",parrainage(False))),
]
async def main(only=None):
    cells=plan()
    for e in cells:
        if e['fmt']!='reel':
            h=e['pages']()[0]
            assert f"background:{COL[e['col']]}" in h,(e['id'],e['col'])
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for e in cells:
            if e['fmt']=='reel' or (only and e['id'] not in only): continue
            pages=[e['page']()] if e['fmt']=='image' else e['pages']()
            for i,h in enumerate(pages):
                await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
                await pg.screenshot(path=f"{O}/{e['id']}{'' if e['fmt']=='image' else '-'+str(i+1)}.jpg",type='jpeg',quality=92)
        await pg.set_viewport_size({'width':1080,'height':1920})
        for t,n,h in STORIES:
            if only and n not in only: continue
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
    json.dump({'posts':[{k:v for k,v in e.items() if k not in('page','pages')} for e in cells],'stories':[dict(t=t,n=n) for t,n,_ in STORIES]},open(O+'/plan.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    import sys; asyncio.run(main(sys.argv[1:] or None))
