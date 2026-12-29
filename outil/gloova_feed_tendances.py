"""Apercus du feed Gloova : (1) programmation reelle de janvier avec les 3 carrousels Tendances, (2) feed factice « plus proche de ce que font les grandes plateformes ». Maquettes seulement."""
import asyncio, os, json
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
R='/home/claude/visuels-jbkt/'; T=R+'images/gloova-tendances/'; C=R+'banque/photos-ia/tendances-campagne/'
def loc(u): return R+u.split('/main/')[1]
rows=[r for r in json.load(open('/tmp/feed.json')) if r['st'] in('scheduled','published') and '2026-12-24'<=(r['s'] or '')<'2027-01-21']
SW={'q-retard':(T+'ongles-janvier-1.jpg','Tendances ongles'),'q-acompte':(T+'maquillage-janvier-1.jpg','Tendances maquillage'),'q-dimanche':(T+'coiffure-janvier-1.jpg','Tendances coiffure')}
def tile(img,lab='',new=False,pos='center'):
    b=f'<div style="position:absolute;left:10px;bottom:10px;padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.94);font:700 17px J;color:{NOIR}">{lab}</div>' if lab else ''
    n=f'<div style="position:absolute;right:10px;top:10px;padding:6px 12px;border-radius:999px;background:{FRAMB};font:800 16px J;color:#fff">NOUVEAU</div>' if new else ''
    return f'<div style="position:relative;width:356px;height:475px;background:url({b64(img)}) {pos}/cover">{b}{n}</div>'
def grid(titre,sous,tiles):
    return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;font-family:J;background:#fff}}</style></head><body><div style="padding:34px 30px 22px"><div style="font:800 40px J;letter-spacing:-.03em;color:{NOIR}">{titre}</div><div style="margin-top:6px;font:500 22px J;color:#666">{sous}</div></div><div style="display:grid;grid-template-columns:repeat(3,356px);gap:6px">{"".join(tiles)}</div></body></html>'
def feed1():
    t=[]
    for r in sorted(rows,key=lambda r:r['s'],reverse=True):
        d=r['s'][8:10]+'/'+r['s'][5:7]
        if r['id'] in SW: t.append(tile(SW[r['id']][0],d+' · '+SW[r['id']][1],True))
        else: t.append(tile(loc(r['img']),d+(' · réel' if r['f']=='Reel' else '')))
    return grid('Ton feed de janvier, avec les tendances','Le plus récent en haut. Les 3 carrousels remplacent 3 posts texte (04, 06 et 08/01).',t)
def txt(bg,fg,sur,t):
    return f'<div style="position:relative;width:356px;height:475px;background:{bg};color:{fg};padding:34px 28px"><div style="font:700 14px J;letter-spacing:.14em;text-transform:uppercase;opacity:.7">{sur}</div><div style="margin-top:14px;font:500 40px/1.05 J;letter-spacing:-.04em">{t}</div></div>'
def ph(img,sur,t,pos='center top'):
    return f'<div style="position:relative;width:356px;height:475px;background:url({b64(img)}) {pos}/cover"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(29,31,32,0) 50%,rgba(29,31,32,.60))"></div><div style="position:absolute;left:22px;right:22px;bottom:22px;color:#fff"><div style="font:700 13px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV}">{sur}</div><div style="margin-top:8px;font:500 32px/1.05 J;letter-spacing:-.04em">{t}</div></div></div>'
def duo(a,b,t):
    return f'<div style="position:relative;width:356px;height:475px"><div style="position:absolute;left:0;top:0;width:178px;height:391px;background:url({b64(a)}) center/cover"></div><div style="position:absolute;left:178px;top:0;width:178px;height:391px;background:url({b64(b)}) center/cover"></div><div style="position:absolute;left:150px;top:167px;width:56px;height:56px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font:800 20px/1 J;color:{NOIR};padding-bottom:3px">ou</div><div style="position:absolute;left:0;right:0;bottom:0;height:84px;display:flex;align-items:center;padding:0 20px;background:#F6F2EC;color:{NOIR};font:500 23px/1.12 J">{t}</div></div>'
