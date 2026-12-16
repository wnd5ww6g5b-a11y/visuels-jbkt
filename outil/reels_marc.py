"""10 reels Instagram Gloova (légendes de Marc du 16/12/2026, corrigées). Sans visage, sans voix : texte à l'écran.
Publiés hors grille (share_to_feed false) pour garder le motif en diagonale du feed.
Règles : pas de nom ni de prix de concurrent, « sans commission sur tes rendez-vous », pas de témoignage inventé,
écrans de l'app = données fictives, illustrations = données fictives."""
import sys, asyncio, os
src = open('/home/claude/visuels-jbkt/outil/tiktok_plan57.py').read().split('# ---------- les 57 vidéos ----------')[0]
exec(src.replace("'/tiktok/plan-57'", "'/videos/gloova/reels-marc'"))
O = R + '/videos/gloova/reels-marc'; os.makedirs(O, exist_ok=True)
FIN = 'Gratuit pour commencer sur'

def outils():
    l = ''.join(f'<div style="margin-top:20px;display:flex;justify-content:space-between;font:600 44px J"><span>{a}</span><span style="color:{FRAMB}">{b}</span></div>'
                for a, b in [('Abonnement', '+'), ('Packs SMS', '+'), ('Commission sur les RDV', '+'), ('Options', '+')])
    return box(f'{lab("Le vrai prix de ton outil")}{l}<div style="margin-top:30px;border-top:3px solid {NOIR};padding-top:22px;font:800 52px J">= ? € par mois</div>')
def banque():
    return box(f'{lab("Relevé bancaire · exemple")}<div style="margin-top:18px;display:flex;justify-content:space-between;font:600 42px J"><span>Abonnement logiciel · nov.</span><span>39,00 €</span></div>'
               f'<div style="margin-top:18px;display:flex;justify-content:space-between;font:700 42px J;background:linear-gradient(transparent 55%,{ROSEV} 55%)"><span>Abonnement logiciel · déc.</span><span>49,00 €</span></div>')
def rappel():
    return box(f'{lab("E-mail envoyé à ta cliente")}<div style="margin-top:16px;font:700 50px/1.2 J">Rappel : ton rendez-vous demain</div>'
               f'<div style="margin-top:16px;font:500 40px/1.4 J;color:{GRIS2}">Soin visage éclat · 10:00<br>Institut Belle &amp; Zen</div>')

V = {}
def r(n, slug, scenes): V[f'{n:02d}-{slug}'] = dict(scenes=scenes)

r(1, 'prix-choc', [
    big('Ton outil de réservation te coûte combien par mois ?', 2.4, 96, img='tel.jpg'),
    big('Certaines pros paient plus de 50 € par mois.', 2.2, 96),
    card(prix3(), 3.0, cap='chez Gloova'),
    big('Sans commission sur tes RDV. Sans engagement.', 2.2, 90),
    card(resa(2), 2.0, cap='tes clientes réservent 24 h/24'),
    big('Et on t\'installe ton compte.', 1.8, 104),
    end('salon.jpg', FIN)])
r(2, 'dm-23h', [
    photo('tel-lit.jpg', 2.2, [nt(.1, 'Sarah', 'coucou t\'as une place jeudi ? 🙏', time='23:04'), nt(.6, 'Inès', 'tu fais les cils samedi ?', time='23:05'), nt(1.0, 'Léa', 'dispo mardi ??', time='23:07')], stack=True, cap='23 h. Encore des messages.'),
    big('Et si tu ne touchais plus ton téléphone ?', 2.0, 100),
    card(resa(1), 1.8, cap='elle ouvre ton lien'),
    card(resa(2), 1.6, cap='elle choisit son créneau'),
    photo('lit-nuit.jpg', 2.4, [rdv(.3, 'Sarah · Remplissage · Jeudi 14:30', '23:12')], cap='réservé. sans toi.'),
    screen('05', 2.2, cap='tout arrive dans ton agenda'),
    end('ongles-rose.jpg', FIN)])
r(3, 'reserve-vite', [
    big('Ta cliente réserve en quelques secondes.', 1.9, 104),
    big('Sans rien télécharger.', 1.4, 120),
    card(resa(1), 2.2, cap='sa prestation…'),
    card(resa(2), 2.0, cap='son créneau…'),
    card(resa(3), 2.2, cap='confirmé ✅'),
    screen('05', 2.2, cap='toi, tu retrouves tout ici'),
    big('La technique te fait peur ? On prépare ton compte avec toi.', 2.4, 88),
    end('cils-pose.jpg', FIN)])
