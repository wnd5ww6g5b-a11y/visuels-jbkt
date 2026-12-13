import json,os,sys
sys.argv=['x']; src=open('/home/claude/visuels-jbkt/outil/grille_62.py').read()
exec(src.split('pl=json.load')[0])
N=R+'/images/gloova-nouveautes-1512/'; S=R+'/images/gloova-suite/'
def cell(e,base,vid):
    if e['fmt']=='reel': return ('reel',vid+e['id']+'.mp4')
    if e['fmt']=='image': return ('img',base+e['id']+'.jpg')
    return ('car',base+e['id']+'-1.jpg')
nv=json.load(open(N+'plan.json'))['posts']
rows={}
for e in nv: rows.setdefault(e['row'],[None]*3)[e['c']]=cell(e,N,R+'/videos/gloova/reels-nouveautes/')
su=json.load(open(S+'plan.json')); su=su if isinstance(su,list) else su['posts']
r1=[None]*3
for e in su:
    if e.get('date','').startswith('2026-12-13') or e.get('row') in (0,-1):
        if e.get('c') is not None and r1[e['c']] is None: r1[e['c']]=cell(e,S,R+'/videos/gloova/reels-suite/')
cells=rows['C']+rows['B']+rows['A']+r1+top[:9]
W=300; Hh=400; gap=4
im=Image.new('RGB',(W*3+gap*2,(Hh+gap)*((len(cells)+2)//3)),'white'); d=ImageDraw.Draw(im)
for i,(t,p) in enumerate(cells):
    x=(i%3)*(W+gap); y=(i//3)*(Hh+gap)
    th=(cover(p,1.2) if t=='reel' else img(p)).resize((W,Hh)); im.paste(th,(x,y))
im.save(R+'/images/grille-gloova-nouveautes.jpg',quality=86); print(im.size, r1)
