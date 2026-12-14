"""57 vidéos TikTok Gloova (programmation Karim du 14/12, mi-décembre → fin avril).
Règles : pas de visage filmé, pas de voix (la voix off devient du texte à l'écran), pas de nom ni de prix de concurrent,
écrans de l'app = « Écran de l'app, données fictives », illustrations = « Illustration, données fictives »."""
import sys, asyncio, os
exec(open('/home/claude/visuels-jbkt/outil/tiktok_histoires.py').read().replace("O=R+'/tiktok/natif'", "O=R+'/tiktok/plan-57'"))
os.makedirs(O, exist_ok=True)
F = 'Exemple fictif'; ILL = 'Illustration, données fictives'
NOIR, ROSEP, ROSEV, FRAMB, FOND, GRIS2 = '#1D1F20', '#F3E2E0', '#F4B6C2', '#A3455B', '#F6F2EE', '#5E5A57'
# Cadres roses mesurés sur les écrans (fractions x, y, largeur, hauteur) : seuls ces écrans ont un encadré
G = {'04': dict(img='04-agenda-jour.png', glow=(.19, .372, .765, .071)),
     '16': dict(img='16-prestation-modifier.png', fy=.68, glow=(.05, .649, .905, .069)),
     '24': dict(img='24-cadeaux.png', glow=(.044, .199, .912, .199)),
     '08': dict(img='08-nouveau-rdv.png', glow=(.046, .169, .905, .076)),
     '07': dict(img='07-rendez-vous.png', glow=(.046, .293, .91, .068)),
     '25': dict(img='25-reglages-notifs.png', fy=.58, glow=(.05, .552, .905, .066)),
     '18': dict(img='18-statistiques.png', fy=.6, glow=(.044, .485, .912, .226)),
     '12': dict(img='12-notifications.png', glow=(.051, .164, .905, .068))}
SCR = {k: v for k, v in [('05', '05-agenda-semaine.png'), ('06', '06-agenda-mois.png'), ('10', '10-clientes.png'), ('11', '11-fiche-cliente.png'),
       ('14', '14-ma-page.png'), ('15', '15-prestations.png'), ('17', '17-finances.png'), ('19', '19-equipe.png'), ('20', '20-horaires.png'),
       ('21', '21-fermetures.png'), ('22', '22-liste-attente.png'), ('23', '23-stock.png'), ('26', '26-formule.png'), ('02', '02-accueil.png'),
       ('27', '27-ecran-verrouille.png'), ('01e', '01e-creer-mon-salon-c-est-pret.png'), ('01d', '01d-creer-mon-salon-3-prestations.png')]}

# ---------- briques ----------
def big(t, d=1.4, size=140, shake=False, img=None, cap=None, **k):
    L = len(t.replace('&nbsp;', ' '))
    if L > 24: size = min(size, 96)
    elif L > 12: size = min(size, 108)
    t = t.replace(' ?', '&nbsp;?').replace(' !', '&nbsp;!').replace(' :', '&nbsp;:')
    s = dict(type='big', d=d, text=t, size=size, shake=shake, cap=cap, **k)
    if img: s.update(img=PH + img, dim=.7, blur=8)
    return s
def photo(img, d=2.6, notifs=(), cap=None, stack=False, clock=None, dim=.5, fic=F, **k):
    s = dict(type='photo', d=d, img=PH + img, dim=dim, notifs=list(notifs), cap=cap, stack=stack, **k)
    if notifs: s.update(fic=fic, ny=k.get('ny', 820))
    if clock: s.update(clock=clock, clocky=k.get('clocky', 520 if notifs else 700))
    if clock and notifs: s['ny'] = 900
    return s
def nt(t, title, body, app=None, time=None):
    n = dict(t=t, title=title, body=body)
    if app: n['app'] = app
    if time: n['time'] = time
    return n
def rdv(t, body, time=None): return nt(t, 'Nouvelle réservation', body, 'gloova', time)
def chat(name, msgs, d=3.0, sub='cliente', cap=None):
    return dict(type='chat', d=d, name=name, sub=sub, cap=cap,
                msgs=[dict(t=m[0], side=m[1], text=m[2], **({'tm': m[3]} if len(m) > 3 else {})) for m in msgs])
def screen(key, d=2.8, cap=None):
    if key in G:
        g = G[key]; s = dict(type='screen', d=d, img=I + g['img'], glow=g['glow'], gt=.6, cap=cap)
        if 'fy' in g: s['fy'] = g['fy']
        return s
    return dict(type='screen', d=d, img=I + SCR[key], cap=cap)
def card(html, d=3.0, cap=None, bg=FOND, top=760, fic=ILL):
    return dict(type='card', d=d, html=html, cap=cap, bg=bg, top=top, fic=fic, ficc='rgba(29,31,32,.5)' if bg != NOIR else 'rgba(255,255,255,.5)')
def counter(img, a, b, fmt, label, d=2.4, cap=None, color=None):
    s = dict(type='counter', d=d, img=PH + img, dim=.7, blur=8, cap=cap, label=label, fmt=fmt, c1=d - .5, **{'from': a, 'to': b})
    if color: s['color'] = color
    return s
def end(img='salon.jpg', pre='Essai gratuit sur'): return dict(type='end', d=2.6, img=PH + img, pre=pre)

# ---------- illustrations (HTML) ----------
def box(inner, w=860, bg='#fff'):
    return f'<div style="width:{w}px;background:{bg};border-radius:48px;padding:48px 52px;box-shadow:0 30px 80px rgba(29,31,32,.16);color:{NOIR}">{inner}</div>'
def lab(t): return f'<div style="font:700 28px J;letter-spacing:.12em;text-transform:uppercase;color:{FRAMB}">{t}</div>'
def resa(step):
    """Parcours de réservation côté cliente (illustration)."""
    rows = {1: ('Choisis ta prestation', ['Pose complète gel · 1 h 30', 'Remplissage · 1 h', 'Beauté des mains · 45 min'], 0),
            2: ('Choisis ton créneau', ['Mardi 10:00', 'Mardi 14:30', 'Mercredi 9:00'], 1),
            3: ('C\'est confirmé ✅', ['Remplissage · Mardi 14:30', 'Rappel la veille par e-mail'], -1)}[step]
    items = ''.join(f'<div style="margin-top:18px;padding:28px 32px;border-radius:26px;font:600 40px J;{"background:"+NOIR+";color:#fff" if i == rows[2] else "background:"+FOND}">{x}</div>' for i, x in enumerate(rows[1]))
    return box(f'{lab("Institut Belle & Zen · réservation")}<div style="margin-top:14px;font:700 54px J">{rows[0]}</div>{items}')