def vide(t,s):
    return f'<div style="width:356px;height:475px;border:3px dashed #c9bfb6;background:#f6f1ec;padding:34px 28px;color:{NOIR}"><div style="font:700 14px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">À tourner / à trouver</div><div style="margin-top:14px;font:500 32px/1.08 J;letter-spacing:-.04em">{t}</div><div style="margin-top:14px;font:500 19px/1.35 J;color:#666">{s}</div></div>'
def feed2():
    P=C+'janv27-'; Y=C+'2027/'; cov=R+'images/gloova-reels-couvertures/'
    t=[ph(P+'ongles-couverture.jpg','Tendances · janvier','Les 5 ongles du mois','center'),
       vide('Une vraie pro dans son salon','Portrait d\'une cliente Gloova, en collab avec son compte.'),
       ph(P+'maq-couverture.jpg','Tendances · janvier','Les 4 maquillages du mois'),
       duo(P+'ongles-cerise-noire.jpg',P+'ongles-brun-chocolat.jpg','Le match : cerise noire ou brun chocolat ?'),
       tile(cov+'p5-r04-soirees.jpg','Réel'),
       ph(P+'coif-couverture.jpg','Tendances · janvier','Les 4 coiffures du mois'),
       ph(Y+'fev-ongles.jpg','Idée du jour','La manucure de Saint-Valentin','center'),
       txt('#1D1F20','#fff','Question','Ton pire message reçu à 23 h ?'),
       vide('Concours avec un partenaire','Une marque ou une créatrice suivie par les pros. Lot à décider avec Julien.'),
       ph(Y+'mai-coif.jpg','Inspiration','Le chignon tressé, vu de dos','center'),
       tile(R+'images/gloova-rappel-nouveau/rappel-1-C.jpg','Nouveauté Gloova'),
       vide('Karim ou Julien face caméra','30 secondes : « pourquoi on a créé Gloova ».')]
    return grid('Feed factice : une direction possible','Plus d\'images beauté et d\'humains, Gloova en fil rouge. Les cases en pointillés demandent de vraies personnes.',t)
def feed3(reels=True):
    P=C+'janv27-'; Y=C+'2027/'; cov=R+'images/gloova-reels-couvertures/'; D=R+'images/gloova-damier/'
    mid=[tile(cov+'p5-r04-soirees.jpg','Réel'),tile(cov+'p5-blog-dos.jpg','Réel'),tile(cov+'p5-r08-oublient.jpg','Réel'),tile(cov+'p5-r05-calcul.jpg','Réel'),tile(cov+'p5-blog-seule.jpg','Réel')] if reels else [
        duo(P+'maq-levres-baies.jpg',P+'maq-smoky-fondu.jpg','Le match : lèvres baies ou smoky ?'),ph(Y+'mai-coif.jpg','Inspiration','Le chignon tressé, vu de dos','center'),duo(P+'coif-butterfly.jpg',P+'coif-bordeaux.jpg','Le match : butterfly cut ou bordeaux ?'),ph(Y+'oct-ongles.jpg','Inspiration','Le brun, sur ongles amande','center'),ph(Y+'sept-maq.jpg','Inspiration','Le carré net, bouche mate')]
    t=[ph(P+'ongles-couverture.jpg','Tendances · janvier','Les 5 ongles du mois','center'),mid[0],ph(P+'maq-couverture.jpg','Tendances · janvier','Les 4 maquillages du mois'),
       tile(D+'q-retard-C.jpg'),duo(P+'ongles-cerise-noire.jpg',P+'ongles-brun-chocolat.jpg','Le match : cerise noire ou brun chocolat ?'),tile(D+'t-installation-R.jpg'),
       ph(P+'coif-couverture.jpg','Tendances · janvier','Les 4 coiffures du mois'),mid[1],tile(D+'t-page-4-lignes-N.jpg'),
       tile(R+'images/gloova-rappel-nouveau/rappel-1-C.jpg'),mid[2],ph(Y+'fev-ongles.jpg','Tendances · février','Les ongles du mois','center'),
       tile(D+'q-acompte-R.jpg'),mid[3],ph(Y+'fev-maq.jpg','Tendances · février','Les maquillages du mois'),
       ph(Y+'fev-coif.jpg','Tendances · février','Les coiffures du mois'),mid[4],tile(D+'t-reservent-seules-N.jpg')]
    return grid('Feed factice '+('avec les réels' if reels else 'sans les réels'),'Tes visuels actuels (beige, rose, noir) mélangés aux tendances et aux images beauté.',t)
