"""Reels Gloova v2 : DA habituelle (rose poudré / nuit, Jakarta 600, accent rose, pills, vrai écran), coupes sur le temps, musique FluidSynth."""
import asyncio, base64, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright
import mido

A = '/home/claude/visuels-jbkt/outil/assets'; R = '/tmp/reels/v4'; FPS = 30
os.makedirs(f'{R}/png', exist_ok=True); os.makedirs(f'{R}/seg', exist_ok=True); os.makedirs(f'{R}/out', exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
FONT = ''.join(f"@font-face{{font-family:J;font-weight:{w};src:url({b64(f'{A}/fonts/plus-jakarta-sans/files/plus-jakarta-sans-latin-{w}-normal.woff2','font/woff2')})}}" for w in (500, 600, 700))
LOGO = b64(f'{A}/logos/gloova-fleur-noire.png', 'image/png')
ECRAN = b64(f'{A}/ecrans-gloova/iphone-reservation.png', 'image/png')
INK, ACC, ROSE, GRIS = '#1A2022', '#B4635A', '#F2E0DD', '#6D7478'
CARD = (120, 700, 840, 860)  # x, y, w, h de la carte photo (dans la zone utile 250-1580)

NUIT_BG = ("radial-gradient(ellipse at 50% 30%,#232838 0%,#171A25 55%,#0F121B 100%)")
ETOILES = ''.join(f'<i style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:{o}"></i>'
                  for x, y, s, o in [(90,180,3,.5),(300,90,2,.4),(820,160,3,.6),(990,330,2,.3),(160,520,2,.35),(700,60,2,.5),(560,240,2,.3),(940,620,3,.4),(60,900,2,.3),(1010,1100,2,.35),(40,1400,3,.3),(1000,1500,2,.4)])

def page(body, fond):
    bg = f'background:{NUIT_BG}' if fond == 'nuit' else f'background:{ROSE}'
    return f"""<html><head><style>{FONT}*{{font-family:J,'Noto Color Emoji'}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;{bg};font-family:J,'Noto Color Emoji'}}
.zone{{position:absolute;left:70px;right:70px;top:250px;bottom:340px}}
.eye{{display:table;margin:0 auto 26px;font:600 36px J;padding:14px 28px;border-radius:999px;transform:rotate(-3deg);
 background:{'rgba(255,255,255,.12)' if fond=='nuit' else '#fff'};color:{'#F4F1F0' if fond=='nuit' else INK};box-shadow:0 10px 30px rgba(0,0,0,{'.25' if fond=='nuit' else '.08'})}}
.t{{font:600 var(--s,96px)/1.06 J;letter-spacing:-.035em;text-align:center;color:{'#F4F1F0' if fond=='nuit' else INK}}}
.acc{{color:{'#E9A79E' if fond=='nuit' else ACC}}}
.pill{{display:inline-flex;align-items:center;gap:14px;height:88px;padding:0 40px;border-radius:999px;background:{'rgba(255,255,255,.08)' if fond=='nuit' else '#fff'};
 border:{'1.5px solid rgba(255,255,255,.18)' if fond=='nuit' else 'none'};color:{'#F4F1F0' if fond=='nuit' else INK};font:500 38px J;box-shadow:0 14px 40px rgba(0,0,0,{'.25' if fond=='nuit' else '.08'})}}
</style></head><body>{ETOILES if fond=='nuit' else ''}{body}</body></html>"""

def bloc(eye, lignes, s=96, top=40, pill=''):
    t = '<br>'.join(f'<span class="acc">{l[1:]}</span>' if l.startswith('*') else l for l in lignes)
    p = f'<div style="text-align:center;margin-top:34px"><span class="pill">{pill}</span></div>' if pill else ''
    return f'<div class="zone"><div style="position:absolute;left:0;right:0;top:{top}px">{f"<div class=eye>{eye}</div>" if eye else ""}<div class="t" style="--s:{s}px">{t}</div>{p}</div></div>'

def centre(eye, lignes, s=100, pill='', extra=''):
    t = '<br>'.join(f'<span class="acc">{l[1:]}</span>' if l.startswith('*') else l for l in lignes)
    p = f'<div style="text-align:center;margin-top:40px"><span class="pill">{pill}</span></div>' if pill else ''
    return f'<div class="zone" style="display:flex;flex-direction:column;justify-content:center">{extra}{f"<div class=eye>{eye}</div>" if eye else ""}<div class="t" style="--s:{s}px">{t}</div>{p}</div>'

def telephone(top=760):
    return (f'<div style="position:absolute;left:300px;top:{top}px;width:480px;height:1043px;border-radius:72px;background:#0D0F10;padding:14px;'
            f'box-shadow:0 40px 90px rgba(0,0,0,.45)"><img src="{ECRAN}" style="width:100%;height:100%;border-radius:60px;object-fit:cover"></div>')

def bulle(txt, op=1, dy=0):
    return (f'<div style="margin:0 auto {14}px;width:860px;opacity:{op};transform:translateY({dy}px);background:rgba(244,241,240,.95);border-radius:40px;padding:26px 32px;'
            f'display:flex;gap:24px;align-items:center;box-shadow:0 18px 50px rgba(0,0,0,.35)"><div style="width:74px;height:74px;border-radius:20px;background:#34C759;flex:none;'
            f'display:flex;align-items:center;justify-content:center"><svg width="42" height="42" viewBox="0 0 24 24" fill="#fff"><path d="M12 3C6.5 3 2 6.6 2 11c0 2.4 1.3 4.6 3.4 6.1L4.6 21l4.1-2.2c1 .3 2.1.4 3.3.4 5.5 0 10-3.6 10-8.1S17.5 3 12 3z"/></svg></div>'
            f'<div><div style="font:500 26px J;color:{GRIS}">Messages · maintenant</div><div style="font:600 46px/1.15 J;letter-spacing:-.02em;color:{INK}">{txt}</div></div></div>')

FINAL = page(f"""<div class="zone" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px">
<div style="display:flex;align-items:center;gap:18px"><img src="{LOGO}" style="height:96px"><span style="font:700 76px J;letter-spacing:-.03em;color:{INK}">Gloova</span></div>
<div class="t" style="--s:104px">Gratuit pour<br>commencer.</div>
<div style="font:500 44px/1.3 J;color:{GRIS};text-align:center">Votre page de réservation<br>en 5 minutes.</div>
<span class="pill" style="background:{INK};color:#fff;font:600 46px J;height:100px;padding:0 56px">gloova.fr</span>
<div style="font:600 36px J;color:{ACC};margin-top:6px">Envoie-la à une collègue 💌</div></div>""", 'rose')

# Écrans : nom -> (html, photo ou None)
E = {
 'r1-a': (page(bloc('POV : t’es en pleine pose 💅', ['Ta cliente veut', 'réserver.'], 100), 'rose'), 'cils'),
 'r1-b': (page(bloc('POV : t’es en pleine pose 💅', ['*Tes mains', '*sont prises.'], 104), 'rose'), 'cils'),
 'r1-c': (page(bloc('23 h, enfin posée 🛏️', ['Tu lui réponds', 'à 23 h…'], 100), 'nuit'), 'lit'),
 'r1-d': (page(bloc('23 h, enfin posée 🛏️', ['*Elle a déjà réservé', '*ailleurs.'], 92), 'nuit'), 'lit'),
 'r1-e': (page(bloc('Avec Gloova ✨', ['Elle réserve', 'seule.'], 104, 10) + telephone(), 'nuit'), None),
 'r1-f': (page(bloc('Avec Gloova ✨', ['Sur ta page à ton nom,', '24 h/24.'], 82, 10) + telephone(), 'nuit'), None),
 'r1-g': (page(bloc('Avec Gloova ✨', ['*Toi, tu continues', '*ton soin.'], 96, 10) + telephone(), 'nuit'), None),
 'r2-a': (page(bloc('Le calcul qui pique 😬', ['1 rendez-vous oublié', 'par semaine…'], 88), 'rose'), 'lime'),
 'r2-b': (page(centre('Le calcul qui pique 😬', ['× 40 €'], 220), 'rose'), None),
 'r2-c': (page(centre('Le calcul qui pique 😬', ['*= 160 €'], 220, pill='perdus par mois'), 'rose'), None),
 'r2-d': (page(centre('Avec Gloova ✨', ['Le rappel par e-mail…'], 84, pill='✉&nbsp; Rappel envoyé la veille'), 'nuit'), None),
 'r2-e': (page(centre('Avec Gloova ✨', ['…part tout seul', 'la veille.'], 104, pill='✉&nbsp; Rappel envoyé la veille'), 'nuit'), None),
 'r2-f': (page(centre('Avec Gloova ✨', ['*Inclus dans la formule', '*Gratuit de Gloova.'], 80, pill='✉&nbsp; Rappel envoyé la veille'), 'nuit'), None),
 'r3-a': (page(centre('', [], 60, extra='<div style="font:500 230px/1 J;letter-spacing:-.04em;color:#F4F1F0;text-align:center;margin-bottom:60px">21:47</div>' + bulle('T’as une dispo samedi&nbsp;?')), 'nuit'), None),
 'r3-b': (page(centre('Ton téléphone, tous les soirs 😩', ['*Le message que tu reçois', '*15 fois par jour.'], 76,
              extra=bulle('Dispo demain&nbsp;?', .55, 0) + bulle('Tu as de la place mardi&nbsp;?', .75, 0) + bulle('T’as une dispo samedi&nbsp;?') + '<div style="height:50px"></div>'), 'nuit'), None),
 'r3-c': (page(bloc('Entre deux poses 💅', ['Tu réponds entre', 'deux poses.'], 96), 'rose'), 'vernis'),
 'r3-d': (page(bloc('Entre deux poses 💅', ['*Tu te trompes', '*de créneau.'], 104), 'rose'), 'vernis'),
 'r3-e': (page(bloc('Avec Gloova ✨', ['Mets ton lien', 'en bio.'], 106, 10, pill='gloova.fr/salon/ton-institut') + telephone(820), 'nuit'), None),
 'r3-f': (page(bloc('Avec Gloova ✨', ['Tes clientes voient', 'tes créneaux libres…'], 84, 10) + telephone(), 'nuit'), None),
 'r3-g': (page(bloc('Avec Gloova ✨', ['*…et réservent', '*seules.'], 106, 10) + telephone(), 'nuit'), None),
 'final': (FINAL, None),
}

async def rendre():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=2)
        for k, (h, ph) in E.items():
            if ph:  # trou transparent à l'emplacement de la carte photo : on garde le fond, la photo viendra par-dessus
                pass
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(60)
            n = await pg.evaluate("""[...document.querySelectorAll('.t')].map(e=>Math.round(e.getBoundingClientRect().height/parseFloat(getComputedStyle(e).lineHeight)))""")
            if any(x > 2 for x in n): print('TROP DE LIGNES', k, n)
            await pg.screenshot(path=f'{R}/png/{k}.png')
        await b.close()