def acompte():
    return box(f'{lab("Réservation")}<div style="margin-top:14px;font:700 52px J">Remplissage cils · 1 h</div><div style="margin-top:26px;display:flex;justify-content:space-between;font:600 40px J"><span>Acompte à la réservation</span><span>15 €</span></div><div style="margin-top:34px;padding:30px;border-radius:999px;background:{NOIR};color:#fff;text-align:center;font:700 40px J">Payer l\'acompte et réserver</div>')
def prix3():
    c = ''.join(f'<div style="flex:1;padding:34px 20px;border-radius:30px;background:{bg};text-align:center"><div style="font:700 34px J">{n}</div><div style="margin-top:10px;font:800 64px J;letter-spacing:-.03em">{p}</div><div style="font:500 26px J;color:{GRIS2}">TTC / mois</div></div>' for n, p, bg in [('Pro', '9,99 €', FOND), ('Pro+', '13,99 €', ROSEP), ('Ultra', '15,99 €', FOND)])
    return box(f'<div style="display:flex;gap:18px">{c}</div><div style="margin-top:30px;text-align:center;font:700 38px J">Sans commission · sans engagement</div>', w=920)
def calcul(a_txt, a_val, b_val):
    row = lambda l, v, hl=False: f'<div style="margin-top:22px;display:flex;justify-content:space-between;align-items:baseline;gap:30px"><span style="font:600 40px/1.2 J">{l}</span><span style="font:800 54px J;white-space:nowrap;{"background:linear-gradient(transparent 60%,"+ROSEV+" 60%)" if hl else ""}">{v}</span></div>'
    return box(f'{lab("Sur un an")}{row(a_txt, a_val)}{row("Gloova Pro à 9,99 €/mois", b_val, True)}')
def tampons(n=5, tot=6):
    c = ''.join(f'<div style="width:118px;height:118px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:54px;{"background:"+NOIR if i < n else "border:3px dashed #D8CFCB"}">{"<img src=\'"+FW+"\' style=\'height:56px\'>" if i < n else ("🎁" if i == tot - 1 else "")}</div>' for i in range(tot))
    return box(f'{lab("Carte de fidélité")}<div style="margin-top:14px;font:700 50px/1.2 J">Encore 1 visite avant ton soin offert</div><div style="margin-top:34px;display:flex;gap:18px;justify-content:space-between">{c}</div>')
def mini(title, lines, tag=None):
    t = f'<div style="padding:10px 22px;border-radius:999px;background:{ROSEP};color:{FRAMB};font:700 28px J">{tag}</div>' if tag else ''
    l = ''.join(f'<div style="margin-top:16px;font:500 40px/1.35 J;color:{GRIS2}">{x}</div>' for x in lines)
    return box(f'<div style="display:flex;justify-content:space-between;align-items:center;gap:20px"><div style="font:700 50px/1.15 J">{title}</div>{t}</div>{l}')
def mythe(m, r):
    return (f'<div style="width:880px;padding:40px 48px;border-radius:40px;background:#2C2C2E;color:#fff"><div style="font:700 30px J;letter-spacing:.12em;color:#ff8a8a">❌ MYTHE</div><div style="margin-top:14px;font:600 50px/1.2 J;text-decoration:line-through;text-decoration-color:rgba(255,138,138,.8)">{m}</div></div>'
            f'<div style="width:880px;padding:40px 48px;border-radius:40px;background:{ROSEV};color:{NOIR}"><div style="font:700 30px J;letter-spacing:.12em">✅ RÉALITÉ</div><div style="margin-top:14px;font:700 50px/1.2 J">{r}</div></div>')
def question(q):
    q = q.replace(' ?', '&nbsp;?')
    return f'<div style="width:900px;padding:56px 60px;border-radius:50px;background:#fff;color:{NOIR};text-align:center;font:800 78px/1.1 J;letter-spacing:-.03em;box-shadow:0 30px 80px rgba(0,0,0,.35)">{q}</div><div style="margin-top:10px;padding:22px 40px;border-radius:999px;background:{ROSEV};color:{NOIR};font:800 44px J">👇 réponds en commentaire</div>'
def ask(q, img, d=3.4, cap=None):
    return dict(type='card', d=d, html=question(q), img=PH + img, dim=.65, blur=10, top=700, cap=cap)

# ---------- les 57 vidéos ----------
V = {}
def v(n, slug, scenes, leg, epingle, son, serie):
    V[f'{n:02d}-{slug}'] = dict(scenes=scenes, leg=leg, epingle=epingle, son=son, serie=serie, n=n)

# Semaine 1
v(1, 'pire-retardataire', [
    big('« 5 min max » 😐', 1.6, 150, cap='ta cliente :'),
    chat('Julie', [(.3, 'in', 'j\'arrive dans 5 min !', '13:58'), (1.2, 'in', 'je me gare 🚗', '14:12'), (2.1, 'in', 'désolée, bouchons 😅', '14:31')], 3.4, 'RDV à 14:00'),
    big('14 h 40.', 1.3, 190, shake=True),
    photo('salon.jpg', 2.4, [nt(.4, 'Chloé', 'je suis devant pour 15 h 😊', time='14:41')], cap='et la suivante attend déjà 💀'),
    ask('Ta pire retardataire, c\'était combien ?', 'salon.jpg', 3.6)],
  '« 5 min max » 😐 Ta pire retardataire, c\'était combien ? #estheticienne #onglerie #institutdebeaute #pourtoi',
  'Nous on a entendu 45 minutes… et toi, ton record ?', 'son tendance humoristique', 'Ta pire…')
v(2, 'demo-15-secondes', [
    big('Ta cliente réserve en 15 secondes.', 1.8, 110),
    big('Sans t\'écrire.', 1.2, 150),
    card(resa(1), 2.4, cap='clic, prestation…'),
    card(resa(2), 2.4, cap='créneau…'),
    card(resa(3), 2.4, cap='confirmé ✅'),
    photo('lit-nuit.jpg', 2.4, [rdv(.4, 'Remplissage · Mardi 14:30', '23:04')], cap='zéro message à 23 h'),
    end('ongles-rose.jpg')],
  '15 secondes, chrono en main ⏱️ Tes clientes réservent comment, toi ? #estheticienne #prothesisteongulaire #agenda #pourtoi',
  'Commente AGENDA et je te dis comment tester gratuitement.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(3, 'mythe-outil-clientes', [
    big('Ton outil de réservation ne t\'amène pas de clientes.', 2.2, 100),
    card(mythe('La plateforme remplit mon agenda', 'Tes avis Google et le bouche-à-oreille amènent les clientes'), 3.6, bg=NOIR, top=600, fic=None),
    card(mini('Avis Google ⭐ 4,9', ['« Super accueil, je recommande »', '→ elle clique sur « Réserver »'], 'Exemple'), 2.6, cap='elle te trouve sur Google…'),
    photo('salon.jpg', 2.4, [rdv(.4, 'Nouvelle cliente · Soin visage')], cap='et ton agenda la reçoit ✅'),
    big('L\'outil reçoit. Il n\'invente pas.', 1.8, 110),
    end('salon.jpg')],
  'On te l\'a déjà vendu, le « on remplit ton agenda » ? 😅 #estheticienne #coiffure #independante #pourtoi',
  'Tes nouvelles clientes te trouvent comment, en vrai ?', 'fond sonore discret tendance', 'Mythe vs réalité')