def feed4():
    P=C+'janv27-'; Y=C+'2027/'; cov=R+'images/gloova-reels-couvertures/'; D=R+'images/gloova-damier/'
    RE=['p5-h03-5minutes','p5-blog-dos','p5-h04-petit-prix','p5-r07-23h','p5-r08-oublient','p5-r05-calcul','p5-r06-checklist','p5-r09-confirmer','p5-r03-retard','p5-r10-annulation']
    TX=['q-retard-C','q-acompte-R','q-dimanche-N','q-reservation-C','t-installation-R','t-page-4-lignes-N','t-prestation-C','t-messages-heure-R','t-reservent-seules-N','t-jour-charge-C']
    PHO=[(P+'ongles-couverture.jpg','Tendances · janvier','Les 5 ongles du mois','center'),(P+'maq-couverture.jpg','Tendances · janvier','Les 4 maquillages du mois','center top'),(P+'coif-couverture.jpg','Tendances · janvier','Les 4 coiffures du mois','center top'),
      (Y+'oct-ongles.jpg','Conseil','Augmenter tes prix sans perdre tes clients','center'),(Y+'sept-maq.jpg','Conseil','Dire non à un petit prix, avec le sourire','center top'),(Y+'mai-coif.jpg','Conseil','Les jours creux de février : 3 idées','center'),
      (Y+'fev-ongles.jpg','Conseil','Préparer la Saint-Valentin dès maintenant','center'),(Y+'juin-maq.jpg','Conseil','Ta bio Instagram en 4 lignes','center top'),(Y+'nov-coif.jpg','Conseil','Que répondre à un message à 23 h ?','center top'),(Y+'nov-ongles.jpg','Conseil','Rendez-vous manqués : ta règle, noir sur blanc','center')]
    seq=[]
    for i in range(10):
        a=('t',TX[i]); b=('r',RE[i]); c=('p',PHO[i])
        seq+= [a,b,c] if i%2==0 else [c,b,a]
    t=[]
    for n,(k,v) in reversed(list(enumerate(seq,1))):
        d=f'{n:02d}/01'
        if k=='t': t.append(tile(D+v+'.jpg',d))
        elif k=='r': t.append(tile(cov+v+'.jpg',d+' · réel'))
        else: t.append(ph(v[0],d+' · '+v[1],v[2],v[3]))
    return grid('Nouveau feed de janvier : proposition','Réels au milieu (1 jour sur 3 au lieu de 1 sur 2). Sur les côtés : images beauté et posts texte en alternance.',t)
def glv(img,titre,l1,l2,pos='center'):
    return f'<div style="position:relative;width:356px;height:475px;background:url({b64(img)}) {pos}/cover"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(29,31,32,.10) 30%,rgba(29,31,32,.82))"></div><div style="position:absolute;left:18px;right:18px;top:18px;padding:13px 15px;border-radius:18px;background:rgba(255,255,255,.95);display:flex;gap:11px;align-items:center"><img src="{FN}" style="height:30px"><div><div style="font:800 15px/1.2 J;color:{NOIR}">{l1}</div><div style="font:500 14px/1.25 J;color:#666">{l2}</div></div></div><div style="position:absolute;left:22px;right:22px;bottom:22px;color:#fff"><div style="font:700 13px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV}">Avec Gloova</div><div style="margin-top:8px;font:500 31px/1.06 J;letter-spacing:-.04em">{titre}</div></div></div>'
