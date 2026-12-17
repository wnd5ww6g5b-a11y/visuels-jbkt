"""Nouveautés Gloova du 17/12/2026 (liste de Karim) : 6 posts de grille (couleur selon la case), 3 stories « bientôt ».
Textes neutres (clients, pros). Illustrations = données fictives. Rien de « bientôt » présenté comme disponible."""
import asyncio, os, json, sys
src=open('/home/claude/visuels-jbkt/outil/gloova_50.py').read()
exec(src.split('# ---------- contenus ----------')[0])
O='/home/claude/visuels-jbkt/images/gloova-nouveautes-1712'; os.makedirs(O,exist_ok=True)
ILL="Illustration, données fictives"
def carte(inner,w=820,bg='#fff'):
    return f'<div style="width:{w}px;background:{bg};border-radius:44px;padding:44px 48px;box-shadow:0 30px 80px rgba(29,31,32,.16);color:{NOIR}">{inner}</div>'
def lab(t): return f'<div style="font:700 26px J;letter-spacing:.14em;text-transform:uppercase;color:{FRAMB}">{t}</div>'
def ligne(a,b,bold=False): return f'<div style="display:flex;justify-content:space-between;padding:16px 0;border-top:1px solid {TRAIT};font:{700 if bold else 500} 34px J"><span>{a}</span><span>{b}</span></div>'
def btn(t,dark=True): return f'<div style="margin-top:28px;padding:24px;border-radius:999px;background:{NOIR if dark else FOND};color:{"#fff" if dark else NOIR};text-align:center;font:700 32px J">{t}</div>'
# ---- illustrations ----
def adresse():
    return carte(f'{lab("Réservation à domicile")}<div style="margin-top:16px;font:600 44px/1.2 J">Où se passe le rendez-vous ?</div>'
      f'<div style="margin-top:24px;padding:24px 28px;border-radius:24px;border:2px solid {TRAIT};font:500 34px J">📍 12 rue des Lilas, 67300 Schiltigheim</div>'
      +ligne('Frais de déplacement','4,00 €')+ligne('Pose semi-permanent','35,00 €')+ligne('Total','39,00 €',True))
def frais():
    return carte(f'{lab("Tes frais de déplacement")}'+ligne('Tarif','0,50 € / km')+ligne('Km offerts','5 km')+ligne('Rayon maximum','20 km')+ligne('Prestation minimum','30 €')
      +f'<div style="margin-top:22px;font:500 28px J;color:{GRIS2}">Exemple de réglages. C\'est toi qui choisis.</div>')
def tournee():
    li=''.join(f'<div style="display:flex;gap:22px;align-items:center;padding:20px 0;border-top:1px solid {TRAIT}"><div style="width:62px;height:62px;border-radius:50%;background:{NOIR if i==0 else FOND};color:{"#fff" if i==0 else NOIR};display:flex;align-items:center;justify-content:center;font:800 28px J">{i+1}</div><div style="flex:1"><div style="font:700 34px J">{h} · {n}</div><div style="font:500 28px J;color:{GRIS2}">{v}</div></div></div>' for i,(h,n,v) in enumerate([('9:30','Léa M.','Schiltigheim'),('11:00','Thomas R.','Bischheim'),('14:30','Sarah K.','Hoenheim')]))
    return carte(f'{lab("Ma tournée · aujourd’hui")}{li}<div style="margin-top:24px;display:flex;gap:12px">'+''.join(f'<div style="flex:1;padding:18px 0;border-radius:999px;background:{FOND};text-align:center;font:700 26px J">{x}</div>' for x in ['Waze','Google Maps','Plans'])+f'</div>{btn("Je suis en route 🚗")}')
def mail_campagne():
    return carte(f'<div style="display:flex;gap:20px;align-items:center"><div style="width:84px;height:84px;border-radius:22px;background:{NOIR};display:flex;align-items:center;justify-content:center"><img src="{FB}" style="height:46px"></div><div><div style="font:700 34px J">Institut Belle &amp; Zen</div><div style="font:500 28px J;color:{GRIS2}">à : tes clients</div></div></div>'
      f'<div style="margin-top:30px;font:600 52px/1.15 J">Nouveau : le soin éclat d\'hiver ❄️</div><div style="margin-top:16px;font:500 34px/1.4 J;color:{GRIS2}">Disponible tout le mois de janvier. Réservez votre créneau en ligne.</div>{btn("Réserver")}'
      f'<div style="margin-top:20px;text-align:center;font:500 24px J;color:{GRIS2}">Se désinscrire</div>')
