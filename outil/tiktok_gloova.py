"""Feed TikTok Gloova : 72 posts (24 rangées de 3, motif en diagonale), formats 9:16."""
import json, os, glob, subprocess, wave, numpy as np
from PIL import Image
R='/home/claude/visuels-jbkt'; O=R+'/tiktok/gloova'; os.makedirs(O,exist_ok=True)
G50=json.load(open(R+'/images/gloova-50/plan.json')); GS=json.load(open(R+'/images/gloova-suite/plan.json'))
cap={e['id']:e['cap'] for e in G50+GS}
def first(c): return c.split('\n')[0]
TT='#estheticienne #onglerie #prothesisteongulaire #institutdebeaute #beautypro #gloova'
def pad(src,dst):
    im=Image.open(src).convert('RGB'); w,h=im.size
    bg=im.getpixel((6,h-6)); out=Image.new('RGB',(1080,1920),bg); out.paste(im.resize((1080,int(h*1080/w))),(0,(1920-int(h*1080/w))//2)); out.save(dst,quality=92)
def slideshow(imgs,dst):
    sr=44100; d=[2.6]*(len(imgs)-1)+[3.4]; n=int(sum(d)*sr); a=np.zeros(n)
    x=np.arange(int(.1*sr))/sr; pop=np.sin(2*np.pi*(500+1400*x/.1)*x)*np.exp(-x*35)*.35
    xb=np.arange(int(.8*sr))/sr; boom=np.sin(2*np.pi*(38+60*np.exp(-xb*6))*xb)*np.exp(-xb*3)*.7
    t=0
    for i,dd in enumerate(d):
        k=int(t*sr); s=boom if i==0 else pop; a[k:k+len(s)]+=s[:n-k]; t+=dd
    a=np.tanh(a*1.2); a=a/np.max(np.abs(a))*.9
    wav=dst+'.wav'
    with wave.open(wav,'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
    lst=dst+'.txt'
    with open(lst,'w') as f:
        for im,dd in zip(imgs,d): f.write(f"file '{im}'\nduration {dd}\n")
        f.write(f"file '{imgs[-1]}'\n")
    tmp=dst.replace('.mp4','.tmp.mp4')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-i',wav,'-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-shortest',tmp],check=True)
    os.replace(tmp,dst); os.remove(wav); os.remove(lst)
# ---- pools par couleur ----
V=R+'/videos/gloova/'
N=[('reel',V+'reels-app-f/reel-app-tour.mp4',"Ton app Gloova a changé 👀"),
   ('img',R+'/images/gloova-50/dk-bio.jpg',first(cap['dk-bio'])),
   ('reel',V+'tiktok-1212/tiktok-dm-23h-v4.mp4',"Elle t'écrit à 23 h… tu réponds le lendemain… trop tard 😅"),
   ('reel',V+'reels-50/reel-annulation.mp4',first(cap['reel-annulation'])),
   ('car','car-premier-jour',first(cap['car-premier-jour'])),
   ('reel',V+'reels-50/reel-creer-salon.mp4',first(cap['reel-creer-salon'])),
   ('img',R+'/images/gloova-50/dk-vrai-faux.jpg',first(cap['dk-vrai-faux'])),
   ('reel',V+'reels-50/reel-allergies.mp4',first(cap['reel-allergies'])),
   ('img',R+'/images/gloova-suite/dk-sondage-fetes.jpg',first(cap['dk-sondage-fetes'])),
   ('reel',V+'reels-suite/reel-absente.mp4',first(cap['reel-absente'])),
   ('car','car-chiffres',first(cap['car-chiffres'])),
   ('reel',V+'reels-50/reel-cloture.mp4',first(cap['reel-cloture'])),
   ('img',R+'/images/gloova-50/dk-sondage-messages.jpg',first(cap['dk-sondage-messages'])),
   ('reel',V+'reels-50/reel-site.mp4',first(cap['reel-site'])),
   ('img',R+'/images/gloova-50/dk-lockscreen.jpg',first(cap['dk-lockscreen'])),
   ('reel',V+'reels-suite/reel-relance.mp4',first(cap['reel-relance'])),
   ('img',R+'/images/gloova-suite/dk-bilan.jpg',first(cap['dk-bilan'])),
   ('img',R+'/images/gloova-suite/dk-bonne-annee.jpg',first(cap['dk-bonne-annee'])),
   ('reel',V+'reels-app-f/reel-app-couleur.mp4',"Ton institut a son style. Ton app aussi 🎨"),
   ('car','car-semaine-type',first(cap['car-semaine-type'])),
   ('reel',V+'reels-50/reel-equipe.mp4',first(cap['reel-equipe'])),
   ('img',R+'/images/gloova-50/dk-rentable.jpg',first(cap['dk-rentable'])),
   ('reel',V+'reels-suite/reel-deplacer.mp4',first(cap['reel-deplacer'])),
   ('reel',V+'reels-app-f/reel-app-journee.mp4',"Le matin, tu jongles entre 3 applis ? Une seule suffit."),
]
Rr=[('img',R+'/images/gloova-grille-v2/txt-dispo.jpg',"« T'as une dispo samedi ? » 😅"),
   ('img',R+'/images/gloova-50/r-liste-attente.jpg',first(cap['r-liste-attente'])),
   ('car','car-fetes',first(cap['car-fetes'])),
   ('img',R+'/images/gloova-50/r-cadeaux.jpg',first(cap['r-cadeaux'])),
   ('img',R+'/images/gloova-50/r-txt-rappel.jpg',first(cap['r-txt-rappel'])),
   ('img',R+'/images/gloova-50/r-site-trouver.jpg',first(cap['r-site-trouver'])),
   ('img',R+'/images/gloova-50/r-txt-fermeture.jpg',first(cap['r-txt-fermeture'])),
   ('car','car-cote-cliente',first(cap['car-cote-cliente'])),
   ('img',R+'/images/gloova-50/r-fiche.jpg',first(cap['r-fiche'])),
   ('img',R+'/images/gloova-suite/r-promo.jpg',first(cap['r-promo'])),
   ('img',R+'/images/gloova-50/r-txt-gratuit.jpg',first(cap['r-txt-gratuit'])),
   ('img',R+'/images/gloova-grille-v2/ipad-accueil.jpg',"Sur iPad, tout ton salon d'un coup d'œil 👀"),
   ('car','car-formules',first(cap['car-formules'])),
   ('img',R+'/images/gloova-50/r-stock.jpg',first(cap['r-stock'])),
   ('img',R+'/images/gloova-suite/r-txt-merci.jpg',first(cap['r-txt-merci'])),
   ('img',R+'/images/gloova-grille-v2/site-page-tel.jpg',"Ta page de réservation, à ton nom ✨"),
   ('img',R+'/images/gloova-suite/r-fidelite.jpg',first(cap['r-fidelite'])),
   ('img',R+'/images/gloova-50/r-prestations.jpg',first(cap['r-prestations'])),
   ('img',R+'/images/gloova-suite/r-demo.jpg',first(cap['r-demo'])),
   ('img',R+'/images/gloova-50/r-ipad-jour.jpg',first(cap['r-ipad-jour'])),
   ('img',R+'/images/gloova-suite/r-site-app.jpg',first(cap['r-site-app'])),
   ('img',R+'/images/gloova-50/r-ipad-clientes.jpg',first(cap['r-ipad-clientes'])),
   ('img',R+'/images/gloova-suite/r-ipad-equipe.jpg',first(cap['r-ipad-equipe'])),
   ('img',R+'/images/gloova-50/r-site-tarifs.jpg',first(cap['r-site-tarifs'])),
]
C=[('car','8-galeres',"8 galères que Gloova règle pour toi 👇"),
   ('img',R+'/images/gloova-50/c-3signes.jpg',first(cap['c-3signes'])),
   ('img',R+'/images/gloova-suite/c-txt-noel.jpg',first(cap['c-txt-noel'])),
   ('car','car-installer',first(cap['car-installer'])),
   ('img',R+'/images/gloova-50/c-24h.jpg',first(cap['c-24h'])),
   ('img',R+'/images/gloova-nouveautes/p1.jpg',"0 % de commission. Sur tout. Même en ligne. 💛"),
   ('car','car-lien-bio',first(cap['car-lien-bio'])),
   ('img',R+'/images/gloova-suite/c-relancer.jpg',first(cap['c-relancer'])),
   ('img',R+'/images/gloova-50/c-nouveau-rdv.jpg',first(cap['c-nouveau-rdv'])),
   ('car','car-journee',first(cap['car-journee'])),
   ('img',R+'/images/gloova-50/c-sondage-pire.jpg',first(cap['c-sondage-pire'])),
   ('img',R+'/images/gloova-plan-c/site-look.jpg',"Le site Gloova fait peau neuve ✨"),
   ('car','car-reglages',first(cap['car-reglages'])),
   ('img',R+'/images/gloova-50/c-stats.jpg',first(cap['c-stats'])),
   ('img',R+'/images/gloova-suite/c-janvier.jpg',first(cap['c-janvier'])),
   ('car','car-nouvelle-app',first(cap['car-nouvelle-app'])),
   ('img',R+'/images/gloova-50/c-engagement.jpg',first(cap['c-engagement'])),
   ('img',R+'/images/gloova-50/c-ordi-accueil.jpg',first(cap['c-ordi-accueil'])),
   ('car','ecrans',"Gloova, sur tous tes écrans 💻📱"),
   ('img',R+'/images/gloova-50/c-txt-acompte.jpg',first(cap['c-txt-acompte'])),
   ('img',R+'/images/gloova-suite/c-installe.jpg',first(cap['c-installe'])),
   ('img',R+'/images/gloova-50/c-semaine.jpg',first(cap['c-semaine'])),
   ('img',R+'/images/gloova-50/c-ma-page.jpg',first(cap['c-ma-page'])),
   ('img',R+'/images/gloova-50/c-ordi-finances.jpg',first(cap['c-ordi-finances'])),
]
def car_imgs(k):
    if k=='8-galeres': return [R+f'/images/gloova-plan-c/c{i}.jpg' for i in range(1,11)]
    if k=='ecrans': return [R+f'/images/gloova-grille-v2/ecrans/e{i}.jpg' for i in range(1,6)]
    base=R+('/images/gloova-suite/' if k=='car-reglages' else '/images/gloova-50/')
    return sorted(glob.glob(base+k+'-*.jpg'),key=lambda p:int(p.rsplit('-',1)[1][:-4]))
P=['N','R','C']; pools={'N':iter(N),'R':iter(Rr),'C':iter(C)}
import datetime
start=datetime.date(2026,12,14)
plan=[]
for row in range(24):
    # rangée la plus ancienne en bas : la rangée 0 sera tout en bas du feed. Couleurs : (c - row) pour monter d'une rangée.
    cols=[P[(c-row)%3] for c in range(3)]
    for c in range(3):
        kind,src,title=next(pools[cols[c]])
        name=f"{row+1:02d}-{c}-"+(os.path.splitext(os.path.basename(src))[0] if kind!='car' else src)
        plan.append(dict(row=row+1,col=c,color=cols[c],kind=kind,src=src,name=name,date=str(start+datetime.timedelta(days=row)),
                         caption=title+"\n\nAgenda et réservation en ligne pour les pros de la beauté. Gratuit pour commencer, lien en bio.\n\n"+TT))
for e in plan:
    d=O+'/'+e['name']
    if e['kind']=='reel':
        e['file']=d+'.mp4'; 
        if not os.path.exists(e['file']): subprocess.run(['cp',e['src'],e['file']],check=True)
    elif e['kind']=='img':
        e['file']=d+'.jpg'; pad(e['src'],e['file'])
    else:
        os.makedirs(d,exist_ok=True); ims=[]
        for i,s in enumerate(car_imgs(e['src'])):
            p=f"{d}/{i+1:02d}.jpg"; pad(s,p); ims.append(p)
        e['photos']=ims; e['file']=d+'-diaporama.mp4'
        if not os.path.exists(e['file']): slideshow(ims,e['file'])
json.dump(plan,open(O+'/plan.json','w'),ensure_ascii=False,indent=1)
print(len(plan))
