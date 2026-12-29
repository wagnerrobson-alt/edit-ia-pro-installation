import numpy as np, wave, sys
SR=44100; BPM=88; B=60/BPM; OUT=sys.argv[1]; TOTAL=float(sys.argv[2])
N=lambda s: 440*2**((s-69)/12)
L=int(SR*(TOTAL+3)); out=np.zeros((L,2))
def add(sig,t,pan=0.0):
    i=int(t*SR)
    if i>=L: return
    j=min(L,i+len(sig)); s=sig[:j-i]; out[i:j,0]+=s*(1-pan); out[i:j,1]+=s*(1+pan)
def piano(f,amp,dur=4.0):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*k*t*(1+0.0003*k*k))*np.exp(-t*(0.7+0.8*k)) for k,a in [(1,1),(2,.4),(3,.18),(4,.08),(5,.04)])
    return amp*s*np.minimum(1,t/0.008)
def pad(f,d,amp):
    t=np.arange(int(SR*(d+1.5)))/SR
    s=sum(np.sin(2*np.pi*f*(1+dt)*t+ph)+.25*np.sin(2*np.pi*2*f*(1+dt)*t+ph) for dt,ph in [(-0.0025,0),(0.0025,1.1),(0,2.3)])
    env=np.minimum(1,t/1.2)*np.minimum(1,np.maximum(0,(d+1.5-t)/1.5)); return amp*s*env/3
# Am - F - C - G  (4 tempos cada)
PROG=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]]
BASS=[45,41,48,43]
MEL=[[76,74,72,None],[72,None,69,None],[67,None,72,74],[74,None,71,None],
     [76,79,76,74],[72,None,69,72],[71,72,74,None],[74,None,None,None]]
bar=4*B; nb=int((TOTAL-2)/bar)+1
for k in range(nb):
    t0=0.5+k*bar; ch=PROG[k%4]; sec=k//8   # seções de 8 compassos
    if t0>TOTAL-1: break
    add(piano(N(BASS[k%4]),0.30,5), t0, -0.1)
    arp=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12,ch[2]+12,ch[0]+24,ch[2]+12,ch[1]+12]
    for i,nn in enumerate(arp): add(piano(N(nn),0.11 if sec==0 else 0.13,3), t0+i*B/2, 0.25*(1 if i%2 else -1))
    if sec>=1:
        for nn in ch: add(pad(N(nn),bar,0.06 if sec==1 else 0.085), t0, 0)
        add(pad(N(BASS[k%4]-12),bar,0.07), t0, 0)
    if sec>=1 and sec%2==1 or sec>=3:
        for i,nn in enumerate(MEL[k%8]):
            if nn: add(piano(N(nn),0.16,4), t0+i*B, 0.05)
end=0.5+min(nb, int((TOTAL-1-0.5)/bar)+1)*bar
for nn in [45,57,60,64,69]: add(piano(N(nn),0.2,6), min(end,TOTAL-3.5), 0)
ir_t=np.arange(int(SR*2.8))/SR; rng=np.random.default_rng(3)
for c in range(2):
    ir=rng.standard_normal(len(ir_t))*np.exp(-ir_t*2.4); ir[0]=0
    n=1<<int(np.ceil(np.log2(L+len(ir)))); out[:,c]+=0.03*np.fft.irfft(np.fft.rfft(out[:,c],n)*np.fft.rfft(ir,n),n)[:L]
out=out[:int(SR*TOTAL)]; fi=int(SR*1.0); out[:fi]*=np.linspace(0,1,fi)[:,None]; fo=int(SR*2.5); out[-fo:]*=np.linspace(1,0,fo)[:,None]
out/=np.abs(out).max()*1.12
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print("ok")