def excel():
    rows=[('N° pièce','Date','Moyen','Montant'),('R-0142','02/12','Carte','45,00 €'),('R-0143','02/12','Espèces','30,00 €'),('R-0144','03/12','En ligne','60,00 €'),('D-0031','04/12','Dépense','-24,90 €')]
    t=''.join('<div style="display:grid;grid-template-columns:1.2fr 1fr 1.1fr 1.2fr;padding:14px 0;border-top:1px solid #DDE7DF;font:'+('700' if i==0 else '500')+' 28px J">'+''.join(f'<span>{c}</span>' for c in r)+'</div>' for i,r in enumerate(rows))
    return carte(f'<div style="display:flex;align-items:center;gap:16px"><div style="width:64px;height:64px;border-radius:14px;background:#1F7A4A;color:#fff;display:flex;align-items:center;justify-content:center;font:800 30px J">X</div><div style="font:700 34px J">recettes-decembre.xlsx</div></div><div style="margin-top:24px">{t}</div>'
      f'<div style="margin-top:20px;padding:18px 24px;border-radius:18px;background:{FOND};font:600 28px J">Récap : Carte · Espèces · En ligne · Bons cadeaux</div>')
def avant_apres():
    return carte(f'{lab("Envoyé automatiquement")}<div style="margin-top:16px;font:700 40px J">Avant votre extension de cils</div><div style="margin-top:12px;font:500 32px/1.4 J;color:{GRIS2}">Venez sans maquillage sur les yeux, et évitez le café juste avant 🙏</div>'
      f'<div style="margin-top:28px;border-top:1px solid {TRAIT};padding-top:24px;font:700 40px J">Après votre soin</div><div style="margin-top:12px;font:500 32px/1.4 J;color:{GRIS2}">Pas d\'eau ni de vapeur pendant 24 h. À bientôt !</div>')
def liste_attente():
    return carte(f'{lab("Page de réservation")}<div style="margin-top:16px;font:600 44px/1.2 J">Samedi 20 décembre</div><div style="margin-top:20px;padding:24px;border-radius:22px;background:{FOND};text-align:center;font:600 32px J;color:{GRIS2}">Complet ce jour-là</div>{btn("🔔 Me prévenir si une place se libère")}')
def commission():
    return carte(f'{lab("Acompte en ligne · exemple")}'+ligne('Acompte payé par le client','20,00 €')+ligne('Commission Gloova','0,00 €',True)+ligne('Frais Stripe','selon Stripe')
      +f'<div style="margin-top:22px;font:500 28px J;color:{GRIS2}">L\'argent arrive sur ton compte Stripe.</div>')
def appel():
    return f'<div style="width:760px;padding:60px 50px;border-radius:60px;background:#1F2123;color:#fff;text-align:center;box-shadow:0 40px 90px rgba(0,0,0,.35)"><div style="font:500 30px J;opacity:.6">appel mobile…</div><div style="margin-top:20px;font:600 64px J">Léa Martin</div><div style="margin-top:12px;font:600 32px J;color:{ROSEV}">Gloova · RDV jeu. 10:00</div><div style="margin-top:60px;display:flex;justify-content:space-around"><div style="width:120px;height:120px;border-radius:50%;background:#E5484D"></div><div style="width:120px;height:120px;border-radius:50%;background:#30A46C"></div></div></div>'
def tap():
    return carte(f'{lab("Bientôt")}<div style="margin-top:16px;font:600 48px/1.2 J">Encaisser avec ton iPhone</div><div style="margin-top:18px;font:500 32px/1.4 J;color:{GRIS2}">Carte bancaire, Apple Pay ou Google Pay posés sur l\'iPhone. Sans terminal à acheter.</div><div style="margin-top:24px;font:600 28px J;color:{FRAMB}">En attente de la validation d\'Apple</div>')
def whatsapp():
    return carte(f'{lab("Bientôt")}<div style="margin-top:16px;font:600 48px/1.2 J">Les rappels par WhatsApp</div><div style="margin-top:18px;font:500 32px/1.4 J;color:{GRIS2}">À moitié prix des SMS.</div>')
