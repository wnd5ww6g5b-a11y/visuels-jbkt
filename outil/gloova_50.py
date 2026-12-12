"""50 publications Gloova (sous la grille v5) : DA de base, Jakarta 500, surlignage rose, motif en diagonale."""
import asyncio, os, json, sys
src=open('/home/claude/visuels-jbkt/outil/gloova_style_c.py').read()
exec(src[:src.index('# 1. Accueil')])
from playwright.async_api import async_playwright
from PIL import Image
O='/home/claude/visuels-jbkt/images/gloova-50'; os.makedirs(O,exist_ok=True)
D=B+'/site-gloova-D/'; IP=B+'/ecrans-app-F/1-iphone/'; IPAD=B+'/ecrans-app-F/2-ipad/'
FB=b64(A+'/logos/gloova-fleur-blanche.png')
COL={'N':NOIR,'R':ROSEP,'C':FOND}
def crop_site(name,y=0):
    out=f'/home/claude/crop_{name}_{y}.jpg'
    if not os.path.exists(out):
        Image.open(D+'2-site-telephone/'+name+'.jpg').crop((0,y,390,y+844)).resize((780,1688)).save(out,quality=94)
    return b64(out)
def S(k):  # écran iPhone
    return b64(IP+k+'.png')
def hlx(t,dk): return f'<span style="color:{ROSEV}">{t}</span>' if dk else hl(t)
def H(t,dk):  # remplace [mot] par surlignage
    import re
    return re.sub(r'\[(.+?)\]',lambda m:hlx(m.group(1),dk),t)
def base(bg,body,foot=''):
    dk=bg=='N'; c='#fff' if dk else NOIR
    head=f'<div style="position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:12px"><img src="{FB if dk else FN}" style="height:44px"><span style="font:800 34px J;letter-spacing:-.03em;color:{c}">Gloova</span></div>'
    return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>{head}{body}{foot}</body></html>'
def surx(t,dk): return f'<div style="font:700 22px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV if dk else FRAMB}">{t}</div>'
def tit(t,dk,sz=86): return f'<h1 style="margin-top:20px;font:500 {sz}px/1.02 J;letter-spacing:-.045em">{H(t,dk)}</h1>'
def para(t,dk,sz=28): return f'<p style="margin-top:24px;font:500 {sz}px/1.5 J;color:{"rgba(255,255,255,.72)" if dk else GRIS2}">{H(t,dk)}</p>'
def pillx(t,dk): 
    return f'<div style="display:inline-flex;align-items:center;gap:14px;height:84px;padding:0 40px;border-radius:999px;background:{"#fff" if dk else NOIR};color:{NOIR if dk else "#fff"};font:700 29px J">{t} <span style="font-size:30px">→</span></div>'
def fic(t,dk): return f'<div style="position:absolute;right:60px;bottom:40px;font:500 19px J;color:{"rgba(255,255,255,.5)" if dk else GRIS2}">{t}</div>'
def laptop(src,w=880):
    return (f'<div style="width:{w}px;border-radius:22px 22px 0 0;background:{NOIR};padding:16px 16px 0;box-shadow:0 40px 80px rgba(29,31,32,.18)">'
     f'<div style="display:flex;gap:8px;padding:0 0 12px 6px">'+''.join(f'<span style="width:13px;height:13px;border-radius:50%;background:{c}"></span>' for c in ['#FF5F57','#FEBC2E','#28C840'])+'</div>'
     f'<img src="{src}" style="display:block;width:{w-32}px;border-radius:6px 6px 0 0"></div><div style="width:{w+80}px;height:24px;margin-left:-40px;border-radius:0 0 18px 18px;background:#D9D3CE"></div>')
def ipad(src,w=900,dk=False): return f'<div style="width:{w}px;border-radius:44px;background:{"#3A3C3E" if dk else NOIR};padding:22px;box-shadow:0 40px 80px rgba(0,0,0,.25)"><img src="{src}" style="display:block;width:{w-44}px;border-radius:24px"></div>'
def telx(src,w,dk): 
    h=int(w*1688/780); r=int(w*.16)
    return (f'<div style="width:{w+24}px;height:{h+24}px;border-radius:{r+12}px;background:{"#3A3C3E" if dk else NOIR};padding:12px;box-shadow:0 40px 80px rgba(0,0,0,.22)">'
            f'<img src="{src}" style="display:block;width:{w}px;height:{h}px;border-radius:{r}px;object-fit:cover;object-position:top"></div>')
