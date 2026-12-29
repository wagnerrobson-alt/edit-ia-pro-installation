import numpy as np, wave, sys
SR=44100; BPM=80; B=60/BPM; OUT=sys.argv[1]; TOTAL=float(sys.argv[2])
N=lambda s: 440*2**((s-69)/12)
nm={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def m(x): return 12*(int(x[-1])+1)+nm[x[0]]
MEL=[("G4",1.5),("A4",.5),("G4",1),("E4",3),("G4",1.5),("A4",.5),("G4",1),("E4",3),("D5",2),("D5",1),("B4",3),("C5",2),("C5",1),("G4",3),
("A4",2),("A4",1),("C5",1.5),("B4",.5),("A4",1),("G4",1.5),("A4",.5),("G4",1),("E4",3),("A4",2),("A4",1),("C5",1.5),("B4",.5),("A4",1),
("G4",1.5),("A4",.5),("G4",1),("E4",3),("D5",2),("D5",1),("F5",1.5),("D5",.5),("B4",1),("C5",3),("E5",3),("C5",1),("G4",1),("E4",1),("G4",1.5),("F4",.5),("D4",1),("C4",6)]
CH={'C':[48,52,55],'G':[43,50,55],'F':[41,48,53],'G7':[43,50,53]}
BARS=['C','C','C','C','G','G','C','C','F','F','C','C','F','F','C','C','G','G','C','C','C','G7','C','C']
L=int(SR*(TOTAL+4)); out=np.zeros((L,2))
def add(sig,t,pan=0.0):
    i=int(t*SR); j=min(L,i+len(sig)); 
    if i>=L: return
    s=sig[:j-i]; out[i:j,0]+=s*(1-pan)*0.5*2**.5; out[i:j,1]+=s*(1+pan)*0.5*2**.5
def bell(f,d,amp):
    t=np.arange(int(SR*(d+2.5)))/SR
    s=(np.sin(2*np.pi*f*t)*np.exp(-t*2.2)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*4)+.18*np.sin(2*np.pi*3.0*f*t)*np.exp(-t*7)+.08*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*12))
    return amp*s*np.minimum(1,t/0.004)
def piano(f,amp):
    t=np.arange(int(SR*3.2))/SR
    s=sum(a*np.sin(2*np.pi*f*k*t*(1+0.0004*k*k))*np.exp(-t*(1.1+0.9*k)) for k,a in [(1,1),(2,.45),(3,.22),(4,.1),(5,.05)])
    return amp*s*np.minimum(1,t/0.006)
def pad(f,d,amp):
    t=np.arange(int(SR*(d+1.2)))/SR
    s=sum(np.sin(2*np.pi*f*(1+dt)*t+ph)+.3*np.sin(2*np.pi*2*f*(1+dt)*t) for dt,ph in [(-0.003,0),(0.003,1.3),(0,2.1)])
    env=np.minimum(1,t/0.6)*np.minimum(1,np.maximum(0,(d+1.2-t)/1.2))
    return amp*s*env/3
def sleigh(amp):
    n=np.random.default_rng(int(amp*1e6)%999).standard_normal(int(SR*0.18)); n=np.diff(np.concatenate([[0],n])); n=np.diff(np.concatenate([[0],n]))
    t=np.arange(len(n))/SR; return amp*n*np.exp(-t*28)*0.25
PASS=72*B
for p in range(2):
    t0=1.0+p*PASS; t=t0
    for note,d in MEL:
        f=N(m(note)+(12 if p==1 else 0)*0)
        add(bell(N(m(note)+12),d*B,0.22 if p==0 else 0.17), t, -0.15)
        if p==1: add(pad(N(m(note)),d*B,0.10), t, 0.2)
        t+=d*B
    for k,c in enumerate(BARS):
        tb=t0+k*3*B; nts=CH[c]
        for bt,nn,a in [(0,nts[0],.30),(1,nts[1]+12,.16),(2,nts[2]+12,.16)]:
            add(piano(N(nn),a), tb+bt*B, 0.25 if bt else -0.1)
        if p==1:
            for nn in nts: add(pad(N(nn+12),3*B,0.05),tb,0.0)
        if p==1 or k>=8:
            for bt in range(3): add(sleigh(0.5 if bt==0 else 0.3), tb+bt*B, 0.4)
add(bell(N(72+12),4,0.2), 1.0+2*PASS, 0)
for nn in CH["C"]: add(piano(N(nn),0.25),1.0+2*PASS,0); add(pad(N(nn+12),3.6,0.09),1.0+2*PASS,0)
# reverb
ir_t=np.arange(int(SR*2.2))/SR; rng=np.random.default_rng(1)
for ch in range(2):
    ir=rng.standard_normal(len(ir_t))*np.exp(-ir_t*3.0); ir[0]=0
    n=1<<int(np.ceil(np.log2(L+len(ir))))
    wet=np.fft.irfft(np.fft.rfft(out[:,ch],n)*np.fft.rfft(ir,n),n)[:L]
    out[:,ch]=out[:,ch]+0.035*wet
out=out[:int(SR*TOTAL)]
fo=int(SR*1.2); out[-fo:]*=np.linspace(1,0,fo)[:,None]
out/=np.abs(out).max()*1.12
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print("ok", TOTAL, "passes end at", 1+2*PASS)