def feed5(video=True):
    P=C+'janv27-'; Y=C+'2027/'; cov=R+'images/gloova-reels-couvertures/'
    T=[ph(P+'ongles-couverture.jpg','Tendances · janvier','Les 5 ongles du mois','center'),ph(P+'maq-couverture.jpg','Tendances · janvier','Les 4 maquillages du mois'),ph(P+'coif-couverture.jpg','Tendances · janvier','Les 4 coiffures du mois')]
    Co=[ph(Y+'oct-ongles.jpg','Conseil','Augmenter tes prix sans perdre tes clients','center'),ph(Y+'sept-maq.jpg','Conseil','Dire non à un petit prix, avec le sourire'),ph(Y+'mai-coif.jpg','Conseil','Les jours creux de février : 3 idées','center'),ph(Y+'juin-maq.jpg','Conseil','Ta bio Instagram en 4 lignes')]
    M=[duo(P+'ongles-cerise-noire.jpg',P+'ongles-brun-chocolat.jpg','Le match : cerise noire ou brun chocolat ?'),duo(P+'maq-levres-baies.jpg',P+'maq-smoky-fondu.jpg','Le match : lèvres baies ou smoky ?'),duo(P+'coif-butterfly.jpg',P+'coif-bordeaux.jpg','Le match : butterfly cut ou bordeaux ?')]
    G=[glv(Y+'avr-ongles.jpg','Tes clients réservent seuls. Même à 23 h.','Nouveau rendez-vous · 23:04','Pose complète, demain à 10:00'),glv(Y+'dec-coif.jpg','Le rappel part tout seul.','Rappel envoyé','C\'est demain, mardi à 14:00'),glv(Y+'juil-maq.jpg','L\'acompte, avant le rendez-vous.','Acompte reçu','Soin visage éclat, samedi à 11:00','center top'),glv(Y+'aout-ongles.jpg','Gratuit pour commencer.','Ta page de réservation est en ligne','Tes clients réservent depuis ton lien'),glv(Y+'mars-coif.jpg','Ton agenda, d\'un coup d\'œil.','Aujourd\'hui · 6 rendez-vous','Prochain : 14:00, brushing','center top'),glv(Y+'juin-coif.jpg','Une place se libère ? Tes clients le savent.','Liste d\'attente','Une place vient de se libérer')]
    Re=[tile(cov+k+'.jpg','Réel') for k in ['p5-r04-soirees','p5-blog-dos','p5-r08-oublient','p5-r05-calcul','p5-blog-seule','p5-r07-23h']]
    if video:
        t=[T[0],Re[0],G[0], G[1],Re[1],T[1], M[0],Re[2],Co[0], G[2],Re[3],T[2], Co[1],Re[4],G[3], M[1],Re[5],Co[2]]
        ti,so='Feed proposé, avec vidéo au milieu','Les posts « ce qu\'on vend » passent sur photo, dans la même DA que les tendances.'
    else:
        t=[T[0],G[0],T[1], G[1],M[0],Co[0], T[2],G[2],M[1], Co[1],G[3],Co[2], M[2],G[4],Co[3], G[5],ph(Y+'fev-ongles.jpg','Tendances · février','Les ongles du mois','center'),ph(Y+'fev-maq.jpg','Tendances · février','Les maquillages du mois')]
        ti,so='Feed proposé, sans vidéo','Tendances, conseils, matchs et posts Gloova, tout sur photo.'
    return grid(ti,so,t)
def glv2(k,titre,l1,l2,sous=''):
    bg={'C':'#F6F2EC','R':'#F4DFDF','N':NOIR}[k]; dk=k=='N'; fg='#fff' if dk else NOIR
    card='#2B2E30' if dk else '#fff'; c1='#fff' if dk else NOIR; c2='rgba(255,255,255,.65)' if dk else '#666'
    logo=f'<div style="width:38px;height:38px;border-radius:11px;background:{"#fff" if dk else "#F4DFDF"};display:flex;align-items:center;justify-content:center;flex:none"><img src="{FN}" style="height:24px"></div>'
    return f'<div style="position:relative;width:356px;height:475px;background:{bg};color:{fg}"><div style="position:absolute;left:18px;right:18px;top:18px;padding:12px 14px;border-radius:18px;background:{card};box-shadow:0 6px 18px rgba(29,31,32,.10);display:flex;gap:11px;align-items:center">{logo}<div><div style="font:800 15px/1.2 J;color:{c1}">{l1}</div><div style="font:500 14px/1.25 J;color:{c2}">{l2}</div></div></div><div style="position:absolute;left:24px;right:24px;top:150px"><div style="font:700 13px J;letter-spacing:.14em;text-transform:uppercase;color:{ROSEV if dk else FRAMB}">Avec Gloova</div><div style="margin-top:12px;font:500 43px/1.04 J;letter-spacing:-.045em">{H(titre,dk)}</div><div style="margin-top:14px;font:500 17px/1.35 J;opacity:.7">{sous}</div></div><div style="position:absolute;left:24px;bottom:22px;font:700 14px J;opacity:.8">gloova.fr · lien en bio</div></div>'
