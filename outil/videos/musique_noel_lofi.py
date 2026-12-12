"""Musique de Noël lo-fi hip-hop, 120 bpm, 16,5 s, calée sur la TikTok v2.
Mélodie : « Deck the Halls » (air traditionnel, domaine public). Rendu FluidSynth + FluidR3_GM."""
import mido, subprocess, numpy as np, wave, random
BPM=120; TPB=480; DUR=16.5
mid=mido.MidiFile(ticks_per_beat=TPB)
def track(ch,prog,name):
    t=mido.MidiTrack(); mid.tracks.append(t); t.append(mido.MetaMessage('track_name',name=name))
    if ch!=9: t.append(mido.Message('program_change',channel=ch,program=prog,time=0))
    return t
meta=mido.MidiTrack(); mid.tracks.append(meta); meta.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
ev={}  # piste -> liste (debut_beats, duree_beats, note, vel, ch)
def note(tr,b,d,n,v,ch): ev.setdefault(tr,[]).append((b,d,n,v,ch))
N=dict(C3=48,D3=50,E3=52,F3=53,G3=55,A3=57,B3=59,C4=60,D4=62,E4=64,F4=65,G4=67,A4=69,B4=71,C5=72,D5=74,E5=76,F5=77,G5=79)
# Mélodie (en beats) « Deck the halls with boughs of holly, fa la la la la, la la la la »
mel=[('G5',1.5),('F5',.5),('E5',1),('D5',1),('C5',1),('D5',1),('E5',1),('C5',1),
     ('D5',.5),('E5',.5),('F5',.5),('D5',.5),('E5',1.5),('D5',.5),('C5',1),('B4',1),('C5',2)]
chords={'C':['C4','E4','G4','B4'],'F':['F3','A3','C4','E4'],'G':['G3','B3','D4','F4'],'Am':['A3','C4','E4','G4'],'Dm':['D4','F4','A4','C5']}
prog=['C','F','G','C']   # 1 accord par mesure (4 temps)
bass={'C':'C3','F':'F3','G':'G3','Am':'A3','Dm':'D3'}
nb=int(DUR*BPM/60)   # 33 temps
# Intro (0 à 7,5 temps = 0 à 3,75 s) : piano électrique + grelots, mélodie à la boîte à musique en écho
for bar,c in enumerate(['C','G']):
    for b in (0,2):
        for n in chords[c]: note('ep',bar*4+b,1.8,N[n]-12+12,58,0)
for i,(n,d) in enumerate(mel[:8]):
    pass
# Mélodie complète à partir du temps 8 (4,0 s, la chute) puis reprise au temps 24 (12,0 s)
def jouer_mel(start,vel=96,lim=None):
    b=start
    for n,d in mel:
        if lim and b>=lim: break
        note('cel',b,d*.95,N[n],vel,1); note('glk',b,d*.6,N[n]+12,52,2); b+=d
jouer_mel(8); jouer_mel(24,lim=nb)
for bar in range(2,9):
    c=prog[(bar-2)%4]; base=bar*4
    if base>=nb: break
    for b in (0,1.5,2,3.5):
        for n in chords[c]: note('ep',base+b,.9 if b%1 else 1.4,N[n],54+random.randint(-6,6),0)
    for b,d in ((0,1.5),(1.5,.5),(2,1),(3,.5),(3.5,.5)):
        note('bass',base+b,d*.9,N[bass[c]]-12,90,3)
# Batterie boom-bap avec swing, kit GM canal 10
sw=lambda b: b+(0.07 if (b*2)%2==1 else 0)
for k in range(nb*2):
    b=k/2
    if 7.5<=b<8: continue
    if b<8:   # intro : grelots + kick doux
        note('dr',sw(b),.2,83,70 if k%2==0 else 45,9)
        if k%4==0: note('dr',b,.2,36,70,9)
        continue
    beat=int(b)%4; half=(k%2==1)
    if not half and beat in (0,): note('dr',b,.2,36,118,9)
    if half and beat==2: note('dr',b,.2,36,100,9)
    if not half and beat in (1,3): note('dr',b,.2,38,108,9); note('dr',b,.2,39,70,9)
    note('dr',sw(b),.1,42,62 if half else 82,9)
    note('dr',sw(b),.2,83,55,9)   # grelots de Noël
    if 16.5<=b<17 or 32<=b: pass
# écriture MIDI
for name,(ch,pg) in {'ep':(0,4),'cel':(1,8),'glk':(2,9),'bass':(3,32),'dr':(9,0)}.items():
    t=track(ch,pg,name); msgs=[]
    for b,d,n,v,c in ev.get(name,[]):
        msgs.append((int(b*TPB),'on',n,v,c)); msgs.append((int((b+d)*TPB),'off',n,0,c))
    msgs.sort(key=lambda m:(m[0],m[1]=='on')); last=0
    for tick,kind,n,v,c in msgs:
        t.append(mido.Message('note_on' if kind=='on' else 'note_off',channel=c,note=n,velocity=v,time=tick-last)); last=tick
mid.save('/home/claude/noel.mid')
subprocess.run(['fluidsynth','-ni','-g','0.8','-r','44100','-F','/home/claude/noel_raw.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','/home/claude/noel.mid'],check=True,capture_output=True)
# traitement lo-fi : léger filtre doux + craquement vinyle
with wave.open('/home/claude/noel_raw.wav') as w:
    sr=w.getframerate(); ch=w.getnchannels(); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
x=x.reshape(-1,ch).mean(1); n=int(DUR*sr); x=np.pad(x,(0,max(0,n-len(x))))[:n]
y=np.copy(x); a=.35
for i in range(1,len(y)): y[i]=y[i-1]+a*(x[i]-y[i-1])   # passe-bas doux
rng=np.random.default_rng(7); crack=np.zeros(n); idx=rng.integers(0,n,400); crack[idx]=rng.uniform(-.25,.25,400)
y=y+crack*.15+rng.standard_normal(n)*.004
y[int(3.75*sr):int(4.0*sr)]*=.05
y[int(16.0*sr):]*=np.linspace(1,0,n-int(16.0*sr))
y=y/np.max(np.abs(y))*.8
with wave.open('/home/claude/noel.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*32767).astype(np.int16).tobytes())
# mixage avec les bruitages
with wave.open('/home/claude/tt2-sfx.wav') as w: s=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
s=np.pad(s,(0,max(0,n-len(s))))[:n]
m=np.tanh((y*.75+s*.9)*1.1); m=m/np.max(np.abs(m))*.92
with wave.open('/home/claude/tt2-noel.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((m*32767).astype(np.int16).tobytes())
