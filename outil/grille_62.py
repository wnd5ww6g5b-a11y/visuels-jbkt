import json,subprocess,os
from PIL import Image,ImageDraw
R='/home/claude/visuels-jbkt'; G=R+'/images/gloova-50/'
def cover(mp4,t=0.3):
    out='/home/claude/cov_'+os.path.basename(mp4)+'.jpg'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i',mp4,'-frames:v','1',out],check=True)
    im=Image.open(out); w,h=im.size; ch=int(w*4/3); return im.crop((0,(h-ch)//2,w,(h-ch)//2+ch))
def img(p): 
    im=Image.open(p); w,h=im.size; ch=int(w*4/3)
    return im if abs(h-ch)<5 else im.crop((0,(h-ch)//2,w,(h-ch)//2+ch)) if h>ch else im
top=[('reel',R+'/videos/gloova/reels-app-f/reel-app-tour.mp4'),('img',R+'/images/gloova-grille-v2/ipad-accueil.jpg'),('img',R+'/images/gloova-plan-c/site-look.jpg'),
 ('img',R+'/images/gloova-grille-v2/txt-dispo.jpg'),('car',R+'/images/gloova-plan-c/c1.jpg'),('reel',R+'/videos/gloova/tiktok-1212/tiktok-dm-23h-v4.mp4'),
 ('car',R+'/images/gloova-grille-v2/ecrans/e1.jpg'),('reel',R+'/videos/gloova/reels-app-f/reel-app-couleur.mp4'),('img',R+'/images/gloova-grille-v2/site-page-tel.jpg'),
 ('img',R+'/images/gloova-grille-v2/txt-question.jpg'),('car',R+'/images/gloova-ambassadrice/c1.jpg'),('img',R+'/images/gloova-nouveautes/p1.jpg')]
pl=json.load(open(G+'plan.json'))
rest=[]
for e in pl:
    if e['fmt']=='reel': rest.append(('reel',R+'/videos/gloova/reels-50/'+e['id']+'.mp4'))
    elif e['fmt']=='image': rest.append(('img',G+e['id']+'.jpg'))
    else: rest.append(('car',G+e['id']+'-1.jpg'))
cells=top+rest
W=300; Hh=400; gap=4
im=Image.new('RGB',(W*3+gap*2,(Hh+gap)*((len(cells)+2)//3)),'white'); d=ImageDraw.Draw(im)
for i,(t,p) in enumerate(cells):
    x=(i%3)*(W+gap); y=(i//3)*(Hh+gap)
    if t=='reel' and not os.path.exists(p): d.rectangle([x,y,x+W,y+Hh],fill='#999'); continue
    th=(cover(p) if t=='reel' else img(p)).resize((W,Hh)); im.paste(th,(x,y))
    if t!='img':
        d.text((x+W-30,y+10),'▶' if t=='reel' else '❐',fill='white' if t=='reel' else '#888')
im.save(R+'/images/grille-gloova-62.jpg',quality=86)
print(im.size)