G2=lambda:[glv2('C','Tes clients réservent seuls. [Même à 23 h.]','Nouveau rendez-vous · 23:04','Pose complète, demain à 10:00','Ta page de réservation, à ton nom.'),glv2('N','Le rappel [part tout seul.]','Rappel envoyé','C\'est demain, mardi à 14:00','Tu n\'as plus à y penser.'),glv2('R','L\'acompte, [avant] le rendez-vous.','Acompte reçu','Soin visage éclat, samedi à 11:00','Dès la formule Pro+.'),glv2('C','[Gratuit] pour commencer.','Ta page de réservation est en ligne','Tes clients réservent depuis ton lien','Sans commission Gloova.')]
def feed6(video=True):
    P=C+'janv27-'; Y=C+'2027/'; cov=R+'images/gloova-reels-couvertures/'; G=G2()
    T=[ph(P+'ongles-couverture.jpg','Tendances · janvier','Les 5 ongles du mois','center'),ph(P+'maq-couverture.jpg','Tendances · janvier','Les 4 maquillages du mois'),ph(P+'coif-couverture.jpg','Tendances · janvier','Les 4 coiffures du mois')]
    Co=[ph(Y+'oct-ongles.jpg','Conseil','Augmenter tes prix sans perdre tes clients','center'),ph(Y+'sept-maq.jpg','Conseil','Dire non à un petit prix, avec le sourire'),ph(Y+'mai-coif.jpg','Conseil','Les jours creux de février : 3 idées','center')]
    M=[duo(P+'ongles-cerise-noire.jpg',P+'ongles-brun-chocolat.jpg','Le match : cerise noire ou brun chocolat ?'),duo(P+'maq-levres-baies.jpg',P+'maq-smoky-fondu.jpg','Le match : lèvres baies ou smoky ?'),duo(P+'coif-butterfly.jpg',P+'coif-bordeaux.jpg','Le match : butterfly cut ou bordeaux ?')]
    Re=[tile(cov+k+'.jpg','Réel') for k in ['p5-r04-soirees','p5-blog-dos','p5-r08-oublient','p5-r05-calcul']]
    if video: t=[T[0],Re[0],G[0], G[1],Re[1],T[1], M[0],Re[2],G[2], G[3],Re[3],T[2]]
    else: t=[T[0],G[0],T[1], G[1],M[0],Co[0], T[2],G[2],M[1], Co[1],G[3],Co[2]]
    return grid('Feed '+('avec' if video else 'sans')+' vidéo, posts Gloova en fond uni','Photos pour les tendances, conseils et matchs. Fond uni + notification pour ce que vend Gloova.',t)
