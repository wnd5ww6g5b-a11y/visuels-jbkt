"""TikTok Gloova, style natif : texte sur photo, POV, humour métier. Pas de logo, pas de bouton. Sans visage filmé, sans voix."""
import asyncio, base64, os, json, subprocess, wave, numpy as np
from playwright.async_api import async_playwright
R='/home/claude/visuels-jbkt'; A=R+'/outil/assets'; PH=R+'/banque/photos-unsplash/'; I=R+'/banque/ecrans-app-F/1-iphone/'
O=R+'/tiktok/natif'; os.makedirs(O,exist_ok=True)
def b64(p):
    m='image/png' if p.endswith('png') else ('font/woff2' if p.endswith('woff2') else 'image/jpeg')
    return f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2')})}}" for w in (500,700,800))
def ph(n): return PH+('tt/' if '/' not in n and os.path.exists(PH+'tt/'+n) else '')+n
def card(bg,lines,pos='mid',dim=.35,blur=0,screen=None,note=''):
    """lines: liste de (texte, style) ; style 'box' (fond blanc), 'w' (blanc), 'big', 'small'"""
    css={'box':'display:inline;background:#fff;color:#111;padding:.08em .28em;border-radius:.18em;box-decoration-break:clone;-webkit-box-decoration-break:clone;font:800 64px/1.42 J',
         'w':'color:#fff;font:800 62px/1.2 J;text-shadow:0 3px 18px rgba(0,0,0,.55)',
         'big':'color:#fff;font:800 92px/1.08 J;letter-spacing:-.02em;text-shadow:0 3px 22px rgba(0,0,0,.6)',
         'small':'color:#fff;font:600 40px/1.35 J;text-shadow:0 2px 12px rgba(0,0,0,.6)',
         'raw':'','pink':'display:inline;background:#F4B6C2;color:#1D1F20;padding:.08em .28em;border-radius:.18em;box-decoration-break:clone;-webkit-box-decoration-break:clone;font:800 64px/1.42 J'}
    top={'top':'300px','mid':'50%','low':'1150px'}[pos]
    tr='translateY(-50%)' if pos=='mid' else 'none'
    body=''.join((t if s=='raw' else f'<div style="margin:18px 0;text-align:center"><span style="{css[s]}">{t}</span></div>') for t,s in lines)
    bgimg=f'<img src="{b64(bg)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:brightness({1-dim}) blur({blur}px);transform:scale({1.06 if blur else 1})">' if bg else ''
    scr=f'<img src="{b64(screen)}" style="position:absolute;left:90px;top:620px;width:900px;border-radius:48px;box-shadow:0 30px 80px rgba(0,0,0,.5)">' if screen else ''
    nt=f'<div style="position:absolute;left:0;right:0;top:540px;text-align:center;color:rgba(255,255,255,.6);font:500 26px J">{note}</div>' if note else ''
    return f'<html><head><style>{FONT}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#1D1F20;font-family:J}}</style></head><body>{bgimg}{scr}<div style="position:absolute;left:80px;right:80px;top:{top};transform:{tr}">{body}</div>{nt}</body></html>'