# --- Montage ---
BEAT = 0.6  # 100 bpm : chaque changement tombe sur un temps
REELS = {
 'reel1-mains-prises': [[('r1-a', 1.8), ('r1-b', 1.8)], [('r1-c', 1.8), ('r1-d', 1.8)], [('r1-e', 1.8), ('r1-f', 1.8), ('r1-g', 1.8)], [('final', 3.0)]],
 'reel2-rendez-vous-oublies': [[('r2-a', 3.0)], [('r2-b', 1.2), ('r2-c', 2.4)], [('r2-d', 1.8), ('r2-e', 1.8), ('r2-f', 1.8)], [('final', 3.0)]],
 'reel3-dispo-samedi': [[('r3-a', 1.8), ('r3-b', 2.4)], [('r3-c', 1.8), ('r3-d', 1.8)], [('r3-e', 1.8), ('r3-f', 1.8), ('r3-g', 1.8)], [('final', 3.0)]],
}
MASK = f'{R}/mask.png'
def masque():
    x, y, w, h = CARD; m = Image.new('L', (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], radius=96, fill=255)
    m.resize((w, h), Image.LANCZOS).save(MASK)

def segment(ecran, out, dur, z0, z1, zscene):
    n = round(dur * FPS); bg = f'{R}/png/{ecran}.png'; ph = E[ecran][1]; tmp = out + '.tmp.mp4'
    zf = f"{z0}+({z1}-{z0})*on/{n}"
    if ph:
        x, y, w, h = CARD
        src = f'/tmp/reels/src/{ph}.jpg'
        fc = (f"[1:v]scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2},"
              f"zoompan=z='{zf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={w}x{h}:fps={FPS},format=rgba[ph];"
              f"[2:v]format=gray,loop=-1:1,trim=end_frame={n}[m];[ph][m]alphamerge[phm];"
              f"[0:v]scale=1080:1920,format=rgba,loop=-1:1,trim=end_frame={n},setpts=N/{FPS}/TB[bg];[bg][phm]overlay={x}:{y}:shortest=1,format=yuv420p")
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', bg, '-i', src, '-i', MASK, '-filter_complex', fc]
    else:  # léger zoom lent sur tout l'écran (plus doux que sur les photos)
        a, b = 1 + (z0 - 1) * 0.35, 1 + (z1 - 1) * 0.35
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', bg, '-vf',
               f"zoompan=z='{a}+({b}-{a})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},format=yuv420p"]
    subprocess.run(cmd + ['-frames:v', str(n), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', tmp], check=True)
    os.rename(tmp, out)

STYLE = {'reel1-mains-prises': 'boombap', 'reel2-rendez-vous-oublies': 'trap', 'reel3-dispo-samedi': 'lofi'}

def musique(duree, cuts, out, style):
    """3 instrus hip-hop différentes (FluidR3 GM), whoosh (cymbale inversée) avant chaque coupe, petit carillon sur l'écran final."""
    bpm = {'boombap': 90, 'trap': 140, 'lofi': 80}[style]
    sb = lambda sec: sec * bpm / 60          # secondes -> temps
    mid = mido.MidiFile(ticks_per_beat=480); T = 480
    def piste(ch, prog, notes, vol=90, rev=40):
        tr = mido.MidiTrack(); mid.tracks.append(tr)
        if ch != 9: tr.append(mido.Message('program_change', channel=ch, program=prog, time=0))
        tr.append(mido.Message('control_change', channel=ch, control=7, value=vol, time=0))
        tr.append(mido.Message('control_change', channel=ch, control=91, value=rev, time=0))
        ev = []
        for t0, d, n, v in notes:
            if t0 < 0: continue
            ev += [(int(t0 * T), 1, n, v), (int((t0 + d) * T), 0, n, 0)]
        ev.sort(); last = 0
        for t, on, n, v in ev:
            tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=n, velocity=v, time=t - last)); last = t
    beats = int(sb(duree)) + 8
    ch, ba, me, dr = [], [], [], []
    if style == 'boombap':       # piano jazzy, contrebasse, kick/snare + charleston swingués
        acc = [[50, 53, 57, 60, 64], [43, 53, 57, 59, 64], [48, 52, 55, 59, 62], [45, 49, 52, 55, 59]]; bas = [38, 31, 36, 33]
        for b in range(0, beats, 4):
            k = (b // 4) % 4
            for n in acc[k][1:]: ch.append((b, 1.6, n, 60)); ch.append((b + 2.5, 1.2, n, 48))
            ba += [(b, 1.0, bas[k], 95), (b + 1.5, 0.5, bas[k] + 7, 80), (b + 2.5, 1.0, bas[k], 90)]
            for q in range(4):
                dr.append((b + q, 0.2, 36 if q in (0, 2) else 0, 105))
                if q in (1, 3): dr.append((b + q, 0.2, 38, 96))
                dr += [(b + q, 0.1, 42, 60), (b + q + 0.66, 0.1, 42, 42)]
            dr.append((b + 2.66, 0.2, 36, 80))
        piste(0, 0, ch, 72); piste(1, 32, ba, 100)
        for b in range(8, beats, 8):
            for o, n in [(0, 74), (0.66, 72), (1, 69), (2, 72), (3.66, 74)]: me.append((b + o, 0.4, n, 66))
        piste(2, 11, me, 60)
    elif style == 'trap':        # 808, charleston en 16e avec roulements, clap au 3e temps, cloches
        acc = [[60, 63, 67], [56, 60, 63], [63, 67, 70], [58, 62, 65]]; bas = [36, 32, 39, 34]
        for b in range(0, beats, 8):
            k = (b // 8) % 4
            for n in acc[k]: ch.append((b, 7.5, n, 50))
            ba += [(b, 1.5, bas[k], 110), (b + 2.75, 0.5, bas[k], 95), (b + 3.5, 2.5, bas[k], 105), (b + 6.5, 1.0, bas[k] + 12, 90)]
            for q in range(8):
                if q in (0, 3.5): pass
                dr.append((b + q, 0.15, 42, 62))
                dr.append((b + q + 0.5, 0.15, 42, 50))
                if q in (3, 7): 
                    for r in range(6): dr.append((b + q + 0.5 + r / 12, 0.05, 42, 40 + r * 5))
            dr += [(b, 0.2, 36, 110), (b + 2.75, 0.2, 36, 90), (b + 4.5, 0.2, 36, 95)]
            dr += [(b + 2, 0.2, 39, 100), (b + 6, 0.2, 39, 100), (b + 6, 0.2, 38, 70)]
        piste(0, 89, ch, 60); piste(1, 38, ba, 105, 10)
        for b in range(8, beats, 16):
            for o, n in [(0, 79), (0.75, 75), (1.5, 72), (2, 75), (3, 79), (3.5, 82), (4.5, 79)]: me.append((b + o, 0.35, n, 70))
        piste(2, 14, me, 58)
    else:                        # lofi : rhodes, basse douce, kick/snare feutrés, rim, craquements vinyle
        acc = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]; bas = [41, 40, 38, 36]
        for b in range(0, beats, 4):
            k = (b // 4) % 4
            for n in acc[k]: ch.append((b + 0.05, 3.5, n, 58))
            ba += [(b, 1.6, bas[k], 88), (b + 2.5, 1.2, bas[k], 78)]
            dr += [(b, 0.2, 36, 92), (b + 1.75, 0.2, 36, 70), (b + 2.5, 0.2, 36, 85), (b + 1, 0.2, 38, 70), (b + 3, 0.2, 38, 72)]
            for e in range(8): dr.append((b + e * 0.5 + (0.08 if e % 2 else 0), 0.1, 42, 45 if e % 2 else 55))
            dr.append((b + 3.66, 0.1, 37, 50))
        piste(0, 4, ch, 78, 70); piste(1, 33, ba, 92)
        for b in range(4, beats, 8):
            for o, n in [(0, 72), (0.5, 76), (1, 77), (2, 76), (3, 72)]: me.append((b + o, 0.6, n, 60))
        piste(2, 12, me, 56, 70)
    fx = [(sb(c) - sb(1.6), sb(1.6), 60, 92) for c in cuts]
    f0 = sb(duree - 3.0); fx2 = [(f0, 2, 84, 70), (f0 + 0.5, 2, 88, 62)]
    piste(3, 119, fx, 86); piste(4, 9, fx2, 66); piste(9, 0, dr, 105, 20)
    mid.tracks.insert(0, mido.MidiTrack([mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(bpm), time=0)]))
    mid.save(out + '.mid')
    subprocess.run(['fluidsynth', '-ni', '-g', '0.8', '-r', '44100', '-F', out + '.raw.wav', '/usr/share/sounds/sf2/FluidR3_GM.sf2', out + '.mid'], check=True, capture_output=True)
    filtre = f'atrim=0:{duree}'
    if style == 'lofi':  # craquements vinyle + son un peu feutré
        n = int(duree * 44100); rng = np.random.default_rng(1)
        cr = np.zeros(n); idx = rng.integers(0, n, int(duree * 30)); cr[idx] = rng.uniform(-0.5, 0.5, len(idx))
        cr += rng.normal(0, 0.004, n)
        with wave.open(out + '.vinyle.wav', 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes((np.clip(cr, -1, 1) * 32767).astype(np.int16).tobytes())
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out + '.raw.wav', '-i', out + '.vinyle.wav', '-filter_complex',
                        f'[0:a]{filtre},lowpass=f=7000[a];[1:a]volume=0.5,aformat=channel_layouts=stereo[b];[a][b]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={duree-1}:d=1,loudnorm=I=-17:TP=-2:LRA=9',
                        '-ar', '44100', out], check=True)
    else:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out + '.raw.wav', '-af',
                        f'{filtre},afade=t=out:st={duree-1.0}:d=1.0,loudnorm=I=-17:TP=-2:LRA=9', '-ar', '44100', out], check=True)

if __name__ == '__main__':
    asyncio.run(rendre()); masque()
    for nom, scenes in REELS.items():
        liste, t, cuts = [], 0, []
        for si, sc in enumerate(scenes):
            D = sum(d for _, d in sc); off = 0
            for e, d in sc:
                o = f'{R}/seg/{nom}-{si}-{e}.mp4'
                segment(e, o, d, round(1 + 0.07 * off / D, 4), round(1 + 0.07 * (off + d) / D, 4), (off / D, d / D))
                liste.append(o); off += d
            t += D
            if si < len(scenes) - 1: cuts.append(round(t, 2))
        open(f'{R}/seg/{nom}.txt', 'w').write(''.join(f"file '{x}'\n" for x in liste))
        musique(t, cuts, f'{R}/seg/{nom}.wav', STYLE[nom])
        tmp = f'{R}/out/{nom}.tmp.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{R}/seg/{nom}.txt', '-i', f'{R}/seg/{nom}.wav',
                        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], check=True)
        os.rename(tmp, f'{R}/out/{nom}.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '0.6', '-i', f'{R}/out/{nom}.mp4', '-frames:v', '1', '-q:v', '2', f'{R}/out/{nom}-couverture.jpg'], check=True)
        print(nom, t, cuts)