# Semaine 2
v(4, 'pire-lapin', [
    big('Elle n\'est jamais venue.', 1.8, 130),
    big('Pose complète. 2 h bloquées.', 1.8, 120),
    chat('Inès', [(.3, 'out', 'Coucou, je t\'attends 😊', '10:15'), (1.3, 'out', 'Tu viens toujours ?', '10:40')], 2.8, 'RDV à 10:00', cap='zéro message.'),
    counter('fauteuil.jpg', 0, 2, '{} h', 'bloquées pour rien', 2.2),
    ask('Ton pire lapin, c\'était quoi ?', 'fauteuil.jpg', 3.6)],
  '2 h bloquées pour rien 😭 Ton pire rendez-vous manqué ? #onglerie #prothesisteongulaire #cils #pourtoi',
  'Le pire qu\'on nous a raconté : la cliente qui dormait. Et toi ?', 'son tendance « tristesse drôle »', 'Ta pire…')
v(5, 'pov-23h', [
    photo('tel-lit.jpg', 2.4, clock='23:04', cap='POV : il est 23 h 04.'),
    chat('Sarah', [(.3, 'in', 'Coucou, tu as une place demain ? 🙏', '23:04')], 2.4, cap='POV cliente :'),
    photo('lit-nuit.jpg', 3.0, [rdv(.5, 'Sarah · Demain 10:00 · Soin visage', '23:05')], cap='POV pro : tu dors 😴'),
    big('Elle réserve. Tu dors. C\'est tout.', 1.8, 110),
    end('lit-nuit.jpg')],
  'Tu réponds encore aux messages à 23 h ? 🌙 #estheticienne #domicile #agenda #pourtoi',
  'Commente AGENDA si tu veux arrêter les messages du soir.', 'son tendance nuit / notification', 'POV cliente / POV pro')
v(6, 'prix-plus-de-50', [
    big('Tu paies plus de 50 € par mois pour ton agenda ?', 2.2, 100),
    big('Juste pour un agenda ? 🤔', 1.4, 110),
    card(prix3(), 3.4, cap='chez Gloova :', fic=None),
    big('Sans commission. Sans engagement.', 1.8, 100),
    big('Un agenda ne devrait pas coûter une journée de travail.', 2.2, 90),
    end('soin1.jpg')],
  'Combien tu paies, toi, pour ton outil de réservation ? 💸 #estheticienne #coiffure #reservationenligne #pourtoi',
  'Dis-moi ton prix mensuel, je te dis ce que ça donne chez nous.', 'voix off seule (texte à l\'écran)', 'Prix et réponses')
# Semaine 3
v(7, 'pire-annulation', [
    chat('Manon', [(.4, 'in', 'Désolée, je peux pas venir 😕', '13:50')], 2.6, 'RDV à 14:00', cap='10 minutes avant :'),
    big('10 minutes avant. 😤', 1.4, 140, shake=True),
    big('Et le créneau reste vide. 🫠', 1.8, 120, img='fauteuil.jpg'),
    ask('Ton annulation la plus tardive, c\'était quand ?', 'fauteuil.jpg', 3.6)],
  '10 minutes avant 😤 Record à battre ? #estheticienne #onglerie #institutdebeaute #pourtoi',
  'Certaines ont mis l\'acompte après ça. Toi, tu oses ?', 'son tendance « déception »', 'Ta pire…')
v(8, 'demo-acompte', [
    big('L\'acompte qui arrête les lapins.', 1.8, 120),
    screen('16', 2.8, cap='tu l\'actives sur la prestation'),
    card(acompte(), 2.8, cap='ta cliente paie en réservant'),
    photo('cils-pose.jpg', 2.4, [nt(.4, 'Acompte reçu', 'Emma · Remplissage cils · 15 €', 'gloova')], cap='elle a payé. elle viendra.'),
    big('Pro+ et Ultra', 1.2, 120),
    end('cils-pose.jpg')],
  'Acompte ou pas acompte, toi ? 👀 #estheticienne #cils #acompte #pourtoi',
  'Commente ACOMPTE et je t\'explique comment ça marche.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(9, 'mythe-acompte', [
    big('« L\'acompte va faire fuir mes clientes »', 2.0, 100),
    big('Faux.', 1.2, 200, shake=True),
    card(acompte(), 2.6, cap='la réservation reste simple'),
    card(mythe('L\'acompte fait fuir les clientes', 'Il fait fuir les rendez-vous manqués'), 3.4, bg=NOIR, top=600, fic=None),
    end('soin2.jpg')],
  'Tu as osé mettre l\'acompte, toi ? #estheticienne #onglerie #independante #pourtoi',
  'Avant/après acompte chez toi, ça a changé quoi ?', 'fond sonore discret', 'Mythe vs réalité')
# Semaine 4
v(10, 'pire-dimanche', [
    photo('tel-lit.jpg', 2.6, [nt(.5, 'Léa', 'coucou t\'as une place mardi ? 🙏', time='21:02')], clock='21:02', cap='dimanche. 21 h. ton film.', fic=F),
    photo('tel-lit.jpg', 2.0, [nt(.2, 'Chloé', 'et jeudi c\'est possible ?', time='21:09'), nt(.8, 'Inès', 'tu fais les cils ?', time='21:15')], stack=True, cap='encore…'),
    ask('Tu réponds encore aux messages clientes le dimanche ?', 'tel-lit.jpg', 3.6)],
  'Le dimanche, tu décroches ou pas ? 🛋️ #estheticienne #domicile #bienetre #pourtoi',
  'Team je réponds ou team je laisse pour lundi ?', 'son tendance « week-end »', 'Ta pire…')
v(11, 'pov-sans-telecharger', [
    big('POV : ta cliente veut réserver.', 1.8, 110),
    card(box(f'<div style="text-align:center;font:700 50px/1.25 J">Télécharge l\'application pour réserver</div><div style="margin-top:30px;padding:28px;border-radius:999px;background:#007AFF;color:#fff;text-align:center;font:700 40px J">Télécharger</div>'), 2.2, cap='« télécharge l\'app pour réserver »'),
    big('*elle ferme* 🙃', 1.3, 120),
    card(resa(2), 2.6, cap='ou : tes créneaux, direct'),
    card(resa(3), 2.0, cap='réservé en 3 clics ✅'),
    end('ongles-rose.jpg')],
  'Tes clientes voient tes créneaux en un clic, toi ? #estheticienne #onglerie #reservation #pourtoi',
  'Commente LIEN et je te montre à quoi ressemble une page de réservation.', 'fond sonore discret', 'POV cliente / POV pro')