FA="Écran de l'app, données fictives"; FS="Écran du site, données fictives"; FP="Écran de l'espace pro, données fictives"
# ---------- gabarits ----------
def g_tel(bg,sur_,t,p,img,cta="Essai gratuit",f=FA):  # texte à gauche, iPhone à droite
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;top:190px;width:470px">{surx(sur_,dk)}{tit(t,dk,80)}{para(p,dk)}
<div style="margin-top:44px">{pillx(cta,dk)}</div><div style="margin-top:20px;font:600 24px J">gloova.fr · lien en bio</div></div>
<div style="position:absolute;left:590px;top:160px">{telx(img,390,dk)}</div>{fic(f,dk)}""")
def g_tel_bas(bg,sur_,t,p,img,f=FA):  # titre en haut, iPhone centré bas (coupé)
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:170px">{surx(sur_,dk)}{tit(t,dk,84)}{para(p,dk)}</div>
<div style="position:absolute;left:330px;top:640px">{telx(img,400,dk)}</div>{fic(f,dk)}""")
def g_ipad(bg,sur_,t,p,img,f=FA):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:170px">{surx(sur_,dk)}{tit(t,dk,84)}{para(p,dk)}</div>
<div style="position:absolute;left:140px;top:580px">{ipad(img,800,dk)}</div><div style="position:absolute;left:80px;bottom:70px">{pillx("Essai gratuit sur gloova.fr",dk)}</div>{fic(f,dk)}""")
def g_laptop(bg,sur_,t,p,img,f=FP):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:170px">{surx(sur_,dk)}{tit(t,dk,84)}{para(p,dk)}</div>
<div style="position:absolute;left:140px;top:560px">{laptop(img,800)}</div><div style="position:absolute;left:80px;bottom:70px">{pillx("Essai gratuit sur gloova.fr",dk)}</div>{fic(f,dk)}""")
def g_txt(bg,t,p='',sz=112,top=300,foot='gloova.fr · lien en bio',sur_=''):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:{top}px">{surx(sur_,dk) if sur_ else ''}<div style="margin-top:20px;font:500 {sz}px/1.02 J;letter-spacing:-.045em">{H(t,dk)}</div>{para(p,dk,34) if p else ''}</div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J">{foot}</div>""")
def g_quote(bg,q,p):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:330px"><div style="font:500 300px/0.6 J;color:{ROSEV}">“</div>
<div style="margin-top:-20px;font:500 104px/1.03 J;letter-spacing:-.045em">{H(q,dk)}</div>{para(p,dk,34)}</div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J">gloova.fr · lien en bio</div>""")
def g_liste(bg,sur_,t,items,foot='gloova.fr · lien en bio',num=False):
    dk=bg=='N'; tr='rgba(255,255,255,.15)' if dk else ('#E7CFCB' if bg=='R' else TRAIT)
    li=''.join(f'<div style="display:flex;gap:26px;padding:28px 0;border-top:1px solid {tr};font:600 38px/1.3 J"><span style="color:{ROSEV if dk else FRAMB};font-weight:800">{(str(i+1).zfill(2)) if num else "✓"}</span><span>{H(x,dk)}</span></div>' for i,x in enumerate(items))
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:200px">{surx(sur_,dk)}{tit(t,dk,92)}<div style="margin-top:50px">{li}</div></div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J">{foot}</div>""")
def g_sondage(bg,sur_,q,opts,foot="Réponds en commentaire 👇"):
    dk=bg=='N'
    box='rgba(255,255,255,.08)' if dk else '#fff'
    o=''.join(f'<div style="display:flex;align-items:center;gap:26px;padding:28px 34px;border-radius:26px;background:{box};font:600 38px J"><span style="color:{ROSEV if dk else FRAMB};font-weight:800">{chr(65+i)}</span>{x}</div>' for i,x in enumerate(opts))
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:250px">{surx(sur_,dk)}<div style="margin-top:24px;font:500 92px/1.04 J;letter-spacing:-.04em">{H(q,dk)}</div>
<div style="margin-top:56px;display:flex;flex-direction:column;gap:18px">{o}</div><div style="margin-top:40px;font:600 34px J;color:{ROSEV if dk else FRAMB}">{foot}</div></div>""")
def g_chiffre(bg,big,t,p):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:280px"><div style="font:500 340px/0.9 J;letter-spacing:-.06em">{big}</div>
<div style="margin-top:30px;font:500 80px/1.05 J;letter-spacing:-.04em">{H(t,dk)}</div>{para(p,dk,32)}</div>
<div style="position:absolute;left:80px;bottom:80px;font:700 30px J">gloova.fr</div>""")
# carrousel : couverture + slides
def c_cover(bg,sur_,t,p):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:330px">{surx(sur_,dk)}<div style="margin-top:24px;font:500 116px/1.0 J;letter-spacing:-.05em">{H(t,dk)}</div>{para(p,dk,32)}</div>
<div style="position:absolute;left:80px;bottom:80px">{pillx("Glisse",dk)}</div>""")
def c_slide(bg,n,tot,t,p,img=None,kind='tel',f=FA):
    dk=bg=='N'
    num=f'<div style="position:absolute;right:80px;top:78px;font:700 26px J;color:{ROSEV if dk else FRAMB}">{n}/{tot}</div>'
    dev=''
    if img and kind=='tel': dev=f'<div style="position:absolute;left:330px;top:620px">{telx(img,400,dk)}</div>'
    if img and kind=='ipad': dev=f'<div style="position:absolute;left:140px;top:640px">{ipad(img,800,dk)}</div>{fic(f,dk)}'
    if img and kind=='laptop': dev=f'<div style="position:absolute;left:140px;top:640px">{laptop(img,800)}</div>{fic(f,dk)}'
    top=170 if img else 360
    return base(bg,f"""{num}<div style="position:absolute;left:80px;right:80px;top:{top}px"><div style="font:500 {84 if img else 100}px/1.03 J;letter-spacing:-.045em">{H(t,dk)}</div>{para(p,dk,30)}{f'<div style="margin-top:18px;font:500 19px J;color:{chr(35)}8A8580">{f}</div>' if img else ''}</div>{dev}""")