GF=[("Tes rendez-vous récurrents, [posés une fois.]","Rendez-vous récurrent","Tous les 15 jours, mardi à 14:00","Depuis le site gloova.fr."),("Une campagne e-mail [par groupe de clients.]","Campagne envoyée","À tes clients fidèles","Réservé aux abonnés."),("Une place libre ? [Ta story est prête.]","Story « place libre »","9 styles au choix",""),("Tes jours fériés, [dans l'agenda.]","Jour férié","Ton agenda en tient compte",""),("On crée tes prestations [pour toi.]","Tes prestations sont prêtes","Écris à contact@gloova.fr",""),("Un avis, [après le rendez-vous.]","Nouvel avis","Demandé après la visite",""),("Des cartes cadeaux [à ton nom.]","Carte cadeau vendue","À offrir pour un soin",""),("Ta boutique [en click & collect.]","Nouvelle commande","À retirer au salon",""),("Tes clients réservent seuls. [Même le dimanche.]","Nouveau rendez-vous · dimanche","Brushing, mardi à 9:30",""),("Le rappel [part tout seul.]","Rappel envoyé","C'est demain, jeudi à 16:00","")]
GM=[("Ton agenda, [dans ta poche.]","Aujourd'hui","Ta journée est à jour",""),("Fini les rendez-vous [oubliés.]","Rappel envoyé","La veille, automatiquement",""),("Tes prestations, [en ligne.]","Ta page est à jour","Tes prix et tes durées",""),("Réserver, [en trois gestes.]","Nouveau rendez-vous","Brushing, vendredi à 9:30",""),("Ton lien, [dans ta bio.]","Nouveau rendez-vous","Réservé depuis ton lien Instagram",""),("Un acompte [à la réservation.]","Acompte reçu","Dès la formule Pro+",""),("[0 %] de commission Gloova.","Paiement en ligne reçu","Seuls les frais Stripe (1,5 %)",""),("Tes clients, [au même endroit.]","Fiche client","Son historique de rendez-vous",""),("Un jour calme ? [Préviens-les.]","SMS envoyé à tes clients","Une place libre jeudi à 15:00",""),("[Gratuit] pour commencer.","Ta page de réservation est en ligne","Sans commission Gloova","")]
CF=["Saint-Valentin : ton offre en 3 étapes","Vacances d'hiver : prévenir tes clients","Ton premier message à un nouveau client","Retard : ta règle des 10 minutes","Proposer une carte cadeau sans forcer","Tes horaires, visibles partout","Créer une prestation en duo","Répondre à « c'est trop cher »","Bien finir un rendez-vous","Préparer le printemps dès février"]
CM=["Printemps : rafraîchir ta carte","Fête des grands-mères : une idée simple","Mariages : ouvrir tes essais","Ton salon en photo, en 3 plans","Annoncer une nouveauté","Remplir tes lundis","Gérer un client mécontent","Tarif étudiant : oui ou non ?","Pâques : annoncer tes jours fermés","Demander un avis sans gêne"]
def feed7(mk,nom,G,CT,rows,ret=False):
    Y=C+'2027/'; MO=['avr','mai','juin','juil','aout','sept','oct','nov','dec']
    if mk=='mars': MO=MO[::-1]
    pool=[Y+f'{m}-{t}.jpg' for m in MO for t in ('ongles','maq','coif')]
    T=[ph(Y+f'{mk}-ongles.jpg',f'Tendances · {nom}','Les ongles du mois','center'),ph(Y+f'{mk}-maq.jpg',f'Tendances · {nom}','Les maquillages du mois'),ph(Y+f'{mk}-coif.jpg',f'Tendances · {nom}','Les coiffures du mois')]
    typ=list('tmtctmcmccmccmcmccmc'); it=iter(pool); ti=iter(T); ci=iter(CT); P=[]
    for k in typ:
        if k=='t': P.append(next(ti))
        elif k=='c': P.append(ph(next(it),'Conseil',next(ci)))
        else: P.append(duo(next(it),next(it),f'Le match de {nom}'))
    col='CRCNRCRNCR'; seq=[]
    for r in range(rows): seq+=[P[2*r],glv2(col[r],*G[r]),P[2*r+1]]
    if ret=='parts': return P,[glv2(col[r],*G[r]) for r in range(10)]
    if ret: return seq
    return grid(f'{nom.capitalize()} 2027 : maquette prévisionnelle','Même rythme que janvier. Tendances, matchs et photos seront refaits avec les vraies tendances du mois.',list(reversed(seq)))
