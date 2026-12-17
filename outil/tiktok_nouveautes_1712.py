"""3 TikTok nouveautés Gloova (17/12/2026) pour Julien : à domicile, campagne e-mail, appel entrant (bientôt). Texte à l'écran, sans voix."""
import sys, asyncio, os
src = open('/home/claude/visuels-jbkt/outil/tiktok_plan57.py').read().split('# ---------- les 57 vidéos ----------')[0]
exec(src)
O = R + '/tiktok/nouveautes-1712'; os.makedirs(O, exist_ok=True)
FIN = 'Gratuit pour commencer sur'
TRAIT = '#EAE3DF'
def li(a, b, bold=False): return f'<div style="display:flex;justify-content:space-between;padding:16px 0;border-top:1px solid {TRAIT};font:{700 if bold else 500} 38px J"><span>{a}</span><span>{b}</span></div>'
def adresse(): return box(f'{lab("Réservation à domicile")}<div style="margin-top:18px;padding:24px 28px;border-radius:24px;border:2px solid {TRAIT};font:500 36px J">📍 12 rue des Lilas, Schiltigheim</div>'+li('Déplacement','4,00 €')+li('Pose semi-permanent','35,00 €')+li('Total','39,00 €',True))
def tournee():
    l=''.join(f'<div style="display:flex;gap:22px;align-items:center;padding:18px 0;border-top:1px solid {TRAIT}"><div style="width:62px;height:62px;border-radius:50%;background:{NOIR if i==0 else FOND};color:{"#fff" if i==0 else NOIR};display:flex;align-items:center;justify-content:center;font:800 28px J">{i+1}</div><div style="font:700 38px J">{h} · {n}</div></div>' for i,(h,n) in enumerate([('9:30','Léa M.'),('11:00','Thomas R.'),('14:30','Sarah K.')]))
    return box(f'{lab("Ma tournée · aujourd’hui")}{l}<div style="margin-top:26px;padding:24px;border-radius:999px;background:{NOIR};color:#fff;text-align:center;font:700 36px J">Je suis en route 🚗</div>')
def mail(): return box(f'{lab("E-mail à tes clients")}<div style="margin-top:16px;font:600 56px/1.15 J">Nouveau : le soin éclat d\'hiver ❄️</div><div style="margin-top:16px;font:500 36px/1.4 J;color:{GRIS2}">Disponible en janvier. Réservez en ligne.</div><div style="margin-top:28px;padding:24px;border-radius:999px;background:{NOIR};color:#fff;text-align:center;font:700 36px J">Réserver</div>')
def appel(): return f'<div style="width:800px;padding:70px 50px;border-radius:64px;background:#1F2123;color:#fff;text-align:center;box-shadow:0 40px 90px rgba(0,0,0,.35)"><div style="font:500 34px J;opacity:.6">appel mobile…</div><div style="margin-top:22px;font:600 72px J">Léa Martin</div><div style="margin-top:14px;font:600 38px J;color:{ROSEV}">Gloova · RDV jeu. 10:00</div><div style="margin-top:70px;display:flex;justify-content:space-around"><div style="width:130px;height:130px;border-radius:50%;background:#E5484D"></div><div style="width:130px;height:130px;border-radius:50%;background:#30A46C"></div></div></div>'
V={}
V['01-domicile']=dict(scenes=[
    big('Tu bosses à domicile ? 🚗', 1.8, 120, img='tel.jpg'),
    big('Regarde ce qui vient d\'arriver sur Gloova.', 1.8, 100),
    card(adresse(), 2.8, cap='le client réserve avec son adresse'),
    big('Le temps de route est compté entre 2 RDV.', 2.2, 96),
    card(tournee(), 3.0, cap='ta tournée du jour, dans l\'ordre'),
    big('Ton adresse ? Jamais affichée.', 1.8, 104),
    big('Inclus dans toutes les formules. Même Gratuit.', 2.2, 96),
    end('soin2.jpg', FIN)])
V['02-campagne-email']=dict(scenes=[
    big('Une offre pour janvier ? Préviens tous tes clients.', 2.4, 96, img='tel.jpg'),
    card(mail(), 3.0, cap='au nom de ton salon'),
    big('Tu t\'envoies un essai avant. 👀', 1.8, 104),
    big('Ils cliquent sur « Réserver ». C\'est tout.', 2.0, 96),
    big('Des e‑mails inclus chaque mois.', 1.8, 104),
    end('salon.jpg', FIN)])
V['03-appel-bientot']=dict(scenes=[
    big('Un numéro inconnu t\'appelle. 📞', 1.8, 110, img='tel.jpg'),
    big('Client ? Pub ? Tu décroches ou pas ?', 2.0, 100),
    card(appel(), 3.2, cap='bientôt : son nom et son prochain RDV', bg=NOIR),
    big('Même s\'il n\'est pas dans tes contacts.', 2.0, 100),
    big('Bientôt dans l\'app Gloova sur iPhone.', 2.0, 100),
    end('ongles-rose.jpg', FIN)])
for k, s in V.items():
    s['caps']=[]; s['zoom']=[]; t=0
    for sc in s['scenes']:
        if sc.get('cap'): s['caps'].append([round(t,2), round(t+sc['d'],2), sc['cap']])
        if sc['type'] in ('big','screen','card') and t>0: s['zoom'].append([round(t+.3,2), .25])
        t+=sc['d']
    s['scenes']=[{a:b for a,b in sc.items() if a!='cap' and b is not None} for sc in s['scenes']]
if __name__=='__main__':
    prev='--preview' in sys.argv
    for n in V:
        if len(sys.argv)>1 and not n.startswith(sys.argv[-1]): continue
        print(n, asyncio.run(render(n, V[n], prev)))
