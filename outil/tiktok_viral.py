"""Vidéo TikTok « mot-clé en commentaire » n° 1 : AGENDA (16/12/2026). Sans visage, sans voix (texte à l'écran)."""
import sys, asyncio, os
src=open('/home/claude/visuels-jbkt/outil/tiktok_plan57.py').read().split('# ---------- les 57 vidéos ----------')[0]
src=src.replace("O=R+'/tiktok/plan-57'","O=R+'/tiktok/viral'")
exec(src.replace("'/tiktok/plan-57'","'/tiktok/viral'"))
O=R+'/tiktok/viral'; os.makedirs(O,exist_ok=True)
def kw(d=3.4, cap=None):
    h=(f'<div style="font:800 64px J;color:#fff;text-align:center">Commente</div>'
       f'<div style="margin-top:6px;padding:30px 70px;border-radius:40px;background:{ROSEV};color:{NOIR};font:800 150px/1 J;letter-spacing:-.03em">AGENDA</div>'
       f'<div style="margin-top:26px;font:600 46px/1.3 J;color:#fff;text-align:center;max-width:900px">je t\'envoie le lien de ta page<br>+ le message à copier pour tes clientes</div>')
    return dict(type='card', d=d, html=h, img=PH+'tel-lit.jpg', dim=.72, blur=10, top=640, cap=cap)
V={'01-agenda':dict(scenes=[
  photo('tel-lit.jpg',2.2,[nt(.1,'Sarah','coucou t\'as une place demain ? 🙏',time='23:04'),nt(.6,'Inès','tu fais les cils samedi ?',time='23:05'),nt(1.0,'Léa','dispo mardi ??',time='23:07')],stack=True,cap='Tu gères encore tes RDV en DM ?'),
  photo('tel-lit.jpg',2.4,[nt(.3,'Manon','désolée je peux pas venir 😕',time='13:55')],clock='13:55',cap='l\'annulation 5 min avant…'),
  big('Dimanche soir. 14 messages non lus. 🫠',2.0,100,img='lit-nuit.jpg'),
  big('Stop. Voilà ce que je fais à la place 👇',1.8,100),
  card(resa(1),1.8,cap='un lien dans ma bio'),
  card(resa(2),1.6,cap='elle choisit son créneau'),
  photo('ongles-rose.jpg',2.2,[rdv(.2,'Sarah · Remplissage · Mardi 14:30','23:12')],cap='et c\'est réservé. sans moi.'),
  screen('05',2.4,cap='tout arrive dans mon agenda'),
  big('Gratuit pour commencer. Sans commission sur tes RDV.',2.2,90),
  kw(3.6),
  big('Comme ça, la prochaine cliente qui t\'écrit à 23 h…',2.0,96,img='tel-lit.jpg')],
 caps=[],zoom=[])}
for k,s in V.items():
    t=0
    for sc in s['scenes']:
        if sc.get('cap'): s['caps'].append([round(t,2),round(t+sc['d'],2),sc['cap']])
        if sc['type'] in ('big','screen','card') and t>0: s['zoom'].append([round(t+.3,2),.25])
        t+=sc['d']
    s['scenes']=[{a:b for a,b in sc.items() if a!='cap' and b is not None} for sc in s['scenes']]
if __name__=='__main__':
    prev='--preview' in sys.argv
    for n in V: print(n,asyncio.run(render(n,V[n],prev)))