v(12, 'prix-augmentation', [
    big('Ton outil t\'a déjà augmenté sans prévenir ?', 2.0, 110),
    big('+5 € par-ci…', 1.2, 130), big('un pack SMS par-là… 😬', 1.4, 120),
    card(prix3(), 3.2, cap='chez Gloova, les prix sont affichés', fic=None),
    big('Abonnement + SMS + options : fais le calcul.', 2.2, 90),
    end('soin1.jpg')],
  'Raconte-nous comment tu as découvert ton augmentation 😅 #estheticienne #coiffure #independante #pourtoi',
  'Ton outil te coûte combien, tout compris, en vrai ?', 'fond sonore discret', 'Prix et réponses')
# Semaine 5
v(13, 'pire-jour-vide', [
    big('Mardi. Zéro rendez-vous.', 1.8, 130),
    big('🦗', 1.4, 260, img='fauteuil.jpg', cap='le calme plat'),
    counter('fauteuil.jpg', 100, 0, '{} %', 'de ton mardi rempli', 2.2, color='#ffffff'),
    ask('Quel jour ton agenda est le plus vide ?', 'fauteuil.jpg', 3.6)],
  'Le mardi vide, on connaît 😅 Et toi, ton jour creux ? #estheticienne #coiffure #agenda #pourtoi',
  'Mardi, mercredi ? Dis-nous ton jour le plus calme.', 'son tendance « vide » drôle', 'Ta pire…')
v(14, 'demo-jours-creux', [
    big('Ton agenda sait quel jour tu perds de l\'argent.', 2.2, 100),
    screen('18', 3.2, cap='tes jours calmes, en un coup d\'œil'),
    big('Tu les vois. Tu peux les remplir.', 1.8, 110),
    screen('17', 2.6, cap='et tes prestations qui rapportent'),
    end('mousse.jpg')],
  'Tu sais quel jour te rapporte le moins ? 📊 #estheticienne #institutdebeaute #statistiques #pourtoi',
  'Commente STATS et je t\'explique ce que tu peux voir.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(15, 'mythe-gratuit', [
    big('Gratuit… mais à quel prix ?', 1.8, 120),
    card(mini('Ta méthode « gratuite »', ['📒 agenda papier', '💬 messages jour et nuit', '📞 rappels à la main']), 2.8, cap='papier + messages + rappels…', fic=None),
    big('= des soirées entières.', 1.4, 120),
    screen('25', 2.8, cap='les rappels partent tout seuls'),
    big('Le gratuit qui te coûte tes soirées n\'est pas gratuit.', 2.2, 90),
    end('lit-nuit.jpg')],
  'Tu gères encore tout à la main ? ✍️ #estheticienne #domicile #independante #pourtoi',
  'Ce qui te prend le plus de temps : les messages ou les rappels ?', 'fond sonore discret', 'Mythe vs réalité')
# Semaine 6
v(16, 'pire-vite-fait', [
    big('« Juste une petite dépose, vite fait »', 2.0, 100),
    counter('vernis.jpg', 0, 20, '{} min', 'de « vite fait »', 2.4),
    big('Tout l\'après-midi glisse. 💀', 1.6, 110),
    ask('Ton record de retard à cause d\'un « vite fait » ?', 'vernis.jpg', 3.6)],
  '« Vite fait » 😂 Ton record de retard à cause d\'un « vite fait » ? #onglerie #prothesisteongulaire #estheticienne #pourtoi',
  'Avec les durées par prestation, la dépose se réserve avec la pose. Tu fais comment, toi ?', 'son tendance humoristique', 'Ta pire…')
v(17, 'pov-google', [
    big('POV : une nouvelle cliente te cherche sur Google.', 2.2, 100),
    card(mini('Institut Belle & Zen ⭐ 4,9', ['120 avis · ouvert', 'Réserver en ligne →'], 'Exemple'), 2.6, cap='elle voit tes avis…'),
    card(resa(2), 2.2, cap='elle réserve'),
    photo('salon.jpg', 2.4, [rdv(.4, 'Nouvelle cliente · Mercredi 9:00')], cap='tu reçois ✅'),
    end('salon.jpg')],
  'Ta fiche Google est à jour, toi ? 📍 #estheticienne #coiffure #avisgoogle #pourtoi',
  'Tes clientes te disent qu\'elles t\'ont trouvée comment ?', 'fond sonore discret', 'POV cliente / POV pro')
v(18, 'prix-excessif', [
    big('« Plus de 50 € par mois, c\'est normal »', 2.0, 100),
    big('D\'accord… si.', 1.3, 140),
    big('Si l\'outil te fait gagner du temps tous les jours.', 2.0, 100),
    big('Si c\'est juste un agenda : non.', 1.6, 110),
    card(prix3(), 3.0, cap='9,99 €, et il travaille pour toi', fic=None),
    end('soin2.jpg')],
  'Plus de 50 € pour un agenda, tu trouves ça normal ? 💬 #estheticienne #independante #agenda #pourtoi',
  'C\'est quoi la fonction qui te fait gagner le plus de temps ?', 'fond sonore discret', 'Prix et réponses')
# Semaine 7
v(19, 'pire-23h-coiffure', [
    photo('tel-lit.jpg', 2.6, [nt(.5, 'Camille', 'tu peux me prendre demain ? ✂️', time='23:12')], clock='23:12', cap='23 h 12.', fic=F),
    ask('Coiffeuses, vous répondez encore à 23 h ?', 'coiffure.jpg', 3.6),
    photo('coiffure.jpg', 2.4, [rdv(.4, 'Camille · Coupe brushing · Demain 9:30', '23:13')], cap='ou alors elle réserve sans toi 🌙'),
    end('coiffure.jpg')],
  'La coupe de demain se réserve ce soir… sans toi 🌙 #coiffure #coiffeuse #domicile #pourtoi',
  'Ton heure limite pour répondre aux clientes, c\'est laquelle ?', 'son tendance nuit', 'Ta pire…')