def findec():
    D=R+'images/gloova-damier/'; cov=R+'images/gloova-reels-couvertures/'; J=R+'images/gloova-janvier-2027/'; T=R+'images/gloova-tendances/'
    jan=[tile(J+'co1-1.jpg','06/01'),tile(J+'g1.jpg','05/01'),tile(T+'maquillage-janvier-1.jpg','04/01'),tile(J+'m1.jpg','03/01'),tile(J+'g0.jpg','02/01'),tile(T+'ongles-janvier-1.jpg','01/01')]
    dec=[tile(D+'q-resolution-2027-R.jpg','31/12'),tile(cov+'p5-r04-soirees.jpg','30/12 · réel'),tile(R+'images/gloova-rappel-nouveau/rappel-1-C.jpg','29/12'),tile(cov+'p5-h02-lapin14h.jpg','28/12 · réel'),tile(D+'c-janvier-N.jpg','27/12'),tile(cov+'p5-r02-lapin.jpg','26/12 · réel'),tile(D+'c-txt-noel-R.jpg','25/12'),tile(cov+'p5-h01-22h.jpg','24/12 · réel'),tile(D+'q-annule-1h-C.jpg','23/12')]
    a=grid('Fin décembre, avec les réels dans la grille','Tel que ce sera début janvier si tu ne retires aucun réel de décembre.',jan+dec)
    b=grid('Fin décembre, réels retirés de la grille','Si tu retires les 4 réels de décembre : la jonction avec janvier.',jan+[d for d in dec if 'réel' not in d])
    return a,b