def illu(bg,sur_,t,p,ill,top=640,note=ILL):
    dk=bg=='N'
    return base(bg,f"""<div style="position:absolute;left:80px;right:80px;top:170px">{surx(sur_,dk)}{tit(t,dk,80)}{para(p,dk)}</div>
<div style="position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;align-items:center;gap:26px">{ill}</div>{fic(note,dk)}""")
def s_ill(bg,n,tot,t,p,ill='',top=600):
    dk=bg=='N'
    num=f'<div style="position:absolute;right:80px;top:78px;font:700 26px J;color:{ROSEV if dk else FRAMB}">{n}/{tot}</div>'
    if not ill: return c_slide(bg,n,tot,t,p)
    return base(bg,f"""{num}<div style="position:absolute;left:80px;right:80px;top:170px"><div style="font:500 80px/1.03 J;letter-spacing:-.045em">{H(t,dk)}</div>{para(p,dk,30)}</div>
<div style="position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;align-items:center;gap:26px">{ill}</div>{fic(ILL,dk)}""")
# ---- les 6 posts : fonction (couleur) -> pages ----
P={
 'car-domicile':dict(fmt='carousel',pages=lambda b:[c_cover(b,"Nouveau : à domicile","Tu travailles [à domicile]&nbsp;?","Gloova s'occupe de l'adresse, du trajet et des frais. Glisse 👉"),
     s_ill(b,1,5,"Le client réserve [avec son adresse].","Les frais de déplacement s'ajoutent tout seuls au total.",adresse()),
     s_ill(b,2,5,"Le [temps de route] est compté.","Les créneaux proposés tiennent compte du trajet entre deux rendez-vous."),
     s_ill(b,3,5,"Tes frais, [tes règles].","Fixes ou au kilomètre, avec des km offerts, un rayon maximum et un minimum de prestation.",frais()),
     s_ill(b,4,5,"« Ma tournée » : ta journée [dans l'ordre].","Waze, Google Maps ou Plans en un geste, et le bouton « Je suis en route ».",tournee(),top=560),
     s_ill(b,5,5,"Ton adresse reste [privée].","Mode « 100 % à domicile » : ton adresse n'est jamais affichée. Inclus dans toutes les formules, même Gratuit."),c_end(b)]),
 'commission':dict(fmt='image',page=lambda b:illu(b,"Paiement en ligne","[Aucune commission] Gloova sur tes paiements en ligne.","Acompte ou paiement complet : seuls les frais Stripe s'appliquent. L'argent arrive sur ton compte.",commission(),top=700)),
 'car-campagne':dict(fmt='carousel',pages=lambda b:[illu(b,"Nouveau","Une offre ? [Préviens tes clients] par e-mail.","Au nom de ton salon, avec un bouton « Réserver ».",mail_campagne(),top=600),
     s_ill(b,1,3,"Tu écris, tu [t'envoies un essai].","Tu vois l'e-mail exactement comme tes clients avant d'envoyer."),
     s_ill(b,2,3,"Tes clients [réservent] en un clic.","Le bouton « Réserver » ouvre ta page de réservation."),
     s_ill(b,3,3,"Des e-mails [inclus] chaque mois.","Et désinscription en un clic pour ceux qui ne veulent plus en recevoir. Détails sur gloova.fr/pricing."),c_end(b)]),
 'export':dict(fmt='image',page=lambda b:illu(b,"Comptabilité","Ton comptable va [t'adorer].","Recettes et dépenses en fichiers Excel, avec numéro de pièce et récap par moyen de paiement. À envoyer tel quel.",excel(),top=660)),
 'avant-apres':dict(fmt='image',page=lambda b:illu(b,"Nouveau","Les conseils avant et après, [envoyés tout seuls].","Un message par prestation : tu l'écris une fois, Gloova l'envoie à chaque client.",avant_apres(),top=640)),
 'liste-attente':dict(fmt='image',page=lambda b:illu(b,"Page de réservation","Complet ? Le client demande [à être prévenu].","« Me prévenir si une place se libère » : une annulation, et ta place se remplit.",liste_attente(),top=700)),
}
CAP={
 'car-domicile':("Esthéticienne, coiffeur, prothésiste ongulaire à domicile : Gloova gère maintenant tes rendez-vous à domicile 🚗",
   "Le client réserve avec son adresse, les créneaux tiennent compte du temps de route, et tes frais de déplacement s'ajoutent tout seuls (fixes ou au km, avec km offerts, rayon maximum et minimum de prestation).\n\nChaque matin, « Ma tournée » te donne tes rendez-vous dans l'ordre, avec Waze, Google Maps ou Plans. Et en mode « 100 % à domicile », ton adresse n'est jamais affichée.\n\nInclus dans toutes les formules, même Gratuit.",
   "Tu travailles à domicile, en salon, ou les deux ?","#estheticienneadomicile #coiffeuseadomicile #prothesisteongulaire #reservationenligne #gloova"),
 'commission':("Acompte en ligne pour pros de la beauté : aucune commission Gloova 💳",
   "Acompte ou paiement complet en ligne : Gloova ne prend rien. Seuls les frais Stripe s'appliquent, et l'argent arrive directement sur ton compte Stripe.\n\nDisponible avec Pro+ et Ultra.",
   "Tu demandes un acompte à tes clients, toi ?","#estheticienne #institutdebeaute #acompte #noshow #gloova"),
 'car-campagne':("Campagne e-mail pour salon de beauté : préviens tes clients de tes offres et nouveautés ✉️",
   "Tu écris ton message, tu t'envoies un essai, puis tu l'envoies à tes clients, au nom de ton salon, avec un bouton « Réserver ».\n\nDes e-mails sont inclus chaque mois (détails sur gloova.fr/pricing), et désinscription en un clic.",
   "Tu préviens tes clients comment, aujourd'hui, quand tu as une offre ?","#institutdebeaute #salondecoiffure #barbier #fidelisation #gloova"),
 'export':("Comptabilité pour esthéticienne et coiffeur : un export prêt pour ton comptable 📊",
   "Recettes et dépenses en fichiers Excel, avec numéro de pièce et récapitulatif par moyen de paiement. Tu l'envoies tel quel à ton comptable.",
   "La compta, c'est ta tâche préférée ou la pire du mois ?","#autoentrepreneuse #estheticienneindependante #gestioninstitut #agendaenligne #gloova"),
 'avant-apres':("Conseils avant et après un soin : envoyés automatiquement à tes clients 💬",
   "Pour chaque prestation, tu écris une fois tes conseils (comment se préparer, quoi éviter après). Gloova les envoie à chaque client, au bon moment.",
   "Quel conseil tu répètes le plus souvent à tes clients ?","#techniciennedecils #extensionsdecils #onglerie #reservationenligne #gloova"),
 'liste-attente':("Liste d'attente en ligne : « Me prévenir si une place se libère » 🔔",
   "Ta journée est complète ? Sur ta page de réservation, le client demande à être prévenu. Une annulation, et la place peut se remplir.",
   "Ça t'arrive souvent d'être complète d'avance ?","#coiffeuseindependante #salondecoiffure #remplirsonagenda #agendaenligne #gloova"),
}
FIN="👉 Gratuit pour commencer, 14 jours de Pro offerts sans carte bancaire. Lien en bio : gloova.fr"
FB_FIN="👉 Gratuit pour commencer, 14 jours de Pro offerts sans carte bancaire. Tout est sur gloova.fr"
def caption(k,fb=False):
    a,b,q,h=CAP[k]; return f"{a}\n\n{b}\n\n{FB_FIN if fb else FIN}\n\n{q}"