v(20, 'demo-liste-attente', [
    big('Un créneau se libère.', 1.4, 130),
    photo('cils.jpg', 2.2, [nt(.3, 'Annulation', 'Léa · Jeudi 15:00', 'gloova')], cap='une annulation…'),
    screen('22', 3.0, cap='ta liste d\'attente le propose'),
    photo('cils.jpg', 2.4, [rdv(.3, 'Emma · Jeudi 15:00 (liste d\'attente)')], cap='il est repris 🙌'),
    big('Zéro trou dans l\'agenda.', 1.6, 120),
    end('cils.jpg')],
  'Tu as une liste d\'attente, toi ? ⏳ #estheticienne #cils #agenda #pourtoi',
  'Commente ATTENTE et je t\'explique le principe.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(21, 'mythe-changer-outil', [
    big('Changer d\'outil ne fait pas perdre tes clientes.', 2.2, 100),
    card(mythe('Je change d\'outil, je perds tout', 'Tu importes ton fichier clientes'), 3.4, bg=NOIR, top=600, fic=None),
    screen('10', 2.6, cap='tes fiches clientes te suivent'),
    screen('15', 2.4, cap='on installe tes prestations avec toi'),
    end('salon.jpg')],
  'La peur de changer d\'outil, tu connais ? 😅 #estheticienne #reservationenligne #independante #pourtoi',
  'Ce qui te retiendrait de changer d\'outil, c\'est quoi ?', 'fond sonore discret', 'Mythe vs réalité')
# Semaine 8
v(22, 'pire-consignes', [
    big('Elle arrive avec du mascara.', 1.8, 120),
    big('Pour une pose de cils. 😭', 1.6, 120, shake=True),
    chat('Zoé', [(.4, 'in', 'ah j\'avais pas vu 🙈')], 2.2, 'en cabine'),
    ask('Ta pire cliente « j\'avais pas vu » ?', 'cils-pose.jpg', 3.6)],
  '« J\'avais pas vu » 😭 Ton pire cas ? #cils #extensiondecils #estheticienne #pourtoi',
  'Tu envoies quoi, toi, avant un soin ? Les consignes par message, sur le site… ?', 'son tendance humoristique', 'Ta pire…')
v(23, 'pov-allergie', [
    big('Ta cliente a une allergie.', 1.6, 120),
    big('Tu le sais avant le soin.', 1.6, 120),
    screen('08', 2.8, cap='POV cliente : elle l\'indique en réservant'),
    screen('07', 2.8, cap='POV pro : l\'alerte est sur le rendez-vous'),
    end('soin2.jpg')],
  'Tu découvres les allergies quand, toi ? ⚠️ #estheticienne #institutdebeaute #securite #pourtoi',
  'Commente FICHE et je te montre ce qu\'on peut noter sur une fiche cliente.', 'fond sonore discret', 'POV cliente / POV pro')
v(24, 'prix-contente', [
    big('« Je suis contente de mon outil »', 1.8, 110),
    big('Garde-le. Mais fais ce test 👇', 1.6, 110),
    big('Tes clientes voient tes créneaux en un clic ?', 2.0, 100),
    card(resa(2), 2.6, cap='sur ton lien, tout de suite'),
    big('Un bon prix ne sert à rien si elles abandonnent avant.', 2.2, 90),
    end('ongles-rose.jpg')],
  'Ton lien de réservation, il montre tes créneaux direct ? 🔗 #estheticienne #onglerie #reservation #pourtoi',
  'Tes clientes réservent depuis ton lien ou elles t\'écrivent encore ?', 'fond sonore discret', 'Prix et réponses')
# Semaine 9
v(25, 'pire-samedi', [
    photo('manucure-bague.jpg', 3.4, [nt(.3, 'Sarah', 'tu as une place samedi ?'), nt(.8, 'Julie', 'samedi c\'est possible ?'), nt(1.2, 'Inès', 'une petite place samedi 🙏'), nt(1.6, 'Manon', 'samedi matin ?'), nt(1.9, 'Léa', 'et samedi aprem ?'), nt(2.2, 'Chloé', 'samedi ?? 😭')], stack=True, cap='samedi complet. et :'),
    big('12 messages. 💀', 1.4, 140, shake=True),
    ask('Ton samedi le plus chargé, c\'était comment ?', 'manucure-bague.jpg', 3.6)],
  'Le samedi, c\'est la guerre ou c\'est calme chez toi ? 💅 #onglerie #coiffure #estheticienne #pourtoi',
  'Commente SAMEDI si tes samedis sont pleins 3 semaines à l\'avance.', 'son tendance « rush »', 'Ta pire…')
v(26, 'demo-carte-cadeau', [
    big('Une carte cadeau vendue pendant ton soin.', 2.0, 100),
    screen('24', 3.0, cap='tes cartes cadeaux en ligne'),
    photo('soin1.jpg', 2.4, [nt(.4, 'Carte cadeau vendue', 'Pour Marie · 50 € · payé en ligne', 'gloova')], cap='tu vends même quand tu ne réponds pas'),
    big('Pro+ et Ultra', 1.2, 120),
    end('soin1.jpg')],
  'Tu vends des cartes cadeaux en ligne, toi ? 🎁 #estheticienne #institutdebeaute #cartecadeau #pourtoi',
  'Commente CADEAU et je t\'explique comment ça marche.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(27, 'mythe-plateforme-visible', [
    big('Être sur une plateforme ne te rend pas visible.', 2.2, 100),
    card(mini('Ce qui te rend visible', ['📍 ta fiche Google', '⭐ tes avis', '🔗 ton lien partout']), 3.0, cap='la vraie visibilité :', fic=None),
    screen('14', 2.6, cap='ton lien : bio, Google, story…'),
    end('salon.jpg')],
  'Ton lien de réservation est où, toi ? 📍 #estheticienne #independante #visibilite #pourtoi',
  'Bio Insta, fiche Google, WhatsApp : tu l\'as mis partout ?', 'fond sonore discret', 'Mythe vs réalité')
# Semaine 10
v(28, 'pire-negocie', [
    chat('Clara', [(.4, 'in', 'tu peux pas me faire un prix ? 🥺'), (1.4, 'in', 'juste pour moi 😇')], 2.8, 'cliente'),
    ask('La négociation de dernière minute, ton pire cas ?', 'ongles-rose.jpg', 3.6)],
  '« Juste pour moi » 😅 Tu réponds quoi, toi ? #estheticienne #onglerie #independante #pourtoi',
  'Team prix affiché = prix payé, ou team je fais un geste ?', 'son tendance humoristique', 'Ta pire…')
v(29, 'pov-rappel', [
    big('POV : demain, elle a rendez-vous.', 1.8, 110),
    photo('tel-lit.jpg', 2.6, [nt(.4, 'Institut Belle & Zen', 'Rappel : demain 10:00 · Soin visage', time='e-mail')], cap='POV cliente : le rappel arrive la veille'),
    screen('25', 2.6, cap='POV pro : tu n\'as rien fait'),
    big('Le rappel part tout seul. ✅', 1.6, 120),
    end('mousse.jpg')],
  'Tu envoies tes rappels à la main, toi ? 📩 #estheticienne #coiffure #agenda #pourtoi',
  'Commente RAPPEL et je t\'explique les rappels automatiques.', 'fond sonore discret', 'POV cliente / POV pro')
