"""Posts Gloova au style du nouveau site + audit du 12/12 (problème → démo → bénéfice → appel à l'action)."""
import asyncio, io, qrcode
src=open('/home/claude/visuels-jbkt/outil/gloova_style_c.py').read()
exec(src[:src.index('# 1. Accueil')])
from playwright.async_api import async_playwright
O='/home/claude/visuels-jbkt/images/gloova-plan-c'; os.makedirs(O,exist_ok=True)
def etiquette(t,bg=ROSEP,c=FRAMB): return f'<span style="display:inline-block;padding:8px 18px;border-radius:999px;background:{bg};color:{c};font:700 19px J;letter-spacing:.08em;text-transform:uppercase">{t}</span>'
CTA=f'<div style="position:absolute;left:80px;bottom:70px">{pill("Essai gratuit sur gloova.fr")}</div>'
def FIC(t="Écran de l'app, données fictives"): return f'<div style="position:absolute;right:60px;bottom:40px">{fictif(t)}</div>'
def post(eyebrow,titre_html,gauche,droite,fic="Écran de l'app, données fictives",sz=84):
    return page(f"""<div style="position:absolute;left:80px;right:80px;top:170px">{sur(eyebrow)}{titre(titre_html,sz)}</div>
<div style="position:absolute;left:80px;top:520px;width:470px;display:flex;flex-direction:column;gap:18px">{gauche}</div>
<div style="position:absolute;left:630px;top:450px">{droite}</div>{CTA}{FIC(fic)}""")
sol=lambda t: f'<div>{etiquette("La solution")}</div><div style="font:700 34px/1.25 J;color:{NOIR};letter-spacing:-.02em">{t}</div>'
txt=lambda t: f'<div style="font:500 26px/1.45 J;color:{GRIS2}">{t}</div>'
carte=lambda inner,bg='#fff',bd=True: f'<div style="padding:24px 28px;border-radius:22px;background:{bg};{"border:1px solid "+TRAIT if bd else ""}">{inner}</div>'
T=lambda e: tel(ecran(e),320)
# Nouveau look : 3 téléphones
LOOK=page(f"""<div style="position:absolute;left:80px;right:80px;top:170px">{sur("Nouveau")}{titre(f"Ton app Gloova fait {hl('peau neuve')}.",90)}
<p style="margin-top:24px;font:500 28px/1.5 J;color:{GRIS2}">Ta journée en un coup d'œil, ton agenda plus clair, et l'app à ta couleur. Mets-la à jour sur ton iPhone ou ton iPad.</p></div>
<div style="position:absolute;left:0;right:0;top:560px;display:flex;justify-content:center;gap:26px">
{''.join(f'<div style="transform:translateY({0 if i==1 else 46}px)">{tel(ecran(e),270)}</div>' for i,e in enumerate(['04-agenda-jour','02-accueil','07-rendez-vous']))}</div>
{FIC()}""")
# p3 forfaits
ronds=''.join(f'<span style="width:44px;height:44px;border-radius:50%;{"background:"+NOIR if i<2 else "border:2px solid "+TRAIT};display:inline-flex;align-items:center;justify-content:center;color:#fff;font:700 20px J">{"✓" if i<2 else ""}</span>' for i in range(5))
forfait=(f'<div style="width:360px;padding:34px 30px;border-radius:30px;background:#fff;box-shadow:0 30px 60px rgba(29,31,32,.12)">'
 f'<div style="font:700 19px J;letter-spacing:.12em;color:{FRAMB}">FORFAIT</div><div style="margin-top:10px;font:800 40px/1.05 J;letter-spacing:-.03em;color:{NOIR}">5 soins visage</div>'
 f'<div style="margin-top:24px;display:flex;gap:10px">{ronds}</div><div style="margin-top:20px;font:600 24px J;color:{NOIR}">Séance 2/5 terminée</div>'
 f'<div style="margin-top:6px;font:500 20px J;color:{GRIS2}">Décomptée automatiquement</div></div>')