def c_end(bg,t="Gratuit pour commencer.",p="14 jours de Pro offerts, sans carte bancaire. Sans engagement, sans commission."):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:380px"><div style="font:500 112px/1.02 J;letter-spacing:-.045em">{H(t,dk)}</div>{para(p,dk,34)}
<div style="margin-top:60px">{pillx("Essai gratuit sur gloova.fr",dk)}</div><div style="margin-top:22px;font:600 26px J">Lien en bio</div></div>""")
# ---------- contenus ----------
HT={'b':'#estheticienne #institutdebeaute #prothesisteongulaire #reservationenligne #gloova',
    'c':'#salondebeaute #coiffeuse #barbier #agendaenligne #gloova',
    'd':'#cilsetsourcils #onglerie #institutdebeaute #reservationenligne #gloova #prosdelabeaute'}
END="\n\n👉 Gratuit pour commencer, 14 jours de Pro offerts sans carte bancaire. Lien en bio : gloova.fr"
N=[
 dict(id='reel-annulation',fmt='reel',cap="Une annulation à 9 h ? Pas de panique 😮‍💨\n\nLa liste d'attente te montre qui attend un créneau. Tu préviens en un clic, la place se remplit."+END,ht='b'),
 dict(id='dk-rentable',fmt='image',page=lambda:g_txt('N',"Le rendez-vous le plus rentable, c'est celui que tu [ne perds pas].","Confirmation à la réservation, rappel la veille, liste d'attente. Gloova s'en occupe.",sz=100),cap="Le rendez-vous le plus rentable, c'est celui que tu ne perds pas ✨\n\nConfirmation tout de suite, rappel la veille, et une liste d'attente si quelqu'un annule."+END,ht='b'),
 dict(id='dk-lockscreen',fmt='image',page=lambda:g_tel('N',"Notifications","Une notif à chaque [réservation].","Tu sais tout de suite qui a réservé, même entre deux soins.",S('27-ecran-verrouille')),cap="Une notif à chaque réservation 🔔\n\nTu es en soin ? Pas grave. Tu verras la réservation dès que tu regardes ton téléphone."+END,ht='d'),
 dict(id='car-premier-jour',fmt='carousel',ht='b',cap="5 réglages à faire le premier jour sur Gloova 📌\n\nEnregistre ce post, tu le feras en 10 minutes."+END,
   pages=lambda:[c_cover('N',"Bien démarrer","5 réglages à faire le [premier jour].","Enregistre ce post pour plus tard."),
     c_slide('N',1,5,"Ajoute tes [prestations].","Avec la durée et le prix. Tu peux mettre une photo.",S('15-prestations')),
     c_slide('N',2,5,"Règle tes [horaires].","Et tes pauses, jour par jour.",S('20-horaires')),
     c_slide('N',3,5,"Active la question [allergies].","Elle est posée à chaque réservation.",S('14-ma-page')),
     c_slide('N',4,5,"Bloque tes [congés].","Ta page n'affiche aucun créneau pendant ta fermeture.",S('21-fermetures')),
     c_slide('N',5,5,"Partage ton [lien].","Dans ta bio Insta, sur Google, en QR code au comptoir.",S('13-mon-institut')),c_end('N')]),
 dict(id='reel-creer-salon',fmt='reel',cap="Créer ton salon sur Gloova, c'est 3 étapes ⏱️\n\nToi, ton salon, tes premières prestations. Et ta page de réservation est en ligne."+END,ht='c'),
 dict(id='dk-vrai-faux',fmt='image',page=lambda:g_txt('N',"Vrai ou faux ?<br>« Un agenda en ligne, c'est [trop cher]. »","Faux. Gloova est gratuit pour commencer. Et le Pro, c'est 9,99 € par mois, sans engagement ni commission.",sz=104,sur_="Vrai ou faux"),cap="Vrai ou faux ? « Un agenda en ligne, c'est trop cher. » 🤔\n\nFaux. Gloova est gratuit pour commencer (jusqu'à 5 rendez-vous par mois). Le Pro, c'est 9,99 € TTC par mois, sans engagement et sans commission."+END,ht='c'),
 dict(id='dk-ipad-semaine',fmt='image',page=lambda:g_ipad('N',"App iPad","Toute ton équipe sur [un seul écran].","Chaque praticienne a sa colonne. Tu vois la semaine d'un coup d'œil.",b64(IPAD+'05-agenda-semaine.png')),cap="Toute ton équipe sur un seul écran 👩‍🎨👩‍🎨👨‍🎨\n\nSur iPad, chaque praticienne a sa colonne. Idéal à l'accueil."+END,ht='c'),
 dict(id='reel-cloture',fmt='reel',cap="18 h 59. Tu fermes ta caisse en 1 minute ✅\n\nLa caisse du jour, les rendez-vous à vérifier, et tes chiffres du mois."+END,ht='b'),
 dict(id='car-chiffres',fmt='carousel',ht='b',cap="Tes chiffres, sans tableur 📊\n\nChiffre d'affaires, dépenses, remplissage par jour : tout est dans l'app."+END,
   pages=lambda:[c_cover('N',"Tes chiffres","Tes chiffres, [sans tableur].","Ce que tu vois dans l'app Gloova."),
     c_slide('N',1,3,"Ton [bénéfice] du mois.","Chiffre d'affaires moins dépenses, calculé pour toi.",S('17-finances')),
     c_slide('N',2,3,"Tes jours [calmes].","Le remplissage jour par jour, pour savoir quand lancer une offre.",S('18-statistiques')),
     c_slide('N',3,3,"Ta caisse du [jour].","Carte, espèces, acomptes : tout est rangé.",S('09-cloturer')),c_end('N')]),
 dict(id='dk-sondage-messages',fmt='image',page=lambda:g_sondage('N',"Sondage","Combien de messages pour [un seul] rendez-vous ?",["1 ou 2","3 à 5","Plus de 5","J'ai arrêté de compter 😅"]),cap="Sois honnête : combien de messages pour caler UN rendez-vous ? 😅\n\nRéponds en commentaire, A, B, C ou D 👇"+END,ht='d'),
 dict(id='reel-allergies',fmt='reel',cap="Ta cliente a une allergie ? Tu le sais avant le soin ⚠️\n\nLa question est posée à la réservation. L'alerte s'affiche sur son rendez-vous et sur sa fiche."+END,ht='b'),
 dict(id='dk-actions',fmt='image',page=lambda:g_tel('N',"Actions rapides","Tout se fait en [un geste].","Nouveau rendez-vous, encaisser, vendre un bon cadeau, partager ta page.",S('03-actions')),cap="Tout se fait en un geste 👆\n\nNouveau rendez-vous, bloquer un créneau, encaisser, vendre un bon cadeau : un appui sur la fleur et c'est parti."+END,ht='c'),
 dict(id='car-semaine-type',fmt='carousel',ht='d',cap="Ta semaine avec Gloova, du lundi au samedi 🗓️"+END,
   pages=lambda:[c_cover('N',"Ta semaine","Ta semaine avec [Gloova].","Du lundi au samedi."),
     c_slide('N',1,4,"Lundi : tu vois ta [semaine].","Les créneaux pris et ceux encore libres.",S('05-agenda-semaine')),
     c_slide('N',2,4,"Mercredi : une [annulation].","La liste d'attente te dit qui prévenir.",S('22-liste-attente')),
     c_slide('N',3,4,"Vendredi : tu [relances].","Les clientes à relancer s'affichent toutes seules.",S('10-clientes')),
     c_slide('N',4,4,"Samedi : tu [clôtures].","Ta caisse du jour en une minute.",S('09-cloturer')),c_end('N')]),
 dict(id='reel-site',fmt='reel',cap="Tes clients te trouvent sur gloova.fr 🔎\n\nIls cherchent un soin près de chez eux, voient tes créneaux libres et réservent."+END,ht='c'),
 dict(id='dk-bio',fmt='image',page=lambda:g_txt('N',"Ton lien en bio travaille [pendant que tu dors].","Tes clients réservent à 23 h, le dimanche, pendant tes soins. Toi, tu te reposes.",sz=108),cap="Ton lien en bio travaille pendant que tu dors 🌙\n\nTes clients réservent à 23 h, le dimanche, pendant tes soins."+END,ht='b'),
 dict(id='reel-equipe',fmt='reel',cap="Ton équipe, tes horaires, tes congés : tout au même endroit 👯‍♀️"+END,ht='c'),
 dict(id='dk-30sec',fmt='image',page=lambda:g_liste('N',"Ce que tes clients veulent","Réserver [simplement].",["En 30 secondes","À 23 h, sans t'appeler","Depuis ta bio Instagram","Avec un rappel la veille"]),cap="Ce que tes clients veulent vraiment 👇\n\nRéserver vite, quand ils veulent, sans t'appeler. Gloova leur donne exactement ça."+END,ht='d'),
]
R=[
 dict(id='r-liste-attente',fmt='image',page=lambda:g_tel('R',"Liste d'attente","Une annulation ? Ta place se [remplit].","Gloova te montre qui attend ce créneau. Tu préviens en un clic.",S('22-liste-attente')),cap="Une annulation ? Ta place se remplit 🙌\n\nLa liste d'attente te montre les clientes qui attendent ce créneau."+END,ht='b'),
 dict(id='r-ipad-jour',fmt='image',page=lambda:g_ipad('R',"App iPad","Ton agenda du jour, [en grand].","Parfait à l'accueil : chaque rendez-vous, chaque praticienne.",b64(IPAD+'04-agenda-jour.png')),cap="Ton agenda du jour, en grand 📅\n\nSur iPad, à l'accueil, tout le monde voit la journée."+END,ht='c'),
 dict(id='car-fetes',fmt='carousel',ht='b',cap="Prépare les fêtes avec Gloova 🎄\n\nCartes cadeaux, congés, liste d'attente : 3 réglages avant Noël."+END,
   pages=lambda:[c_cover('R',"Spécial fêtes","Prépare les [fêtes] avec Gloova.","3 réglages avant Noël."),
     c_slide('R',1,3,"Vends des [cartes cadeaux].","Tes clients les offrent, tu encaisses tout de suite.",S('24-cadeaux')),
     c_slide('R',2,3,"Bloque tes [congés].","Ta page de réservation n'affiche aucun créneau pendant ta fermeture.",S('21-fermetures')),
     c_slide('R',3,3,"Remplis les [désistements].","Décembre, ça bouge : la liste d'attente prévient les clientes qui attendent.",S('22-liste-attente')),c_end('R')]),
 dict(id='r-site-trouver',fmt='image',page=lambda:g_tel('R',"Sur gloova.fr","Tes futurs clients te [trouvent] ici.","Ils cherchent un soin près de chez eux et réservent un créneau libre.",crop_site('05-trouver-un-salon'),f=FS),cap="Tes futurs clients te trouvent sur gloova.fr 📍\n\nIls cherchent un soin près de chez eux, voient les créneaux libres et réservent."+END,ht='c'),
 dict(id='r-txt-rappel',fmt='image',page=lambda:g_txt('R',"Un rappel la veille.<br>[Moins de lapins].","Gloova envoie un e-mail de rappel à tes clients avant leur rendez-vous. Automatiquement.",sz=120),cap="Un rappel la veille. Moins de lapins 🐰\n\nLe rappel part tout seul, tu n'as rien à faire."+END,ht='b'),
 dict(id='r-cadeaux',fmt='image',page=lambda:g_tel('R',"Cartes cadeaux","Noël approche. Tes [cartes cadeaux] sont prêtes ?","Vends-les au salon ou en ligne. Le code se vérifie au rendez-vous.",S('24-cadeaux')),cap="Noël approche 🎁 Tes cartes cadeaux sont prêtes ?\n\nAvec Gloova (Pro+ et Ultra), tu les vends au salon ou en ligne."+END,ht='d'),
 dict(id='r-ipad-clientes',fmt='image',page=lambda:g_ipad('R',"App iPad","Toutes tes clientes, [à portée de main].","La fiche s'ouvre à côté de la liste : historique, notes, allergies.",b64(IPAD+'10-clientes.png')),cap="Toutes tes clientes, à portée de main 💁‍♀️\n\nSur iPad, la fiche s'ouvre à côté de la liste."+END,ht='b'),
 dict(id='r-txt-gratuit',fmt='image',page=lambda:g_txt('R',"Gratuit pour [commencer].","Jusqu'à 5 rendez-vous par mois, ta page de réservation, ton agenda. Et 14 jours de Pro offerts, sans carte bancaire.",sz=140,top=330),cap="Gratuit pour commencer 🌸\n\nTa page de réservation, ton agenda, jusqu'à 5 rendez-vous par mois. Sans carte bancaire."+END,ht='c'),
 dict(id='car-cote-cliente',fmt='carousel',ht='c',cap="Comment tes clients réservent chez toi, étape par étape 📱"+END,
   pages=lambda:[c_cover('R',"Côté client","Comment tes clients [réservent] chez toi.","En 3 étapes, depuis ta bio."),
     c_slide('R',1,3,"Ils ouvrent [ta page].","Ton nom, ta photo, tes horaires.",crop_site('06-page-salon'),f=FS),
     c_slide('R',2,3,"Ils choisissent un [soin].","Avec la durée et le prix.",crop_site('06-page-salon',280),f=FS),
     c_slide('R',3,3,"Ils prennent un [créneau].","Et tu reçois une notif.",S('27-ecran-verrouille')),c_end('R')]),
 dict(id='r-fiche',fmt='image',page=lambda:g_tel('R',"Fiche cliente","Chaque cliente, [son historique].","Ses soins, ses notes, ses allergies, ses points fidélité.",S('11-fiche-cliente')),cap="Chaque cliente a son historique 📒\n\nSes soins, tes notes (« préfère le samedi matin »), ses allergies."+END,ht='d'),
 dict(id='r-ipad-caisse',fmt='image',page=lambda:g_ipad('R',"App iPad","Ta caisse du jour, [au comptoir].","Encaisse et clôture ta journée directement sur l'iPad.",b64(IPAD+'09-cloturer.png')),cap="Ta caisse du jour, au comptoir 💳\n\nSur iPad, tu encaisses et tu clôtures ta journée."+END,ht='b'),
 dict(id='r-txt-fermeture',fmt='image',page=lambda:g_liste('R',"Avant les fêtes","Ta check-list [de fin d'année].",["Bloque tes congés","Préviens tes clients","Mets tes cartes cadeaux en avant","Laisse ta page ouverte pour janvier"]),cap="Ta check-list de fin d'année ✅\n\nEnregistre-la pour ne rien oublier avant de fermer."+END,ht='d'),
 dict(id='r-stock',fmt='image',page=lambda:g_tel('R',"Produits et stock","Ton stock te prévient [avant la rupture].","Une alerte quand un produit passe sous le seuil.",S('23-stock')),cap="Ton stock te prévient avant la rupture 🧴\n\nUne alerte s'affiche quand il reste peu de produit."+END,ht='c'),
 dict(id='car-formules',fmt='carousel',ht='c',cap="Quelle formule Gloova pour toi ? 🤍\n\nGratuit, Pro, Pro+ ou Ultra. Sans engagement, sans commission."+END,
   pages=lambda:[c_cover('R',"Les formules","Quelle formule [pour toi] ?","Sans engagement, sans commission."),
     c_slide('R',1,4,"Gratuit : [0 €].","Ta page de réservation, ton agenda, jusqu'à 5 rendez-vous par mois."),
     c_slide('R',2,4,"Pro : [9,99 €] / mois.","Rendez-vous et fiches clientes illimités, suivi des finances."),
     c_slide('R',3,4,"Pro+ : [13,99 €] / mois.","Tout Pro, plus fidélité, cartes cadeaux, codes promo et acomptes en ligne."),
     c_slide('R',4,4,"Ultra : [15,99 €] / mois.","Tout Pro+, pour les équipes : un agenda par employé."),c_end('R')]),
 dict(id='r-site-tarifs',fmt='image',page=lambda:g_tel('R',"Tarifs","Un prix fixe, [zéro commission].","14 jours de Pro offerts, sans carte bancaire. Puis tu choisis.",crop_site('02-tarifs'),f=FS),cap="Un prix fixe, zéro commission 💸\n\nPro dès 9,99 € TTC par mois, sans engagement."+END,ht='b'),
 dict(id='r-prestations',fmt='image',page=lambda:g_tel('R',"Prestations","Tes soins, [avec photo] et prix.","Tes clients voient exactement ce qu'ils réservent.",S('15-prestations')),cap="Tes soins avec photo et prix 📸\n\nTes clients savent exactement ce qu'ils réservent."+END,ht='d'),

]
C=[
 dict(id='c-ordi-accueil',fmt='image',page=lambda:g_laptop('C',"Sur ordinateur","Ton tableau de bord, [sur grand écran].","Rendez-vous du jour, encaissé, nouvelles réservations.",b64(D+'3-espace-pro/03-accueil.jpg')),cap="Ton tableau de bord, sur grand écran 💻"+END,ht='c'),
 dict(id='c-semaine',fmt='image',page=lambda:g_tel('C',"Agenda","Ta semaine, [en couleurs].","Une couleur par praticienne. Tu vois tout de suite qui fait quoi.",S('05-agenda-semaine')),cap="Ta semaine, en couleurs 🎨\n\nUne couleur par praticienne."+END,ht='d'),
 dict(id='c-3signes',fmt='image',page=lambda:g_liste('C',"Le test","3 signes qu'il te faut [un agenda en ligne].",["Tu réponds aux messages le soir","Tu oublies de noter des rendez-vous","Tes clients ne viennent pas, sans prévenir"],num=True),cap="3 signes qu'il te faut un agenda en ligne 👀\n\nTu te reconnais ? Dis-nous combien en commentaire."+END,ht='b'),
 dict(id='car-installer',fmt='carousel',ht='c',cap="Installer Gloova en 10 minutes ⏱️\n\nEt si tu préfères, on peut le faire avec toi."+END,
   pages=lambda:[c_cover('C',"Tuto","Installer Gloova en [10 minutes].","3 étapes, depuis ton téléphone."),
     c_slide('C',1,4,"Toi.","Ton prénom, ton e-mail.",S('01b-creer-mon-salon-1-vous')),
     c_slide('C',2,4,"Ton [salon].","Son nom, ta ville, ton métier.",S('01c-creer-mon-salon-2-votre-salon')),
     c_slide('C',3,4,"Tes [prestations].","On te propose les plus courantes. Tu changes tout ensuite.",S('01d-creer-mon-salon-3-prestations')),
     c_slide('C',4,4,"C'est [en ligne].","Ta page de réservation est prête à partager.",S('01e-creer-mon-salon-c-est-pret')),c_end('C')]),
 dict(id='c-ordi-clients',fmt='image',page=lambda:g_laptop('C',"Sur ordinateur","Ton fichier clients, [enfin rangé].","Recherche, historique, clients à relancer.",b64(D+'3-espace-pro/05-clients.jpg')),cap="Ton fichier clients, enfin rangé 🗂️"+END,ht='b'),
 dict(id='c-nouveau-rdv',fmt='image',page=lambda:g_tel('C',"Nouveau rendez-vous","Un rendez-vous en [3 gestes].","La cliente, le soin, le créneau. La confirmation part toute seule.",S('08-nouveau-rdv')),cap="Un rendez-vous en 3 gestes ✌️\n\nLa cliente, le soin, le créneau. C'est tout."+END,ht='c'),
 dict(id='c-24h',fmt='image',page=lambda:g_chiffre('C',"24h","Ta page est ouverte [24 h/24].","Toi, non. Et c'est très bien comme ça."),cap="Ta page est ouverte 24 h/24. Toi, non 😌\n\nTes clients réservent quand ils veulent."+END,ht='d'),
 dict(id='car-journee',fmt='carousel',ht='b',cap="Une journée avec la nouvelle app Gloova ☀️"+END,
   pages=lambda:[c_cover('C',"Une journée","Une journée avec [Gloova].","Du matin au soir."),
     c_slide('C',1,4,"9 h : ta journée [d'un coup d'œil].","Rendez-vous, prévu, nouvelles réservations.",S('02-accueil')),
     c_slide('C',2,4,"11 h : l'agenda [du jour].","Par praticienne.",S('04-agenda-jour')),
     c_slide('C',3,4,"15 h : un rendez-vous [en détail].","Allergie, acompte, notes.",S('07-rendez-vous')),
     c_slide('C',4,4,"19 h : tu [clôtures].","Ta caisse du jour.",S('09-cloturer')),c_end('C')]),
 dict(id='c-ordi-finances',fmt='image',page=lambda:g_laptop('C',"Sur ordinateur","Tes finances du mois, [claires].","Chiffre d'affaires, dépenses, bénéfice.",b64(D+'3-espace-pro/08-finances.jpg')),cap="Tes finances du mois, claires 📈"+END,ht='c'),
 dict(id='c-stats',fmt='image',page=lambda:g_tel('C',"Statistiques","Tes jours calmes, [enfin visibles].","Et une idée pour les remplir.",S('18-statistiques')),cap="Tes jours calmes, enfin visibles 📉📈\n\nLe remplissage jour par jour, pour savoir quand faire une offre."+END,ht='b'),
 dict(id='c-engagement',fmt='image',page=lambda:g_txt('C',"Sans engagement.<br>Tu restes parce que [ça marche].","Tu peux arrêter quand tu veux. Pas de frais cachés, pas de commission.",sz=110),cap="Sans engagement. Tu restes parce que ça marche 🤍"+END,ht='c'),
 dict(id='car-lien-bio',fmt='carousel',ht='d',cap="Mettre ton lien de réservation dans ta bio Instagram 📲\n\nEnregistre ce tuto."+END,
   pages=lambda:[c_cover('C',"Tuto","Ton lien de réservation [en bio].","4 étapes, 2 minutes."),
     c_slide('C',1,4,"Copie [ton lien].","Dans Gloova : Institut, puis Ma page, puis Copier.",S('14-ma-page')),
     c_slide('C',2,4,"Ouvre ton profil [Instagram].","Puis « Modifier le profil »."),
     c_slide('C',3,4,"Ajoute un [lien].","Colle ton lien gloova.fr/salon/… et enregistre."),
     c_slide('C',4,4,"C'est [prêt].","Tes clients réservent depuis ta bio, 24 h/24."),c_end('C')]),
 dict(id='c-site-blog',fmt='image',page=lambda:g_laptop('C',"Le blog Gloova","Des conseils pour [remplir] ton agenda.","Gestion, prix, réseaux sociaux : des articles courts, écrits pour les pros de la beauté.",b64('/home/claude/blog_top.jpg'),f=FS),cap="Des conseils pour remplir ton agenda 📚\n\nLe blog Gloova : des articles courts, pour les pros de la beauté."+END,ht='b'),
 dict(id='c-sondage-pire',fmt='image',page=lambda:g_sondage('C',"Sondage","Ton pire moment de [la semaine] ?",["Le lundi matin","Un rendez-vous oublié","Les messages du soir","La compta"]),cap="Ton pire moment de la semaine ? 😩\n\nRéponds A, B, C ou D en commentaire 👇"+END,ht='d'),
 dict(id='c-ma-page',fmt='image',page=lambda:g_tel('C',"Ma page de réservation","Tu choisis [ce que tu actives].","Réservation en ligne, question allergies, QR code à imprimer.",S('14-ma-page')),cap="Ta page de réservation, tes règles ⚙️\n\nRéservation en ligne, question allergies, QR code pour ton comptoir."+END,ht='c'),
 dict(id='car-nouvelle-app',fmt='carousel',ht='b',cap="Ce qui change dans la nouvelle app Gloova ✨"+END,
   pages=lambda:[c_cover('C',"Nouveautés","Ce qui change dans [la nouvelle app].","4 nouveautés à découvrir."),
     c_slide('C',1,4,"Ton salon [dès l'ouverture].","La photo de ton institut en haut de l'accueil.",S('02-accueil')),
     c_slide('C',2,4,"Des [actions rapides].","Un appui sur la fleur, et c'est parti.",S('03-actions')),
     c_slide('C',3,4,"Des [notifications] claires.","Réservations, acomptes, liste d'attente.",S('12-notifications')),
     c_slide('C',4,4,"L'app à [ta couleur].","7 couleurs au choix.",S('28-couleurs-de-l-app')),c_end('C',"Mets ton app à jour.","Pas encore sur Gloova ? Gratuit pour commencer, 14 jours de Pro offerts.")]),
 dict(id='c-txt-acompte',fmt='image',page=lambda:g_txt('C',"Un acompte en ligne.<br>Un rendez-vous [tenu].","Pour tes soins longs, demande un acompte à la réservation. Inclus dans Pro+ et Ultra.",sz=112),cap="Un acompte en ligne, un rendez-vous tenu 🤝\n\nPour tes soins longs, l'acompte se paie à la réservation (Pro+ et Ultra)."+END,ht='b'),
]
P=['N','R','C']
def plan():
    pools={'N':iter(N),'R':iter(R),'C':iter(C)}; cells=[]
    for k in range(50):
        r=4+k//3; c=k%3; col=P[(c+r)%3]; e=next(pools[col]); e=dict(e); e['col']=col; e['k']=k; cells.append(e)
    return cells
async def main(only=None):
    cells=plan()
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for e in cells:
            if e['fmt']=='reel': continue
            if only and e['id'] not in only: continue
            pages=[e['page']()] if e['fmt']=='image' else e['pages']()
            for i,h in enumerate(pages):
                await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
                n=f"{e['id']}.jpg" if e['fmt']=='image' else f"{e['id']}-{i+1}.jpg"
                await pg.screenshot(path=f'{O}/{n}',type='jpeg',quality=92)
        await b.close()
    json.dump([{k:v for k,v in e.items() if k not in('page','pages')} for e in cells],open(O+'/plan.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': asyncio.run(main(sys.argv[1:] or None))