v(30, 'prix-calcul-annuel', [
    big('50 € par mois = 600 € par an.', 1.8, 110),
    card(calcul('Un outil à 50 €/mois', '600 €', '119,88 €'), 3.4, cap='fais le calcul :', fic=None),
    big('La différence : un beau mois de produits. 💸', 2.0, 100),
    end('vernis.jpg')],
  'Le calcul qui fait mal 💸 Ton outil te coûte combien par an ? #estheticienne #reservationenligne #independante #pourtoi',
  'Dis-moi ton prix mensuel, je te fais le calcul annuel.', 'fond sonore discret', 'Prix et réponses')
# Semaine 11
v(31, 'pire-stock', [
    big('Tu ouvres le tiroir.', 1.4, 130),
    big('Il n\'y a plus de gel. 😱', 1.6, 130, shake=True, img='vernis.jpg'),
    ask('Ta pire rupture de stock en plein rendez-vous ?', 'vernis.jpg', 3.6)],
  'La rupture au pire moment 😱 Ton pire cas ? #onglerie #prothesisteongulaire #estheticienne #pourtoi',
  'Tu suis ton stock comment, toi ? Cahier, tête, outil ?', 'son tendance « panique drôle »', 'Ta pire…')
v(32, 'demo-stock', [
    big('Ton stock te prévient avant la rupture.', 1.8, 110),
    screen('23', 3.2, cap='il se met à jour tout seul'),
    photo('vernis.jpg', 2.4, [nt(.4, 'Stock bas', 'Gel de construction · 2 restants', 'gloova')], cap='et il te prévient ⚠️'),
    big('Tu sais quoi commander, et quand.', 1.8, 100),
    end('vernis.jpg')],
  'Tu sais ce qu\'il te reste en stock, là, maintenant ? 📦 #estheticienne #institutdebeaute #stock #pourtoi',
  'Commente STOCK et je t\'explique le suivi.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(33, 'mythe-stats', [
    big('« Les statistiques, c\'est pour les gros salons »', 2.0, 100),
    big('Même seule, tes chiffres te parlent.', 1.8, 110),
    screen('18', 3.0, cap='ton jour creux'),
    screen('17', 2.6, cap='ce qui te rapporte vraiment'),
    end('mousse.jpg')],
  'Ta prestation la plus rentable, tu la connais ? 📊 #estheticienne #independante #statistiques #pourtoi',
  'Commente STATS si tu veux voir ce que ça donne.', 'fond sonore discret', 'Mythe vs réalité')
# Semaine 12
v(34, 'pire-nouvelle-lapin', [
    big('Nouvelle cliente.', 1.3, 140),
    big('Elle pose un lapin. 😤', 1.6, 130, shake=True),
    chat('Nina', [(.3, 'out', 'Bonjour, je vous attends pour 14 h 😊', '14:10'), (1.3, 'out', 'Vous venez toujours ?', '14:30')], 2.6, 'nouvelle cliente', cap='1re visite… jamais venue'),
    ask('Ça t\'est arrivé combien de fois ?', 'cils.jpg', 3.6)],
  'La nouvelle qui ne vient pas 😤 Tu mets l\'acompte aux nouvelles, toi ? #estheticienne #cils #onglerie #pourtoi',
  'Acompte pour les nouvelles clientes : oui ou non ?', 'son tendance « déception »', 'Ta pire…')
v(35, 'pov-vitrine', [
    big('POV : elle découvre ton institut.', 1.8, 110),
    screen('14', 3.0, cap='tes prestations, tes tarifs, tes photos'),
    card(resa(3), 2.2, cap='elle réserve dans la foulée'),
    photo('soin1.jpg', 2.4, [rdv(.4, 'Nouvelle cliente · Vendredi 11:00')], cap='et toi, tu reçois ✨'),
    end('soin1.jpg')],
  'Ta page de réservation donne envie, toi ? ✨ #estheticienne #institutdebeaute #vitrine #pourtoi',
  'Commente VITRINE et je te montre à quoi ça ressemble.', 'fond sonore discret', 'POV cliente / POV pro')
v(36, 'prix-amene-clientes', [
    big('« Ça amène des clientes ? »', 1.6, 120),
    big('Réponse honnête : non.', 1.6, 130),
    big('Aucun outil n\'amène de clientes.', 1.8, 110),
    card(mini('Ce qui amène des clientes', ['⭐ tes avis Google', '💬 le bouche-à-oreille']), 2.6, fic=None),
    photo('salon.jpg', 2.4, [rdv(.4, 'Nouvelle cliente · Samedi 10:00')], cap='l\'outil reçoit. toi, tu fidélises.'),
    end('salon.jpg')],
  'On te l\'a promis, toi, les clientes « offertes » ? 😅 #estheticienne #independante #avisgoogle #pourtoi',
  'Tes clientes viennent d\'où, en vrai ? Google, Insta, bouche-à-oreille ?', 'fond sonore discret', 'Prix et réponses')
# Semaine 13
v(37, 'pire-vacances', [
    photo('plage.jpg', 2.8, [nt(.4, 'Sarah', 'tu as une place lundi ? 🙏'), nt(1.0, 'Julie', 'tu rentres quand ?'), nt(1.5, 'Emma', 'coucou, une place cette semaine ?')], stack=True, cap='tu pars en vacances.'),
    big('Les messages continuent. 🙃', 1.6, 120),
    ask('Tes vacances, tu les protèges comment ?', 'plage.jpg', 3.6)],
  'Vacances ou pas, les réservations continuent 🌴 #estheticienne #domicile #vacances #pourtoi',
  'Avec les fermetures dans l\'agenda, tes clientes voient tes dates. Tu fais comment, toi ?', 'son tendance « vacances »', 'Ta pire…')
v(38, 'demo-fermetures', [
    big('Tes congés sont dans ton agenda.', 1.8, 110),
    screen('21', 3.0, cap='tu poses tes fermetures'),
    big('Tes clientes réservent avant ou après. Pas pendant.', 2.2, 95),
    photo('plage.jpg', 2.2, cap='zéro demande pendant tes vacances 🏖️'),
    end('plage.jpg')],
  'Tu fermes quand, toi, cette année ? 🏖️ #estheticienne #coiffure #agenda #pourtoi',
  'Commente CONGÉS et je t\'explique les fermetures.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(39, 'mythe-trop-petite', [
    big('« Je suis trop petite pour un logiciel »', 1.8, 110),
    big('C\'est l\'inverse.', 1.4, 140),
    card(mini('Seule, tu es…', ['la réceptionniste', 'la comptable', 'et la pro 💪']), 2.8, fic=None),
    screen('12', 2.6, cap='l\'outil fait la réception'),
    end('soin2.jpg')],
  'Seule à tout gérer, tu connais ? 💪 #estheticienne #independante #domicile #pourtoi',
  'Tu fais tout toute seule ou tu as de l\'aide ?', 'fond sonore discret', 'Mythe vs réalité')