P3=post("Le problème",f"Tu comptes encore tes cures sur un&nbsp;{hl('carnet')}&nbsp;?",
 carte(f'<div style="font:600 26px/1.4 J;color:{NOIR}">« Il me reste combien de séances, déjà ? »</div>')+sol("Tu vends le forfait, les séances se décomptent toutes seules.")+txt("À chaque rendez-vous terminé. Toi comme ta cliente, vous savez où vous en êtes."),
 f'<div style="margin-top:80px">{forfait}</div>',"Exemple fictif")
# p4 bons cadeaux
P4=post("Le problème",f"« Il est encore valable, mon {hl('bon')}&nbsp;? »",
 sol("Tes bons cadeaux se vendent en ligne, avec la validité que tu choisis.")+txt("De 3 mois à 3 ans. Même à la dernière minute avant Noël, et sans commission."),T('24-cadeaux'))
# p5 liens de paiement
img=qrcode.make('https://gloova.fr'); b=io.BytesIO(); img.save(b,format='PNG'); QR='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
lien=(f'<div style="width:360px;padding:30px;border-radius:30px;background:#fff;box-shadow:0 30px 60px rgba(29,31,32,.12)">'
 f'<div style="display:flex;justify-content:flex-end"><div style="max-width:300px;padding:16px 20px;border-radius:22px;background:{NOIR};color:#fff;font:500 22px/1.35 J">Voici le lien pour ton acompte 💳<div style="margin-top:8px;font:600 19px J;color:{ROSEV}">Payer 20,00 €</div></div></div>'
 f'<div style="margin-top:26px;display:flex;align-items:center;gap:20px"><img src="{QR}" style="width:130px;height:130px;border-radius:12px"><div style="font:600 22px/1.35 J;color:{NOIR}">Ou un QR code à scanner au salon</div></div></div>')
P5=post("Le problème",f"Encore un acompte réclamé par&nbsp;{hl('message')}&nbsp;?",
 sol("Tu crées un lien de paiement, ta cliente paie par carte.")+txt("Pour n'importe quel montant. L'argent arrive sur ton compte, sans commission."),
 f'<div style="margin-top:80px">{lien}</div>',"Exemple fictif")
# p6 heures creuses
cr=lambda h,p,on: f'<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 22px;border-radius:18px;background:{"#fff" if on else "#EFEAE6"};{"border:1px solid "+TRAIT if on else ""}"><span style="font:600 24px J;color:{NOIR if on else GRIS2}">{h}</span>{etiquette(p,"#E3F1E8","#22744A") if p else ""}</div>'
agenda=(f'<div style="width:360px;padding:28px;border-radius:30px;background:#fff;box-shadow:0 30px 60px rgba(29,31,32,.12);display:flex;flex-direction:column;gap:10px">'
 f'<div style="font:800 30px J;color:{NOIR};margin-bottom:6px">Mardi matin</div>'+cr("9:00","-15 %",True)+cr("10:00","-15 %",True)+cr("11:00","-15 %",True)+f'<div style="margin-top:6px;font:500 19px J;color:{GRIS2}">La réduction s\'affiche sur le créneau.</div></div>')
P6=post("Le problème",f"Ton mardi matin est encore&nbsp;{hl('vide')}&nbsp;?",
 sol("Mets un petit prix sur tes créneaux calmes ou de dernière minute.")+txt("Par exemple -15 % le mardi matin. Tu l'actives seulement si tu veux."),
 f'<div style="margin-top:80px">{agenda}</div>',"Exemple fictif")
# p7 paperasse
P7=post("Le problème",f"Fin du mois : tu recopies tes recettes pour ton&nbsp;{hl('comptable')}&nbsp;?",
 sol("Tes recettes du mois dans un fichier Excel, en un clic.")+txt("Et tous tes rendez-vous dans le calendrier de ton téléphone, mis à jour tout seuls."),T("17-finances"),sz=70)
