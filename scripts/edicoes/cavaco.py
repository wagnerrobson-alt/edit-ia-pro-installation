import numpy as np, wave, sys
# cavaquinho sintetizado (Karplus-Strong) fazendo levada nos acordes de "Noite Feliz"
SR = 48000; out = sys.argv[1]; E = float(sys.argv[2]) if len(sys.argv) > 2 else 0.28
CH = ["C","C","C","C","G","G","C","C","F","F","C","C","F","F","C","C","G","G","C","C","C","G7","C","C"]
# vozes de cavaquinho (4 cordas, região aguda)
V = {"C": [64, 67, 72, 76], "G": [62, 67, 71, 74], "G7": [62, 65, 71, 74], "F": [65, 69, 72, 77]}
L = int((len(CH) * 6 * E + 3) * SR); y = np.zeros(L)
rng = np.random.default_rng(4)
def pluck(m, dur, amp, bright=0.5):
    f = 440 * 2 ** ((m - 69) / 12); n = int(dur * SR); p = int(SR / f)
    buf = rng.uniform(-1, 1, p); buf = np.convolve(buf, [bright, 1 - bright], "same")
    o = np.zeros(n); dec = 0.996 if dur > 0.3 else 0.985
    for i in range(n):
        v = buf[i % p]; o[i] = v
        buf[i % p] = dec * 0.5 * (v + buf[(i + 1) % p])
    att = np.minimum(1, np.arange(n) / (0.002 * SR))
    return amp * o * att
def strum(t0, notes, down=True, amp=0.22, dur=0.9, gap=0.011):
    seq = notes if down else notes[::-1]
    for k, m in enumerate(seq):
        i = int((t0 + k * gap) * SR); s = pluck(m, dur, amp * (1 - 0.08 * k), 0.55 if down else 0.7)
        j = min(L, i + len(s)); y[i:j] += s[:j - i]
# levada em 6/8: batida cheia no 1, "abafadas" curtas no 3 e 6, batida para cima no 4
bar = 6 * E
for b, c in enumerate(CH):
    t = b * bar; v = V[c]
    strum(t, v, True, 0.24, 1.0)
    strum(t + 2 * E, v, False, 0.10, 0.10)     # abafado
    strum(t + 3 * E, v, True, 0.17, 0.7)
    strum(t + 4 * E, v, False, 0.12, 0.35)
    strum(t + 5 * E, v, False, 0.08, 0.10)     # abafado
# leve ambiência
ir_t = np.arange(int(0.9 * SR)) / SR; ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 6); ir[0] = 0; ir /= np.sqrt((ir**2).sum())
wet = np.fft.irfft(np.fft.rfft(y, L + len(ir)) * np.fft.rfft(ir, L + len(ir)))[:L]
z = y + 0.25 * wet
st = np.stack([z * 0.9, np.roll(z, int(0.006 * SR))], 1); st /= np.abs(st).max() / 0.8
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
print("ok")