# Semaine 14
v(40, 'pire-retard-massage', [
    big('Massage de 60 minutes.', 1.4, 130),
    chat('Lucie', [(.4, 'in', 'j\'arrive, 25 min de retard 😬', '10:05')], 2.4, 'RDV à 10:00'),
    big('🤯', 1.2, 300, shake=True),
    ask('Tu raccourcis le soin ou tu décales tout ?', 'massage.jpg', 3.6)],
  'Le retard qui casse toute la journée 😮‍💨 Tu fais quoi, toi ? #massage #bienetre #estheticienne #pourtoi',
  'Team je raccourcis ou team je décale ?', 'son tendance « dilemme »', 'Ta pire…')
v(41, 'pov-cure', [
    big('POV : elle achète une cure de 5 soins.', 1.8, 110),
    card(mini('Cure 5 soins visage', ['payée en ligne', 'séances restantes : 5'], 'Forfait'), 2.6, cap='POV cliente : elle paie sa cure'),
    card(mini('Cure 5 soins visage', ['séance 3 sur 5 ✅', 'séances restantes : 2'], 'Forfait'), 2.6, cap='POV pro : les séances se décomptent'),
    big('Zéro carnet à tamponner.', 1.6, 120),
    end('massage.jpg')],
  'Tu vends des cures et forfaits, toi ? 🎟️ #estheticienne #massage #forfait #pourtoi',
  'Commente CURE et je t\'explique les forfaits.', 'fond sonore discret', 'POV cliente / POV pro')
v(42, 'prix-grosse-plateforme', [
    big('« Je suis sur une grosse plateforme, ça marche »', 2.0, 100),
    big('Tant mieux. 👍', 1.3, 140),
    big('Mais tes nouvelles clientes, elles te trouvent comment ?', 2.2, 95),
    card(mini('Institut Belle & Zen ⭐ 4,9', ['120 avis Google', 'Réserver en ligne →'], 'Exemple'), 2.6, cap='souvent : via tes avis Google'),
    end('salon.jpg')],
  'Tes nouvelles clientes, elles t\'ont trouvée comment ? 👀 #estheticienne #reservationenligne #avisgoogle #pourtoi',
  'Demande à tes prochaines nouvelles clientes, tu verras.', 'fond sonore discret', 'Prix et réponses')
# Semaine 15
v(43, 'pire-lundi', [
    photo('salon.jpg', 2.2, clock='8:00', cap='lundi. 8 h. tu ouvres ton agenda.'),
    screen('05', 2.8, cap='ta semaine ressemble à ça ?'),
    ask('Ta semaine se remplit quand, toi ?', 'salon.jpg', 3.6)],
  'Le lundi matin, ton agenda il ressemble à quoi ? 📅 #estheticienne #coiffure #agenda #pourtoi',
  'Commente LUNDI si ta semaine est déjà pleine.', 'son tendance « lundi »', 'Ta pire…')
v(44, 'demo-fidelite', [
    big('Sa 5e visite.', 1.3, 140),
    card(tampons(5, 6), 3.0, cap='un tampon à chaque visite'),
    big('La suivante : offerte. 🎁', 1.6, 120),
    big('Zéro carte papier perdue.', 1.6, 120),
    end('ongles-rose.jpg')],
  'Carte papier ou fidélité dans l\'agenda, toi ? ⭐ #estheticienne #onglerie #fidelite #pourtoi',
  'Commente FIDÉLITÉ et je t\'explique les cartes de fidélité.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(45, 'mythe-sms', [
    big('Les rappels SMS… vraiment indispensables ?', 2.0, 100),
    card(mythe('Sans SMS, mes clientes oublient', 'Le rappel e-mail est inclus. Les SMS, en option.'), 3.4, bg=NOIR, top=600, fic=None),
    photo('tel-lit.jpg', 2.4, [nt(.4, 'Institut Belle & Zen', 'Rappel : demain 14:30 · Remplissage', time='e-mail')], cap='confirmation + rappel par e-mail'),
    end('mousse.jpg')],
  'Tes clientes lisent les SMS ou les e-mails, toi ? 📩 #estheticienne #independante #agenda #pourtoi',
  'Tes clientes lisent plutôt les SMS ou les e-mails ?', 'fond sonore discret', 'Mythe vs réalité')
# Semaine 16
v(46, 'pire-change-avis', [
    chat('Anaïs', [(.3, 'in', 'finalement je prends une manucure'), (1.1, 'in', 'non attends, plutôt semi-permanent'), (1.9, 'in', 'ou une pose complète ? 😅')], 3.0),
    big('3 fois. 🙃', 1.3, 160, shake=True),
    ask('Ton record de changements avant le rendez-vous ?', 'ongles-rose.jpg', 3.6)],
  '« Finalement je vais prendre autre chose » 😅 Ton record ? #estheticienne #onglerie #coiffure #pourtoi',
  'Avec la réservation en ligne, elle modifie elle-même. Tu gères ça comment, toi ?', 'son tendance humoristique', 'Ta pire…')
v(47, 'pov-boutique', [
    big('POV : elle veut ton huile après le soin.', 1.8, 110),
    card(mini('Huile sèche réparatrice', ['click & collect', 'à récupérer à ton prochain rendez-vous'], 'Boutique'), 2.6, cap='POV cliente : elle commande en ligne'),
    photo('mousse.jpg', 2.4, [nt(.4, 'Nouvelle commande', 'Huile sèche · à préparer', 'gloova')], cap='POV pro : tu prépares, le stock suit'),
    big('Tu vends sans y penser.', 1.6, 120),
    end('mousse.jpg')],
  'Tu vends des produits, toi ? 🧴 #estheticienne #institutdebeaute #boutique #pourtoi',
  'Commente BOUTIQUE et je t\'explique le click & collect.', 'fond sonore discret', 'POV cliente / POV pro')
v(48, 'prix-android', [
    big('« C\'est sur Android ? »', 1.6, 120),
    big('Oui, depuis ton navigateur. 📱', 1.8, 110),
    screen('02', 2.8, cap='agenda, rendez-vous, fiches…'),
    big('App iPhone et iPad. Android : sans rien installer.', 2.2, 95),
    end('tel.jpg')],
  'Tu es team iPhone ou Android ? 📱 #estheticienne #android #agenda #pourtoi',
  'Commente ANDROID si tu veux tester depuis ton téléphone.', 'fond sonore discret', 'Prix et réponses')