def feedall():
    import datetime,json,os
    D=R+'images/gloova-damier/'; cov=R+'images/gloova-reels-couvertures/'; Y=C+'2027/'
    def reel(k,lab): 
        f=cov+(k or 'x')+'.jpg'
        return tile(f,lab+' · réel') if k and os.path.exists(f) else f'<div style="width:356px;height:475px;border:3px dashed #c9bfb6;background:#f6f1ec;padding:34px 28px;color:{NOIR}"><div style="font:700 14px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">{lab} · réel</div><div style="margin-top:14px;font:500 32px/1.08 J;letter-spacing:-.04em">Réel à créer</div></div>'
    ev=[tile(D+'q-annule-1h-C.jpg','23/12'),reel('p5-h01-22h','24/12'),tile(D+'c-txt-noel-R.jpg','25/12'),reel('p5-r02-lapin','26/12'),tile(D+'c-janvier-N.jpg','27/12'),reel('p5-h02-lapin14h','28/12'),tile(R+'images/gloova-rappel-nouveau/rappel-1-C.jpg','29/12'),reel('p5-r04-soirees','30/12'),tile(D+'q-resolution-2027-R.jpg','31/12')]
    O=R+'images/gloova-janvier-2027/'; plan=json.load(open(O+'planning.json')); rl={r['date'][8:10]:r['id'] for r in json.load(open(O+'reels.json'))['reels']}
    for e in plan:
        d=e['date'][8:10]; ev.append(tile(R+'images/'+e['image_urls'][0].split('/images/')[1],d+'/01'))
        if d in rl: ev.append(reel(rl[d],d+'/01'))
    rest=iter(['p5-r14-reduc','p5-blog-direnon','p5-r18-adresse','p5-r16-pose-ext','p5-blog-prix','p5-blog-journee'])
    for mk,nom,G,CT,rows,mo,nd in [('fev','février',GF,CF,9,2,28),('mars','mars',GM,CM,10,3,31)]:
        sq=feed7(mk,nom,G,CT,rows,True)
        while len(sq)<nd: sq.append(ph(Y+('dec-maq.jpg' if mo==2 else 'janv-maq.jpg'),'Conseil','À écrire'))
        for d in range(1,nd+1):
            ev.append(sq[d-1])
            if datetime.date(2027,mo,d).weekday() in (1,4,6): ev.append(reel(next(rest,None),f'{d:02d}/{mo:02d}'))
    ev=list(reversed(ev)); n=len(ev); cut=(n//2)//3*3
    return [grid('Le feed avec les réels gardés dans la grille : mars et février','Le plus récent en haut. Photos, tendances et matchs de février-mars provisoires.',ev[:cut]),grid('Suite : février, janvier, fin décembre','Avec les réels dans la grille, le post Gloova ne reste pas au milieu.',ev[cut:])]
def feedfinal():
    import json
    D=R+'images/gloova-damier/'; cov=R+'images/gloova-reels-couvertures/'; Y=C+'2027/'
    ev=[tile(cov+'p5-r12-dimanches.jpg','22/12 · réel'),tile(D+'q-annule-1h-C.jpg','23/12'),tile(cov+'p5-h01-22h.jpg','24/12 · réel'),tile(D+'c-txt-noel-R.jpg','25/12'),tile(cov+'p5-r02-lapin.jpg','26/12 · réel'),tile(D+'c-janvier-N.jpg','27/12'),tile(cov+'p5-h02-lapin14h.jpg','28/12 · réel'),tile(R+'images/gloova-rappel-nouveau/rappel-1-C.jpg','29/12'),tile(D+'q-resolution-2027-R.jpg','31/12')]
    plan=json.load(open(R+'images/gloova-janvier-2027/planning.json'))
    for e in plan: ev.append(tile(R+'images/'+e['image_urls'][0].split('/images/')[1],e['date'][8:10]+'/01'))
    i=31
    for mk,nom,G,CT,nd in [('fev','février',GF,CF,28),('mars','mars',GM,CM,31)]:
        P,GT=feed7(mk,nom,G,CT,10,'parts'); P=P+[ph(Y+'janv-maq.jpg','Conseil','À écrire')]*3; pi=iter(P); gi=iter(GT+GT)
        for d in range(nd):
            ev.append(next(gi) if i%3==1 else next(pi)); i+=1
    ev=list(reversed(ev)); cut=(len(ev)//2)//3*3
    return [grid('Le feed de mars et février, sans réel dans la grille','Le plus récent en haut. Février et mars : maquette (tendances, matchs et photos provisoires).',ev[:cut]),grid('Suite : février, janvier, fin décembre','Janvier est programmé. Les réels de décembre déjà publiés restent tant que tu ne les retires pas.',ev[cut:])]
def feeddamier():
    import json
    D=R+'images/gloova-damier/'; Y=C+'2027/'
    ev=[tile(D+'q-annule-1h-C.jpg','23/12'),tile(D+'c-txt-noel-R.jpg','25/12'),tile(D+'c-janvier-N.jpg','27/12'),tile(R+'images/gloova-rappel-nouveau/rappel-1-C.jpg','29/12'),tile(R+'images/gloova-janvier-2027/co3-1.jpg','30/12'),tile(D+'q-resolution-2027-R.jpg','31/12')]
    plan=json.load(open(R+'images/gloova-janvier-2027/planning.json'))
    for e in plan: ev.append(tile(R+'images/'+e['image_urls'][0].split('/images/')[1],e['date'][8:10]+'/01'))
    i=31; mid=0
    for mk,nom,G,CT,nd in [('fev','février',GF,CF,28),('mars','mars',GM,CM,31)]:
        P,_=feed7(mk,nom,G,CT,10,'parts'); pi=iter(P+P); gi=iter(G+G)
        for d in range(nd):
            if i%2==0: ev.append(next(pi))
            else:
                if i%3==1: k='CRN'[mid%3]; mid+=1
                else: k='C'
                ev.append(glv2(k,*next(gi)))
            i+=1
    ev=list(reversed(ev)); cut=(len(ev)//2)//3*3
    return [grid('Le feed en damier : mars et février','Le plus récent en haut. Février et mars : maquette (tendances, matchs et photos provisoires).',ev[:cut]),grid('Suite : février, janvier, fin décembre','Janvier et fin décembre sont programmés ainsi.',ev[cut:])]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':800})
        import sys
        for n,h in [x for x in [('feed-janvier-avec-tendances',feed1()),('feed-factice-direction',feed2()),('feed-factice-avec-reels',feed3(True)),('feed-factice-sans-reels',feed3(False)),('feed-janvier-nouvelle-proposition',feed4()),('fin-decembre-avec-reels',findec()[0]),('fin-decembre-sans-reels',findec()[1]),('fevrier-2027-maquette',feed7('fev','février',GF,CF,9)),('mars-2027-maquette',feed7('mars','mars',GM,CM,10)),('feed-damier-1-mars-fevrier',feeddamier()[0]),('feed-damier-2-janvier-decembre',feeddamier()[1]),('feed-propose-avec-video',feed5(True)),('feed-propose-sans-video',feed5(False)),('feed-gloova-fond-uni-avec-video',feed6(True)),('feed-gloova-fond-uni-sans-video',feed6(False))] if len(sys.argv)<2 or x[0].startswith(sys.argv[1])]:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/mnt/user-data/outputs/{n}.jpg',type='jpeg',quality=85,full_page=True)
        await b.close()
asyncio.run(main())
