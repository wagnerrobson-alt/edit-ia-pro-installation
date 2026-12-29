import json, os, subprocess
D = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad/mar3"; FPS = 30
C = json.load(open(f"{D}/chunks.json"))
SRC = {n: f"{D}/src/{n}.{'mp4' if n in ('IMG_8731','IMG_8732','IMG_8733') else 'mov'}" for n in
       ["IMG_8726","IMG_8727","IMG_8728","IMG_8729","IMG_8730","IMG_8731","IMG_8732","IMG_8733"]}
A = [("IMG_8732", 0.00, 4.85), ("IMG_8733", 1.08, 10.15), ("IMG_8733", 10.45, 22.62),
     ("IMG_8733", 22.95, 28.15), ("IMG_8733", 28.55, 33.20), ("IMG_8733", 33.50, 38.80)]
END = 3.2  # cartela final
# frames exatos por trecho
segs = []; t = 0
for nm, a, b in A:
    n = round((b - a) * FPS); segs.append((nm, a, n, t)); t += n / FPS
TOT = t + END
def tl(seg_i, src_t):  # tempo da fonte -> linha do tempo
    nm, a, n, t0 = segs[seg_i]; return t0 + (src_t - a)
# B-roll por cima (só imagem)
B = [(tl(0, 1.50), 1.6, "IMG_8730", 0.6),
     (tl(1, 4.15), 2.4, "IMG_8731", 0.2),
     (tl(2, 12.15), 2.0, "IMG_8726", 0.5), (None, 2.0, "IMG_8728", 0.3), (None, 2.0, "IMG_8729", 0.5), (None, 1.4, "IMG_8727", 0.6),
     (tl(4, 31.05), 2.1, "IMG_8731", 4.6)]
bt = []; last = 0
for s, d, nm, ss in B:
    s = last if s is None else s; bt.append((s, d, nm, ss)); last = s + d
# lista de pedaços de vídeo
cuts = []
for s, d, nm, ss in bt: cuts.append(("b", s, s + d, nm, ss))
pieces = []; cur = 0.0
for k, (kind, s, e, nm, ss) in enumerate(sorted(cuts, key=lambda x: x[1])):
    if s > cur + 1e-3: pieces.append(("a", cur, s))
    pieces.append(("b", s, e, nm, ss)); cur = e
if cur < t: pieces.append(("a", cur, t))
GA = "hqdn3d=2:2:6:6,eq=brightness=0.06:contrast=1.08:saturation=1.08:gamma=1.18,unsharp=5:5:0.6"
GB = "eq=contrast=1.08:saturation=1.12,unsharp=5:5:0.5"
os.makedirs(f"{D}/pieces", exist_ok=True); lst = []; fr = 0
def a_at(tt):
    for i, (nm, a, n, t0) in enumerate(segs):
        if t0 - 1e-6 <= tt < t0 + n / FPS - 1e-6: return i, nm, a + (tt - t0)
    i = len(segs) - 1; nm, a, n, t0 = segs[i]; return i, nm, a + (tt - t0)
k = 0
def render(vf_in, src, ss, n, o, zoom=1.0):
    vf = (f"trim={ss}:{ss + n / FPS + 0.2},setpts=PTS-STARTPTS,fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
          f"scale=1080*{zoom}:1920*{zoom},crop=1080:1920,{vf_in}")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-vf", vf, "-an", "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), o], check=True)
for p in pieces:
    if p[0] == "a":
        s, e = p[1], p[2]; tt = s
        while tt < e - 1e-3:  # quebra nos limites dos trechos A
            i, nm, src_t = a_at(tt); nm_, a_, n_, t0 = segs[i]; seg_end = t0 + n_ / FPS
            e2 = min(e, seg_end); n = round(e2 * FPS) - round(tt * FPS)
            if n > 0:
                o = f"{D}/pieces/v{k:02d}.mp4"; render(GA if nm == "IMG_8733" else GB, SRC[nm], round(src_t, 3), n, o, 1.0 if i % 2 == 0 else 1.08); lst.append(o); k += 1
            tt = e2
    else:
        _, s, e, nm, ss = p; n = round(e * FPS) - round(s * FPS)
        o = f"{D}/pieces/v{k:02d}.mp4"; render(GB, SRC[nm], ss, n, o, 1.0); lst.append(o); k += 1
# cartela final (fundo escuro, o HTML desenha)
nE = round(TOT * FPS) - round(t * FPS); o = f"{D}/pieces/v{k:02d}.mp4"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x06112B:s=1080x1920:r={FPS}", "-frames:v", str(nE),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", o], check=True); lst.append(o)
open(f"{D}/pieces/list.txt", "w").write("".join(f"file '{x}'\n" for x in lst))
# áudio: trechos A exatos + silêncio no final
af = []; ins = []
for i, (nm, a, n, t0) in enumerate(segs):
    d = n / FPS
    af.append(f"[{i}:a]atrim={a}:{a + d},asetpts=PTS-STARTPTS,highpass=f=80,apad,atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={d - 0.03:.3f}:d=0.03[a{i}]"); ins.append(f"[a{i}]")
fc = ";".join(af) + f";{''.join(ins)}concat=n={len(segs)}:v=0:a=1,apad,atrim=0:{TOT:.3f},acompressor=threshold=-20dB:ratio=3,loudnorm=I=-15:TP=-1.5:LRA=7[a]"
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
for nm, a, n, t0 in segs: cmd += ["-i", SRC[nm]]
cmd += ["-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-filter_complex", fc, "-map", f"{len(segs)}:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", f"{D}/plate.mp4"]
subprocess.run(cmd, check=True)
words = []
for i, (nm, a, n, t0) in enumerate(segs):
    for ch in C[nm]:
        for w in ch["words"]:
            if a - 0.02 <= w[0] < a + n / FPS - 0.05 and not w[2].startswith("Maruoka") and w[2] not in ("R", "$", "50."):
                words.append([round(w[0] - a + t0, 3), round(w[1] - a + t0, 3), w[2]])
json.dump({"dur": round(round(TOT * FPS) / FPS, 3), "segs": [[s[0], s[1], s[2] / FPS, s[3]] for s in segs], "broll": bt, "words": words, "end": t},
          open(f"{D}/plan.json", "w"), ensure_ascii=False, indent=1)
print("total", TOT, "fala", t)
