"""2 reels Instagram (nouveautés 12/12) avec le moteur histoire : parrainage récompensé, SMS de retour."""
import sys, asyncio
exec(open('/home/claude/visuels-jbkt/outil/tiktok_histoires.py').read().replace("O=R+'/tiktok/natif'","O=R+'/videos/gloova/reels-nouveautes'"))
os.makedirs(O,exist_ok=True)
g={}
exec(open('/home/claude/visuels-jbkt/outil/gloova_nouveautes_1512.py').read().split('END="')[0],g)
F='Exemple fictif'
ST={
'reel-parrainage':dict(scenes=[
  dict(type='chat',d=4.0,name='Emma',sub='amie de Julie',msgs=[dict(t=.3,side='out',text='Tu devrais tester mon institut 😍'),dict(t=1.2,side='out',text='-10 % sur ton 1er soin avec mon code JULIE-10'),dict(t=2.4,side='in',text='trop bien, je réserve !!')]),
  dict(type='photo',d=2.4,img=PH+'salon.jpg',dim=.55,notifs=[dict(t=.4,title='Nouvelle réservation',body='Emma · parrainée par Julie',app='gloova')],ny=820,fic=F),
  dict(type='big',d=1.3,text='Et Julie ?',size=170),
  dict(type='card',d=3.2,html=g['email'](),top=600),
  dict(type='card',d=2.8,html=g['parrainage'](),top=600,bg='#F3E2E0'),
  dict(type='end',d=2.6,img=PH+'salon.jpg',pre='Nouveau sur Gloova')],
  caps=[[0,4.0,"ta cliente parraine une amie"],[4.0,6.4,"l'amie réserve avec sa réduction"],[7.7,10.9,"et la marraine gagne SON code 🎉"],[10.9,13.7,"tout est dans son espace perso"]],
  zoom=[[4.4,.25],[6.4,.25],[7.9,.2]]),
'reel-sms-retour':dict(scenes=[
  dict(type='photo',d=2.6,img=PH+'tel-lit.jpg',dim=.5,clock='14:02',clocky=600,notifs=[dict(t=.5,title='Institut Belle & Zen',body='Bonjour Julie, vos ongles ont repoussé ? C\'est le bon moment pour un remplissage 💅',time='SMS')],ny=880,fic=F),
  dict(type='big',d=1.2,text='3 semaines plus tard…',size=110),
  dict(type='photo',d=2.6,img=PH+'mousse.jpg',dim=.55,notifs=[dict(t=.4,title='Nouvelle réservation',body='Julie · Remplissage gel · jeudi 10:00',app='gloova')],ny=820,fic=F),
  dict(type='card',d=3.4,html=g['sms']("Bonjour Emma, vos cils ont besoin d'un petit remplissage ? On vous attend ✨")+g['sms']("Bonjour Léa, ça fait 6 semaines : on rafraîchit la coupe ? ✂️"),top=640),
  dict(type='big',d=2.0,text='STOP automatique · jamais le dimanche · seulement si elle a accepté',size=64),
  dict(type='end',d=2.6,img=PH+'mousse.jpg',pre='Nouveau sur Gloova')],
  caps=[[0,2.6,"le délai est passé, elle n'a rien réservé"],[3.8,6.4,"elle revient 🙌"],[6.4,9.8,"un texte par métier, ou le tien"]],
  zoom=[[2.6,.25],[3.8,.25],[6.6,.2]]),
}
if __name__=='__main__':
    names=[a for a in sys.argv[1:] if not a.startswith('--')] or list(ST)
    for n in names: print(n,asyncio.run(render(n,ST[n],'--preview' in sys.argv)))