# Semaine 17
v(49, 'pire-samedi-soir', [
    photo('tel-lit.jpg', 2.6, [nt(.5, 'Margaux', 'tu peux me prendre là, maintenant ? 🙏', time='19:02')], clock='19:02', cap='samedi. 19 h.', fic=F),
    big('… maintenant ? 😶', 1.4, 130),
    ask('La demande impossible du samedi soir, ton pire cas ?', 'tel-lit.jpg', 3.6)],
  'Le samedi soir, on te demande quoi, toi ? 🌙 #estheticienne #onglerie #domicile #pourtoi',
  'Avec la réservation en ligne, elle voit tes vrais créneaux. Tu réponds quoi, toi ?', 'son tendance « samedi soir »', 'Ta pire…')
v(50, 'demo-equipe', [
    big('3 pros. 1 agenda. Zéro double réservation.', 2.0, 100),
    screen('19', 3.0, cap='chacune ses horaires'),
    screen('05', 2.6, cap='tout le monde voit tout'),
    end('coiffure.jpg')],
  'Tu travailles seule ou en équipe ? 👥 #coiffure #institutdebeaute #equipe #pourtoi',
  'Commente ÉQUIPE si vous êtes plusieurs dans ton salon.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(51, 'mythe-compliqué', [
    big('« Je suis pas douée en informatique »', 1.8, 110),
    big('Parfait : on installe avec toi.', 1.8, 110),
    screen('01d', 2.6, cap='tu donnes tes prestations'),
    screen('01e', 2.6, cap='et c\'est prêt ✅'),
    end('soin1.jpg')],
  'La technique, ça te fait peur ou pas ? 💻 #estheticienne #independante #debutante #pourtoi',
  'Commente GO et je t\'explique comment démarrer gratuitement.', 'fond sonore discret', 'Mythe vs réalité')
# Semaine 18
v(52, 'pire-avance', [
    big('Elle arrive 30 minutes en avance.', 1.8, 110),
    big('Pendant ton soin. 😅', 1.4, 130, img='soin2.jpg'),
    ask('En avance ou en retard, tu préfères quoi ?', 'soin2.jpg', 3.6)],
  'En avance ou en retard, tu préfères quoi ? 😅 #estheticienne #massage #institutdebeaute #pourtoi',
  'Team avance ou team retard ?', 'son tendance humoristique', 'Ta pire…')
v(53, 'pov-avis', [
    big('POV : elle vient de sortir de son soin.', 1.8, 110),
    big('Elle est ravie. ✨', 1.4, 130, img='masque.jpg'),
    big('C\'est LE moment de demander un avis.', 1.8, 110),
    card(mini('⭐⭐⭐⭐⭐', ['« Super moment, je reviens ! »'], 'Exemple'), 2.4),
    big('Plus d\'avis = plus de nouvelles clientes.', 1.8, 100),
    end('masque.jpg')],
  'Tu demandes des avis à tes clientes, toi ? ⭐ #estheticienne #avisgoogle #independante #pourtoi',
  'Tu demandes ton avis à quel moment, toi ?', 'fond sonore discret', 'POV cliente / POV pro')
v(54, 'prix-3-prix', [
    big('9,99 €. 13,99 €. 15,99 €.', 1.8, 110),
    big('C\'est tout.', 1.2, 150),
    card(prix3(), 3.2, fic=None),
    big('L\'acompte arrive dès Pro+.', 1.6, 110),
    end('soin1.jpg')],
  'Tu paies combien, toi, pour ton agenda ? 💸 #estheticienne #coiffure #agenda #pourtoi',
  'Commente PRIX et je te dis quelle formule te convient.', 'fond sonore discret', 'Prix et réponses')
# Semaine 19
v(55, 'bilan-galere', [
    big('Ta plus grosse galère d\'agenda en ce moment ?', 2.0, 100),
    card(mini('On en parle :', ['🐰 les lapins', '💬 les messages', '🦗 les jours creux', '💸 les prix']), 2.8, fic=None),
    ask('On cherche des solutions ensemble.', 'salon.jpg', 3.6)],
  'On fait le bilan entre pros 💬 Ta plus grosse galère du moment ? #estheticienne #independante #agenda #pourtoi',
  'Dis-nous ta galère, on répond à tout le monde cette semaine.', 'son tendance « discussion »', 'Ta pire…')
v(56, 'demo-premier-rdv', [
    big('Ton premier rendez-vous reçu en ligne.', 1.8, 110),
    screen('01e', 2.4, cap='compte créé'),
    screen('14', 2.4, cap='lien partagé'),
    photo('soin1.jpg', 2.6, [rdv(.4, 'Premier rendez-vous en ligne 🎉')], cap='et là…'),
    big('C\'est là que tout commence. ✨', 1.6, 110),
    end('soin1.jpg')],
  'Ton premier rendez-vous en ligne, tu t\'en souviens ? ✨ #estheticienne #debutante #independante #pourtoi',
  'Commente GO et on t\'installe ton compte gratuitement.', 'son « satisfaisant » tendance', '15 secondes de démo')
v(57, 'prix-pourquoi-999', [
    big('« Pourquoi c\'est si peu cher ? »', 1.6, 120),
    big('Bonne question. 👀', 1.2, 130),
    card(mini('Chez Gloova', ['pas de commission sur tes rendez-vous', 'pas de marketplace', 'pas de fonctions inutiles']), 3.0, fic=None),
    screen('04', 2.4, cap='juste l\'outil, au juste prix'),
    end('salon.jpg')],
  'Tu te méfies des prix bas, toi ? 👀 #estheticienne #independante #agenda #pourtoi',
  'Pose-nous tes questions en commentaire, on répond à tout.', 'fond sonore discret', 'Prix et réponses')

def story(spec):
    sc = [dict((k, x) for k, x in s.items() if k != 'cap' and x is not None) for s in spec['scenes']]
    caps, zoom, t = [], [], 0
    for s in spec['scenes']:
        if s.get('cap'): caps.append([round(t, 2), round(t + s['d'], 2), s['cap']])
        if s['type'] in ('big', 'screen', 'card') and t > 0: zoom.append([round(t + .3, 2), .25])
        t += s['d']
    return dict(scenes=sc, caps=caps, zoom=zoom)

if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if not a.startswith('--')] or list(V)
    prev = '--preview' in sys.argv
    for n in names:
        if not prev and os.path.exists(f'{O}/{n}.mp4'): continue
        r = asyncio.run(render(n, story(V[n]), prev)); print(n, r, flush=True)