FW=b64(A+'/logos/gloova-fleur-blanche.png')
LOGO=f'<div style="display:flex;justify-content:center;align-items:center;gap:26px;margin:10px 0"><img src="{FW}" style="height:132px"><span style="font:800 128px J;letter-spacing:-.04em;color:#fff">Gloova</span></div>'
FIN=lambda bg: card(bg,[("L'app qu'on utilise :",'small'),(LOGO,'raw'),("lien en bio 👆",'pink')],dim=.6,blur=14)
# ---------- VIDÉOS ----------
VIDEOS={
 'pov-23h':[card(ph('lit-nuit.jpg'),[("POV : il est 23 h 47",'box')],dim=.2),
            card(ph('lit-nuit.jpg'),[("« Coucou 😊 t'aurais une place demain 8 h ? 🙏 »",'box')],dim=.3),
            card(ph('lit-nuit.jpg'),[("toi qui fais semblant de dormir",'w')],dim=.35),
            card(ph('lit-nuit.jpg'),[("alors que ta page de réservation pourrait répondre à ta place 🫠",'w')],dim=.5),FIN(ph('lit-nuit.jpg'))],
 'phrases-clientes':[card(ph('salon.jpg'),[("Les phrases qu'on entend TOUTES en institut",'box')],dim=.25),
            card(ph('salon.jpg'),[("« Je suis un peu en retard, 5 min max »",'box'),("(elle arrive 25 min après)",'small')],dim=.4),
            card(ph('salon.jpg'),[("« Tu me fais pareil que la dernière fois ? »",'box'),("(c'était il y a 8 mois)",'small')],dim=.4),
            card(ph('salon.jpg'),[("« C'est combien déjà ? »",'box'),("(c'est affiché partout)",'small')],dim=.4),
            card(ph('salon.jpg'),[("Laquelle t'as entendue aujourd'hui ? 👇",'pink')],dim=.45)],
 'lapin':[card(ph('soin1.jpg'),[("Elle avait réservé 1 h 30 de soin.",'box')],dim=.2),
            card(ph('soin1.jpg'),[("Elle n'est jamais venue.",'box')],dim=.35),
            card(ph('soin1.jpg'),[("Pas un message. Rien.",'w')],dim=.45),
            card(ph('soin1.jpg'),[("Depuis, je demande un acompte pour les soins longs 🤷‍♀️",'w')],dim=.5),FIN(ph('soin1.jpg'))],
 'samedi-mardi':[card(ph('fauteuil.jpg'),[("Ton samedi : complet à 100 %",'box')],dim=.2),
            card(ph('fauteuil.jpg'),[("Ton mardi matin : 0 %",'box')],dim=.35),
            card(ph('fauteuil.jpg'),[("Astuce : une petite offre uniquement sur tes créneaux calmes",'w')],dim=.45),
            card(ph('fauteuil.jpg'),[("Tes clientes adorent les bons plans, ton mardi aussi 💡",'w')],dim=.5)],
 'vrai-metier':[card(ph('masque.jpg'),[("Ce que les gens pensent qu'on fait :",'box'),("des soins ✨",'w')],dim=.25),
            card(ph('masque.jpg'),[("Ce qu'on fait vraiment :",'box'),("répondre aux messages, relancer, encaisser, compter, ranger, commander…",'w')],dim=.45),
            card(ph('masque.jpg'),[("Les soins, c'est la moitié de la journée 😮‍💨",'pink')],dim=.45),
            card(ph('masque.jpg'),[("Tag une collègue qui comprend 👇",'w')],dim=.5)],
 'agenda-avant-apres':[card(ph('tel-lit.jpg'),[("Mon agenda avant :",'box'),("un carnet, 3 applis, des post-it partout",'w')],dim=.3),
            card(None,[("Mon agenda maintenant 👇",'box')],pos='top',screen=I+'04-agenda-jour.png',note="Écran de l'app, données fictives"),
            card(None,[("et mes clientes réservent seules 🙌",'box')],pos='top',screen=I+'02-accueil.png',note="Écran de l'app, données fictives"),FIN(ph('tel-lit.jpg'))],
 'allergie':[card(ph('soin2.jpg'),[("Ta cliente a oublié de te dire qu'elle est allergique",'box')],dim=.25),
            card(ph('soin2.jpg'),[("et tu le découvres… pendant le soin 😬",'w')],dim=.4),
            card(ph('soin2.jpg'),[("Pose la question AVANT.",'pink'),("Au moment de la réservation.",'w')],dim=.45),
            card(None,[("Comme ça 👇",'box')],pos='top',screen=I+'07-rendez-vous.png',note="Écran de l'app, données fictives"),FIN(ph('soin2.jpg'))],
 'decembre':[card(ph('mousse.jpg'),[("Décembre en institut :",'box')],dim=.25),
            card(ph('mousse.jpg'),[("« Je peux offrir un soin à ma mère ? »",'box')],dim=.35),
            card(ph('mousse.jpg'),[("« Et à ma sœur ? »",'box'),("« Et à ma belle-mère ? »",'box')],dim=.4),
            card(ph('mousse.jpg'),[("Vends tes cartes cadeaux en ligne, même quand t'es fermée 🎁",'w')],dim=.5),FIN(ph('mousse.jpg'))],
 'dimanche-21h':[card(ph('lit-nuit.jpg'),[("Dimanche, 21 h",'box')],dim=.25),
            card(ph('lit-nuit.jpg'),[("toi qui recopies tes rendez-vous de la semaine",'w')],dim=.4),
            card(ph('lit-nuit.jpg'),[("et qui recomptes ta caisse sur la calculette",'w')],dim=.45),
            card(ph('lit-nuit.jpg'),[("il existe des outils pour ça, promis 🫶",'pink')],dim=.5),FIN(ph('lit-nuit.jpg'))],
 'ouvrir-2027':[card(ph('salon.jpg'),[("Tu ouvres ton institut en 2027 ?",'box')],dim=.25),
            card(ph('salon.jpg'),[("1. Une page de réservation à ton nom",'w')],dim=.45),
            card(ph('salon.jpg'),[("2. Le lien dans ta bio Insta",'w')],dim=.45),
            card(ph('salon.jpg'),[("3. Un rappel la veille pour tes clientes",'w')],dim=.45),
            card(ph('salon.jpg'),[("4. Un acompte pour les soins longs",'w')],dim=.45),
            card(ph('salon.jpg'),[("Enregistre pour plus tard 📌",'pink')],dim=.5)],
 'pas-dans-agenda':[card(ph('fauteuil.jpg'),[("Le pire moment de la semaine :",'box')],dim=.25),
            card(ph('fauteuil.jpg'),[("la cliente arrive…",'w')],dim=.35),
            card(ph('fauteuil.jpg'),[("et elle n'est pas dans ton agenda 😳",'big')],dim=.45),
            card(ph('fauteuil.jpg'),[("Plus jamais ça : chaque réservation arrive direct dans l'agenda",'w')],dim=.5),FIN(ph('fauteuil.jpg'))],
}
# ---------- CARROUSELS (mode photo TikTok) ----------
CARS={
 'car-5-erreurs':[card(ph('salon.jpg'),[("5 erreurs qui vident ton agenda",'box'),("(la 3 est la pire)",'small')],dim=.3),
   card(ph('salon.jpg'),[("1. Pas de lien de réservation en bio",'w'),("Tes clientes abandonnent avant de t'écrire.",'small')],dim=.55,blur=10),
   card(ph('salon.jpg'),[("2. Répondre le lendemain",'w'),("Elle a déjà réservé ailleurs.",'small')],dim=.55,blur=10),
   card(ph('salon.jpg'),[("3. Aucun rappel la veille",'w'),("Les oublis, c'est de l'argent perdu.",'small')],dim=.55,blur=10),
   card(ph('salon.jpg'),[("4. Pas d'acompte sur les soins longs",'w'),("1 h 30 de vide si elle ne vient pas.",'small')],dim=.55,blur=10),
   card(ph('salon.jpg'),[("5. Laisser tes créneaux calmes vides",'w'),("Une petite offre suffit à les remplir.",'small')],dim=.55,blur=10),
   FIN(ph('salon.jpg'))],
 'car-dit-pense':[card(ph('soin1.jpg'),[("Ce que je dis vs ce que je pense",'box'),("version esthéticienne",'small')],dim=.3),
   card(ph('soin1.jpg'),[("« Pas de souci ! »",'box'),("il est 19 h 58",'w')],dim=.55,blur=10),
   card(ph('soin1.jpg'),[("« Je regarde mes dispos et je te dis »",'box'),("je n'ai aucune dispo avant 3 semaines",'w')],dim=.55,blur=10),
   card(ph('soin1.jpg'),[("« Ça arrive à tout le monde ! »",'box'),("c'est la 3e fois ce mois-ci",'w')],dim=.55,blur=10),
   card(ph('soin1.jpg'),[("Tu te reconnais ? 😂",'pink')],dim=.55,blur=10)],
 'car-messages':[card(ph('tel-lit.jpg'),[("3 messages à copier-coller pour tes clientes",'box'),("enregistre 📌",'small')],dim=.3),
   card(ph('tel-lit.jpg'),[("Le rappel",'pink'),("« Coucou ! Petit rappel : je t'attends demain à 10 h. À demain 🌸 »",'w')],dim=.6,blur=12),
   card(ph('tel-lit.jpg'),[("Le retard",'pink'),("« Pas de souci ! Au-delà de 15 min, on devra raccourcir le soin, d'accord ? »",'w')],dim=.6,blur=12),
   card(ph('tel-lit.jpg'),[("L'annulation",'pink'),("« Merci de prévenir ! Tu veux que je te propose un autre créneau ? »",'w')],dim=.6,blur=12),
   card(ph('tel-lit.jpg'),[("Le rappel peut partir tout seul, la veille 😉",'w')],dim=.6,blur=12)],
 'car-types-clientes':[card(ph('mousse.jpg'),[("Les 4 types de clientes",'box'),("t'as forcément la n°2",'small')],dim=.3),
   card(ph('mousse.jpg'),[("1. La retardataire",'pink'),("« J'arrive dans 5 min ! » (non)",'w')],dim=.55,blur=10),
   card(ph('mousse.jpg'),[("2. Celle qui annule à 8 h",'pink'),("pour un rendez-vous à 9 h",'w')],dim=.55,blur=10),
   card(ph('mousse.jpg'),[("3. La fidèle",'pink'),("toujours là, toujours à l'heure 🥹",'w')],dim=.55,blur=10),
   card(ph('mousse.jpg'),[("4. Celle qui négocie",'pink'),("« Tu me fais un prix ? »",'w')],dim=.55,blur=10),
   card(ph('mousse.jpg'),[("Laquelle t'as eue cette semaine ? 👇",'w')],dim=.55,blur=10)],
 'car-creneaux-calmes':[card(ph('fauteuil.jpg'),[("Comment remplir tes créneaux calmes",'box'),("sans casser tes prix",'small')],dim=.3),
   card(ph('fauteuil.jpg'),[("1. Repère tes jours vides",'w'),("souvent mardi et mercredi matin",'small')],dim=.55,blur=10),
   card(ph('fauteuil.jpg'),[("2. Une offre seulement sur ces créneaux",'w'),("le reste de la semaine ne bouge pas",'small')],dim=.55,blur=10),
   card(ph('fauteuil.jpg'),[("3. Préviens tes clientes à relancer",'w'),("celles qui ne sont pas revenues depuis longtemps",'small')],dim=.55,blur=10),
   card(ph('fauteuil.jpg'),[("4. Mets ton lien en story ce jour-là",'w'),("elles réservent directement",'small')],dim=.55,blur=10),
   FIN(ph('fauteuil.jpg'))],
 'car-fin-annee':[card(ph('masque.jpg'),[("Ta check-list avant de fermer pour les fêtes",'box')],dim=.3),
   card(ph('masque.jpg'),[("✓ Bloque tes jours de fermeture",'w')],dim=.55,blur=10),
   card(ph('masque.jpg'),[("✓ Préviens tes clientes",'w')],dim=.55,blur=10),
   card(ph('masque.jpg'),[("✓ Mets tes cartes cadeaux en avant",'w')],dim=.55,blur=10),
   card(ph('masque.jpg'),[("✓ Laisse les réservations ouvertes pour janvier",'w')],dim=.55,blur=10),
   card(ph('masque.jpg'),[("Enregistre pour ne rien oublier 📌",'pink')],dim=.55,blur=10)],
}
def audio(n_cards,durs,path):
    sr=44100; n=int(sum(durs)*sr); a=np.zeros(n)
    x=np.arange(int(.1*sr))/sr; pop=np.sin(2*np.pi*(500+1400*x/.1)*x)*np.exp(-x*35)*.35
    xb=np.arange(int(.8*sr))/sr; boom=np.sin(2*np.pi*(38+60*np.exp(-xb*6))*xb)*np.exp(-xb*3)*.7
    t=0
    for i,d in enumerate(durs):
        k=int(t*sr); s=boom if i==0 else pop; a[k:k+len(s)]+=s[:max(0,n-k)]; t+=d
    a=np.tanh(a*1.2); a=a/np.max(np.abs(a))*.9
    with wave.open(path,'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
def dur_for(html):
    import re
    txt=re.sub('<[^>]+>','',html.split('<body>')[1]); words=len(txt.split())
    return max(1.6,min(3.6,0.9+words*0.23))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        async def shot(h,path):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=path,type='jpeg',quality=92)
        for name,cards in ({} if 'CARS_ONLY' in os.environ else VIDEOS).items():
            d=f'/home/claude/ttn_{name}'; os.makedirs(d,exist_ok=True); ims=[]; durs=[]
            for i,h in enumerate(cards):
                f=f'{d}/{i:02d}.jpg'; await shot(h,f); ims.append(f); durs.append(dur_for(h))
            durs[0]=max(durs[0],1.8)
            wav=d+'/a.wav'; audio(len(ims),durs,wav)
            lst=d+'/l.txt'
            with open(lst,'w') as fo:
                for im,dd in zip(ims,durs): fo.write(f"file '{im}'\nduration {dd:.2f}\n")
                fo.write(f"file '{ims[-1]}'\n")
            tmp=f'{O}/{name}.tmp.mp4'
            subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-i',wav,'-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-shortest',tmp],check=True)
            os.replace(tmp,f'{O}/{name}.mp4')
        for name,cards in CARS.items():
            d=f'{O}/{name}'; os.makedirs(d,exist_ok=True)
            for i,h in enumerate(cards): await shot(h,f'{d}/{i+1:02d}.jpg')
        await b.close()
asyncio.run(main())