def story(bg,sur_,t,p,ill):
    dk=bg=='N'; c='#fff' if dk else NOIR
    return f"""<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:{COL[bg]};font-family:J;color:{c}}}</style></head><body>
<div style="position:absolute;left:90px;top:230px;display:flex;align-items:center;gap:14px"><img src="{FB if dk else FN}" style="height:52px"><span style="font:800 40px J;letter-spacing:-.03em">Gloova</span></div>
<div style="position:absolute;left:90px;right:90px;top:400px">{surx(sur_,dk)}<div style="margin-top:24px;font:500 104px/1.0 J;letter-spacing:-.05em">{H(t,dk)}</div>{para(p,dk,38)}</div>
<div style="position:absolute;left:0;right:0;top:1040px;display:flex;justify-content:center">{ill}</div>
<div style="position:absolute;left:90px;bottom:300px;font:600 26px J;color:{"rgba(255,255,255,.6)" if dk else GRIS2}">{ILL} · gloova.fr</div></body></html>"""
STORIES={
 'st-bientot-appel':story('N',"Bientôt dans l'app iPhone","Il appelle ? Tu sais [qui c'est].","Son nom et son prochain rendez-vous s'affichent, même s'il n'est pas dans tes contacts.",appel()),
 'st-bientot-tap':story('R',"Bientôt","Encaisser [avec ton iPhone].","Idéal à domicile. On attend la validation d'Apple.",tap()),
 'st-bientot-whatsapp':story('C',"Bientôt","Les rappels [par WhatsApp].","À moitié prix des SMS.",whatsapp()),
}
async def main(colors):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for k,col in colors.items():
            e=P[k]; pages=[e['page'](col)] if e['fmt']=='image' else e['pages'](col)
            for i,h in enumerate(pages):
                await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
                await pg.screenshot(path=f"{O}/{k}{'' if e['fmt']=='image' else '-'+str(i+1)}.jpg",type='jpeg',quality=92)
        await pg.set_viewport_size({'width':1080,'height':1920})
        for n,h in STORIES.items():
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
if __name__=='__main__':
    asyncio.run(main(json.loads(sys.argv[1])))
