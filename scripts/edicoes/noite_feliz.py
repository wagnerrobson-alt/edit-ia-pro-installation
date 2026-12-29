import numpy as np, wave, sys
SR = 48000; E = float(sys.argv[2]) if len(sys.argv) > 2 else 0.285  # duração da colcheia
out = sys.argv[1]
N = {"C4": 60, "D4": 62, "E4": 64, "F4": 65, "G4": 67, "A4": 69, "B4": 71, "C5": 72, "D5": 74, "E5": 76, "F5": 77, "G5": 79}
MEL = [("G4",3),("A4",1),("G4",2),("E4",6), ("G4",3),("A4",1),("G4",2),("E4",6),
       ("D5",4),("D5",2),("B4",6), ("C5",4),("C5",2),("G4",6),
       ("A4",4),("A4",2),("C5",3),("B4",1),("A4",2), ("G4",3),("A4",1),("G4",2),("E4",6),
       ("A4",4),("A4",2),("C5",3),("B4",1),("A4",2), ("G4",3),("A4",1),("G4",2),("E4",6),
       ("D5",4),("D5",2),("F5",3),("D5",1),("B4",2), ("C5",6),("E5",6),
       ("C5",3),("G4",1),("E4",2),("G4",3),("F4",1),("D4",2), ("C4",12)]
CH = ["C","C","C","C","G","G","C","C","F","F","C","C","F","F","C","C","G","G","C","C","C","G7","C","C"]
CHN = {"C": [48, 55, 60, 64], "G": [43, 55, 59, 62], "G7": [43, 53, 59, 62], "F": [41, 53, 57, 60]}
tot_e = sum(d for _, d in MEL); T = tot_e * E + 4.0
L = int(T * SR); mix = np.zeros(L)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
t_ = np.arange(int(3.5 * SR)) / SR
def box(m, amp):
    f = hz(m); env = np.exp(-t_ * 2.2) * (1 - np.exp(-t_ * 900))
    s = (np.sin(2*np.pi*f*t_) + 0.35*np.sin(2*np.pi*2*f*t_)*np.exp(-t_*3) + 0.12*np.sin(2*np.pi*3.01*f*t_)*np.exp(-t_*5)
         + 0.08*np.sin(2*np.pi*4.17*f*t_)*np.exp(-t_*7))
    return amp * env * s
# melodia em caixinha de música (uma oitava acima) + reforço suave na oitava original
pos = 0.0
for nm, d in MEL:
    i = int(pos * SR); m = N[nm]
    for mm, a in [(m + 12, 0.30), (m, 0.12)]:
        s = box(mm, a); j = min(L, i + len(s)); mix[i:j] += s[:j - i]
    pos += d * E
# base: acordes suaves (pad) + baixo
bar = 6 * E
for b, c in enumerate(CH):
    i0 = int(b * bar * SR); n = int((bar + 0.6) * SR); tt = np.arange(n) / SR
    env = np.minimum(1, tt / 0.35) * np.minimum(1, np.maximum(0, (bar + 0.6 - tt)) / 0.6)
    for k, m in enumerate(CHN[c]):
        f = hz(m); a = 0.05 if k else 0.07
        s = a * env * (np.sin(2*np.pi*f*tt) + 0.25*np.sin(2*np.pi*2*f*tt + 0.3))
        j = min(L, i0 + n); mix[i0:j] += s[:j - i0]
    # notinha de sino no 1º tempo de cada compasso
    s = box(CHN[c][2] + 12, 0.05); j = min(L, i0 + len(s)); mix[i0:j] += s[:j - i0]
# reverberação simples (convolução com ruído que decai)
ir_t = np.arange(int(2.2 * SR)) / SR
rng = np.random.default_rng(1); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.0); ir[0] = 0
ir /= np.sqrt((ir ** 2).sum())
wet = np.fft.irfft(np.fft.rfft(mix, L + len(ir)) * np.fft.rfft(ir, L + len(ir)))[:L]
y = 0.75 * mix + 0.35 * wet
st = np.stack([y, np.roll(y, int(0.012 * SR)) * 0.95], 1)
st /= np.abs(st).max() / 0.8
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
print("ok", round(T, 2), "s")
