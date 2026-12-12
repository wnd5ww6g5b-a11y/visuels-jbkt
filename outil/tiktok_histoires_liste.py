import sys, asyncio
sys.argv=[a for a in sys.argv]
exec(open('/home/claude/visuels-jbkt/outil/tiktok_histoires.py').read())
F='Exemple fictif'
ST={
'lapin-v2':dict(scenes=[
  dict(type='screen',d=2.4,img=I+'04-agenda-jour.png',glow=(.19,.372,.765,.071),gt=.7),
  dict(type='photo',d=2.6,img=PH+'fauteuil.jpg',dim=.5,clock=['10:00','10:47'],clocky=700),
  dict(type='chat',d=2.6,name='Léa',sub='cliente',msgs=[dict(t=.3,side='out',text='Coucou, tout va bien ? Je t\'attends 😊',tm='10:20'),dict(t=1.2,side='out',text='Tu viens toujours ?',tm='10:35')]),
  dict(type='counter',d=2.4,img=PH+'fauteuil.jpg',dim=.7,blur=10,**{'from':0,'to':85},fmt='−{} €',label='et 1 h 30 de vide'),
  dict(type='big',d=1.2,text='Depuis ?',size=170),
  dict(type='screen',d=2.8,img=I+'16-prestation-modifier.png',fy=.68,glow=(.05,.649,.905,.069),gt=.6),
  dict(type='end',d=2.6,img=PH+'fauteuil.jpg')],
  caps=[[0,2.4,"RDV à 10 h, soin 1 h 30 ✨"],[2.4,5.0,"10 h… 10 h 15… 10 h 30…"],[5.0,7.6,"pas de réponse. rien. 🙃"],[7.6,10.0,"elle n'est jamais venue"],[11.2,14.0,"un acompte en ligne sur les soins longs"]],
  zoom=[[2.4,.25],[7.6,.25],[11.8,.25]]),
'decembre-v2':dict(scenes=[
  dict(type='photo',d=5.2,img=PH+'mousse.jpg',dim=.55,stack=True,notifs=[
     dict(t=.5,title='Sarah',body='je peux offrir un soin à ma mère ? 🎁'),dict(t=1.2,title='Julie',body='t\'as des bons cadeaux ?'),
     dict(t=1.8,title='Chloé',body='un bon de 50 € c\'est possible ?'),dict(t=2.3,title='Inès',body='et pour ma belle-mère ? 😅'),
     dict(t=2.7,title='Manon',body='c\'est encore possible pour Noël ?'),dict(t=3.05,title='Camille',body='tu fais des cartes cadeaux ??'),
     dict(t=3.35,title='Emma',body='coucou, pour ma sœur 🙏'),dict(t=3.6,title='Léa',body='bon cadeau stp !!')],fic=F),
  dict(type='big',d=1.2,text='STOP ✋',size=190,shake=True),
  dict(type='screen',d=3.2,img=I+'24-cadeaux.png',glow=(.044,.199,.912,.199),gt=.6),
  dict(type='photo',d=2.6,img=PH+'mousse.jpg',dim=.5,notifs=[dict(t=.5,title='Carte cadeau vendue',body='Pour Marie · 50 € · payé en ligne',app='gloova')],ny=820,fic=F),
  dict(type='end',d=2.6,img=PH+'mousse.jpg')],
  caps=[[0,5.2,"décembre en institut :"],[6.4,9.6,"tes cartes cadeaux se vendent en ligne 🎁"],[9.6,12.2,"même quand t'es fermée"]],
  zoom=[[5.2,.25],[10.1,.25]]),
'allergie-v2':dict(scenes=[
  dict(type='photo',d=2.4,img=PH+'soin2.jpg',dim=.35),
  dict(type='chat',d=2.8,name='Inès',sub='en cabine',msgs=[dict(t=.3,side='in',text='au fait…'),dict(t=1.0,side='in',text='je suis allergique aux huiles essentielles 😬')]),
  dict(type='big',d=1.2,text='😬',size=300,shake=True),
  dict(type='big',d=1.1,text='Ou alors…',size=150),
  dict(type='screen',d=2.8,img=I+'08-nouveau-rdv.png',glow=(.046,.169,.905,.076),gt=.6),
  dict(type='screen',d=2.8,img=I+'07-rendez-vous.png',glow=(.046,.293,.91,.068),gt=.5),
  dict(type='end',d=2.6,img=PH+'soin2.jpg')],
  caps=[[0,2.4,"soin visage, tout se passe bien…"],[2.4,5.2,"et là, en plein soin :"],[7.5,10.3,"la question est posée à la réservation"],[10.3,13.1,"l'alerte s'affiche AVANT le soin ✅"]],
  zoom=[[5.2,.25],[8.1,.25],[10.8,.25]]),
'retard-v2':dict(scenes=[
  dict(type='chat',d=6.0,name='Julie',sub='RDV à 10:00',msgs=[dict(t=.4,side='in',text='j\'arrive dans 5 min !',tm='9:58'),dict(t=1.6,side='in',text='je me gare 🚗',tm='10:06'),dict(t=2.8,side='in',text='2 min promis 🙏',tm='10:13'),dict(t=4.0,side='in',text='désolée y avait des bouchons 😅',tm='10:21')]),
  dict(type='big',d=1.3,text='10 h 25 😐',size=170,shake=True),
  dict(type='photo',d=2.4,img=PH+'salon.jpg',dim=.5,notifs=[dict(t=.4,title='Chloé',body='je suis devant pour 10 h 30 😊',time='10:26')],ny=820,fic=F),
  dict(type='screen',d=3.0,img=I+'25-reglages-notifs.png',fy=.58,glow=(.05,.552,.905,.066),gt=.6),
  dict(type='end',d=2.6,img=PH+'salon.jpg')],
  caps=[[0,6.0,"« 5 min max » :"],[7.3,9.7,"et ta cliente de 10 h 30 est déjà là 💀"],[9.7,12.7,"un rappel la veille, ça change tout"]],
  zoom=[[6.0,.25],[7.7,.25],[10.3,.25]]),
'mardi-v2':dict(scenes=[
  dict(type='counter',d=2.0,img=PH+'fauteuil.jpg',dim=.6,blur=6,**{'from':0,'to':100},fmt='{} %',label='ton samedi',c1=1.4),
  dict(type='counter',d=2.0,img=PH+'fauteuil.jpg',dim=.7,blur=6,**{'from':100,'to':12},fmt='{} %',label='ton mardi matin',color='#ffffff',c1=1.4),
  dict(type='screen',d=2.8,img=I+'18-statistiques.png',fy=.6,glow=(.044,.485,.912,.226),gt=.6),
  dict(type='big',d=1.3,text='-15 % le mardi matin',size=110),
  dict(type='photo',d=3.4,img=PH+'fauteuil.jpg',dim=.55,stack=True,notifs=[dict(t=.4,title='Nouvelle réservation',body='Mardi 9:30 · Soin visage',app='gloova'),dict(t=1.1,title='Nouvelle réservation',body='Mardi 10:30 · Manucure',app='gloova'),dict(t=1.8,title='Nouvelle réservation',body='Mardi 11:30 · Sourcils',app='gloova')],fic=F),
  dict(type='end',d=2.6,img=PH+'fauteuil.jpg')],
  caps=[[0,4.0,"samedi complet, mardi vide 🙃"],[4.0,6.8,"tes stats te montrent tes jours calmes"],[6.8,8.1,"une offre juste sur ces créneaux"],[8.1,11.5,"et ton mardi se remplit 🙌"]],
  zoom=[[2.0,.25],[6.8,.25],[8.5,.2]]),
'introuvable-v2':dict(scenes=[
  dict(type='photo',d=2.6,img=PH+'salon.jpg',dim=.45),
  dict(type='big',d=1.4,img=PH+'salon.jpg',dim=.7,blur=8,text='*tu cherches dans ton carnet*',size=90),
  dict(type='big',d=1.3,img=PH+'salon.jpg',dim=.7,blur=8,text='*dans tes messages*',size=90),
  dict(type='big',d=1.3,img=PH+'salon.jpg',dim=.7,blur=8,text='*sur Insta*',size=90),
  dict(type='big',d=1.4,text='Introuvable 😳',size=150,shake=True),
  dict(type='big',d=1.1,text='Ou alors…',size=150),
  dict(type='screen',d=2.8,img=I+'12-notifications.png',glow=(.051,.164,.905,.068),gt=.5),
  dict(type='screen',d=2.4,img=I+'04-agenda-jour.png',glow=(.19,.372,.765,.071),gt=.5),
  dict(type='end',d=2.6,img=PH+'salon.jpg')],
  caps=[[0,2.6,"« bonjour, j'avais rendez-vous à 14 h 😊 »"],[2.6,8.0,"toi :"],[9.1,11.9,"chaque réservation arrive ici"],[11.9,14.3,"et direct dans ton agenda"]],
  zoom=[[6.6,.25],[9.6,.25]]),
}
if __name__=='__main__':
    names=[a for a in sys.argv[1:] if not a.startswith('--')] or list(ST)
    prev='--preview' in sys.argv
    for n in names:
        r=asyncio.run(render(n,ST[n],prev)); print(n,r)