# p8 kit
KIT=b64(B+'/kit-moka-cartes.jpg')
P8=page(f"""<div style="position:absolute;left:80px;right:80px;top:170px">{sur("Le problème")}{titre(f"Tu passes ta soirée à faire tes&nbsp;{hl('stories')}&nbsp;?",84)}
<p style="margin-top:24px;font:500 28px/1.5 J;color:{GRIS2}">Gloova crée tes visuels à tes couleurs, avec tes polices et tes photos. Tes créneaux dispo se remplissent tout seuls.</p></div>
<div style="position:absolute;left:80px;right:80px;top:560px;border-radius:24px;overflow:hidden"><img src="{KIT}" style="display:block;width:100%"></div>
{CTA}{FIC("Exemples de visuels")}""")
# Carrousel récap (10 slides)
def slide(n,prob,solution,bg=FOND):
    return page(f"""<div style="position:absolute;right:80px;top:80px;font:600 26px J;color:{GRIS2}">{n}/10</div>
<div style="position:absolute;left:80px;right:80px;top:230px">{sur("Le problème")}<h1 style="margin-top:22px;font:500 80px/1.02 J;letter-spacing:-.04em;color:{NOIR}">{prob}</h1></div>
<div style="position:absolute;left:80px;right:80px;top:720px;padding:40px 44px;border-radius:30px;background:#fff;border:1px solid {TRAIT}">
<div>{etiquette("Avec Gloova")}</div><div style="margin-top:18px;font:700 40px/1.25 J;letter-spacing:-.02em;color:{NOIR}">{solution}</div></div>
<div style="position:absolute;left:80px;bottom:80px;font:600 26px J;color:{GRIS2}">Glisse →</div>""")
CAR=[page(f"""<div style="position:absolute;left:80px;right:80px;top:230px">{sur("Récap")}{titre(f"8 galères que Gloova règle {hl('pour toi')}.",104)}
<p style="margin-top:34px;font:500 32px/1.5 J;color:{GRIS2}">Enregistre ce post, tu en auras besoin.</p></div>
<div style="position:absolute;left:80px;bottom:80px">{pill("Glisse")}</div>""")]
items=[("Tu paies une commission sur tes rendez-vous&nbsp;?","0 % de commission, même sur les paiements en ligne."),
("Tes produits dorment sur l'étagère&nbsp;?","Ta boutique en click &amp; collect (Pro+ et Ultra)."),
("Tu comptes tes cures sur un carnet&nbsp;?","Les séances se décomptent toutes seules."),
("« Il est encore valable, mon bon&nbsp;? »","Bons cadeaux en ligne, validité de 3 mois à 3 ans."),
("Un acompte réclamé par message&nbsp;?","Un lien ou un QR code de paiement."),
("Ton mardi matin est vide&nbsp;?","Prix heures creuses et dernière minute."),
("Tu recopies tes recettes pour le comptable&nbsp;?","Export Excel en un clic, rendez-vous dans ton téléphone."),
("Ta soirée passe dans tes stories&nbsp;?","Le kit réseaux sociaux à tes couleurs.")]
CAR+= [slide(i+2,p,s) for i,(p,s) in enumerate(items)]
CAR.append(page(f"""<div style="position:absolute;right:80px;top:80px;font:600 26px J;color:{GRIS2}">10/10</div>
<div style="position:absolute;left:80px;right:80px;top:230px">{sur("Essai gratuit")}{titre(f"Teste tout ça {hl('gratuitement')}.",100)}
<p style="margin-top:30px;font:500 32px/1.5 J;color:{GRIS2}">Sans carte bancaire et sans engagement. On peut même préparer ton compte à ta place.</p>
<div style="margin-top:40px;display:flex;gap:16px">{''.join(f'<div style="flex:1;padding:26px;border-radius:22px;background:#fff;border:1px solid {TRAIT}"><div style="font:600 24px J;color:{GRIS2}">{a}</div><div style="margin-top:6px;font:800 38px J;color:{NOIR}">{b}</div></div>' for a,b in [("Pro","9,99 €"),("Pro+","13,99 €"),("Ultra","15,99 €")])}</div>
<p style="margin-top:16px;font:500 22px J;color:{GRIS2}">TTC par mois. Formule Gratuit pour commencer.</p></div>
{CTA}"""))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        L=[('look',LOOK),('n-p3',P3),('n-p4',P4),('n-p5',P5),('n-p6',P6),('n-p7',P7),('n-p8',P8)]+[(f'c{i+1}',h) for i,h in enumerate(CAR)]
        for n,h in L:
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{O}/{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
