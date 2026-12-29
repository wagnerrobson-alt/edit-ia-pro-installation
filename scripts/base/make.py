import numpy as np, wave, sys, os
out = sys.argv[1]
SR=48000
def save(name, x):
    x = np.clip(x,-1,1); d=(x*32767).astype(np.int16)
    st=np.stack([d,d],1)
    with wave.open(os.path.join(out,name),'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
rng=np.random.default_rng(1)
# whoosh: noise through sweeping band filter (simple one-pole lowpass with moving cutoff), swell envelope
n=int(SR*0.55); t=np.arange(n)/SR
noise=rng.standard_normal(n)
cut=np.interp(t,[0,0.38,0.55],[300,6000,1500])
y=np.zeros(n); a_prev=0
for i in range(n):
    a=np.exp(-2*np.pi*cut[i]/SR); a_prev=(1-a)*noise[i]+a*a_prev; y[i]=a_prev
y=y-np.convolve(y,np.ones(40)/40,'same')*0.6
env=np.interp(t,[0,0.38,0.55],[0,1,0])**1.5
y=y*env; save('whoosh.wav', y/np.abs(y).max()*0.8)
# pop: quick pitch-drop sine + click
n=int(SR*0.18); t=np.arange(n)/SR
f=np.interp(t,[0,0.18],[1400,300]); ph=2*np.pi*np.cumsum(f)/SR
y=np.sin(ph)*np.exp(-t*28); y[:60]+=rng.standard_normal(60)*0.5*np.linspace(1,0,60)
save('pop.wav', y/np.abs(y).max()*0.7)
# impact: sub boom + noise burst
n=int(SR*0.7); t=np.arange(n)/SR
f=np.interp(t,[0,0.7],[110,40]); ph=2*np.pi*np.cumsum(f)/SR
y=np.sin(ph)*np.exp(-t*6)+rng.standard_normal(n)*np.exp(-t*30)*0.4
save('impact.wav', y/np.abs(y).max()*0.9)

# ASS
BLUE='&H00FF4B0A'; NAVY='&H004D1A06'; WHITE='&H00FFFFFF'
def ts(s): h=int(s//3600); m=int(s%3600//60); return f"{h}:{m:02d}:{s%60:05.2f}"
hdr=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,92,{WHITE},{WHITE},{NAVY},&H80000000,0,0,0,0,100,100,0,0,1,9,4,2,60,60,520,1
Style: Box,Inter Black,70,{WHITE},{WHITE},{BLUE},{BLUE},0,0,0,0,100,100,0,0,3,22,0,8,90,90,230,1
Style: Big,Inter Black,120,{WHITE},{WHITE},{BLUE},&H80000000,0,0,0,0,100,100,0,0,1,12,6,5,60,60,0,1
Style: Tag,Inter,30,&H60FFFFFF,&H60FFFFFF,&H60000000,&H00000000,0,0,0,0,100,100,0,0,1,1,0,9,30,30,30,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
pop=r"{\fscx70\fscy70\t(0,120,\fscx112\fscy112)\t(120,220,\fscx100\fscy100)}"
ev.append(f"Dialogue: 2,{ts(0.15)},{ts(2.8)},Box,,0,0,0,,{pop}POV: VOCÊ ENCONTROU O ROLÊ\\NPERFEITO PRA ENCERRAR O ANO!")
ev.append(f"Dialogue: 2,{ts(2.9)},{ts(7.3)},Box,,0,0,0,,{pop}20/12 • ÀS 8H")
ev.append(f"Dialogue: 2,{ts(7.4)},{ts(9.4)},Big,,0,0,0,,{{\\fscx40\\fscy40\\t(0,150,\\fscx118\\fscy118)\\t(150,280,\\fscx100\\fscy100)}}APENAS\\NR$ 50,00")
ev.append(f"Dialogue: 3,{ts(0)},{ts(9.4)},Tag,,0,0,0,,AMOSTRA DE ESTILO")
chunks=[(0.3,1.3,"FALA, GALERA!"),(1.3,2.75,"JÁ PENSOU EM"),(2.8,3.9,"ENCERRAR O ANO"),(3.9,5.0,"FAZENDO UM CORRE"),(5.0,6.3,"COM OS AMIGOS?"),(7.4,8.6,"E SABE QUANTO?")]
for s,e,txt in chunks:
    w=txt.split(); d=(e-s)/len(w)
    for i in range(len(w)):
        parts=[]
        for j,x in enumerate(w):
            parts.append(("{\\c"+BLUE+"\\3c"+WHITE+"}"+x+"{\\c"+WHITE+"\\3c"+NAVY+"}") if j==i else x)
        lead=r"{\fscx80\fscy80\t(0,100,\fscx100\fscy100)}" if i==0 else ""
        ev.append(f"Dialogue: 1,{ts(s+i*d)},{ts(s+(i+1)*d)},Cap,,0,0,0,,{lead}"+" ".join(parts))
open(os.path.join(out,'subs.ass'),'w').write(hdr+"\n".join(ev)+"\n")