r(4, 'vrai-prix', [
    big('Le prix affiché n\'est presque jamais le vrai prix.', 2.4, 96, img='tel.jpg'),
    card(outils(), 3.4, cap='additionne tout sur un mois'),
    big('Tu risques d\'être surprise 😬', 1.8, 104),
    card(prix3(), 3.0, cap='Gloova : prix affichés'),
    big('Rien de caché. Sans engagement.', 1.8, 104),
    end('soin1.jpg', FIN)])
r(5, 'lapin-60', [
    photo('fauteuil.jpg', 2.4, [nt(.3, 'Manon', 'oh mince j\'avais complètement oublié 😬', time='14:20')], cap='14 h. Fauteuil vide.'),
    counter('fauteuil.jpg', 0, 3120, '{} €', 'perdus en un an', 2.6, cap='1 lapin par semaine à 60 € (exemple)'),
    big('L\'acompte change tout.', 1.6, 120),
    card(acompte(), 3.0, cap='elle s\'engage en réservant'),
    big('Dès Pro+, versé sur ton compte Stripe.', 2.2, 96),
    end('ongles-rose.jpg', FIN)])
r(6, 'reglage-acompte', [
    big('Activer l\'acompte : quelques clics.', 1.9, 104),
    screen('16', 2.8, cap='tu ouvres ta prestation, tu actives'),
    card(acompte(), 2.8, cap='ta cliente paie en réservant'),
    big('Sur les poses longues. Pas sur les petites.', 2.2, 96),
    big('Tu bloques ? On t\'installe le compte.', 2.0, 100),
    end('vernis.jpg', FIN)])
r(7, 'dimanche', [
    photo('plage.jpg', 2.4, [nt(.2, 'Chloé', 'tu as une dispo cette semaine ?', time='14:02'), nt(.8, 'Julie', 'coucou, tu peux me décaler ?', time='14:06')], stack=True, cap='Dimanche, 14 h.'),
    big('Indépendante, pas disponible 7 jours sur 7.', 2.2, 96),
    card(resa(2), 2.0, cap='ton lien travaille pour toi'),
    photo('plage.jpg', 2.2, [rdv(.3, 'Julie · Soin visage · Mardi 10:00', '14:15')], cap='réservé pendant que tu décroches'),
    screen('05', 2.2, cap='lundi matin, tout est là'),
    end('soin2.jpg', FIN)])
r(8, 'jour-creux', [
    big('Mardi. 3 trous dans l\'agenda. 😮‍💨', 2.0, 104),
    photo('tel.jpg', 2.2, [nt(.3, 'Inès', 'désolée, je dois annuler demain 😕', time='18:40')], cap='et une annulation de plus'),
    screen('22', 2.8, cap='la liste d\'attente est prévenue'),
    photo('salon.jpg', 2.4, [rdv(.3, 'Léa · Brushing · Mardi 11:00', '18:52')], cap='le créneau est repris'),
    big('Sans passer un seul appel.', 1.8, 110),
    end('coiffure.jpg', FIN)])
r(9, 'augmente', [
    photo('tel.jpg', 2.2, [nt(.3, 'Ma banque', 'Prélèvement : abonnement logiciel', time='08:12')], cap='Un matin, sur ton relevé…'),
    card(banque(), 2.8, cap='ça a augmenté sans prévenir ?'),
    big('Ça pique. 🌶️', 1.4, 150, shake=True),
    card(prix3(), 3.0, cap='chez Gloova, prix affichés'),
    big('Sans engagement. Tu restes libre.', 2.0, 100),
    end('salon.jpg', FIN)])
r(10, 'rappels', [
    big('Tous les soirs, tes rappels à la main ? 😮‍💨', 2.2, 100, img='tel-lit.jpg'),
    screen('25', 2.8, cap='les rappels partent tout seuls'),
    card(rappel(), 2.8, cap='la veille, ta cliente reçoit ça'),
    big('Moins d\'oublis. Tes soirées pour toi.', 2.0, 100),
    big('E-mail inclus. SMS en option.', 1.8, 104),
    end('massage.jpg', FIN)])

for k, s in V.items():
    s['caps'] = []; s['zoom'] = []; t = 0
    for sc in s['scenes']:
        if sc.get('cap'): s['caps'].append([round(t, 2), round(t + sc['d'], 2), sc['cap']])
        if sc['type'] in ('big', 'screen', 'card') and t > 0: s['zoom'].append([round(t + .3, 2), .25])
        t += sc['d']
    s['scenes'] = [{a: b for a, b in sc.items() if a != 'cap' and b is not None} for sc in s['scenes']]

if __name__ == '__main__':
    prev = '--preview' in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    for n in V:
        if only and not any(n.startswith(o) for o in only): continue
        print(n, asyncio.run(render(n, V[n], prev)))
