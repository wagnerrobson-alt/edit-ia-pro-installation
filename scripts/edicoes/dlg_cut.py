import json, os, subprocess, sys
D = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad/dialogo"
C = json.load(open(f"{D}/chunks.json"))
FPS = 30
# (clip, start, end, zoom, part)  part: m=main, b=blooper, card=black card
SEG = [
    ("8629", 0.00, None, 1.00, "m", "6?"),
    ("8620", 3.20, 12.70, 1.12, "m", None),
    ("8630", 0.00, 4.36, 1.00, "m", None),
    ("8621", 0.45, None, 1.12, "m", "que..."),
    ("8632", 0.00, None, 1.00, "m", "crédito."),
    ("8624", 10.00, None, 1.12, "m", "bolso."),
    ("8633", 0.45, None, 1.00, "m", "gente!"),
    ("card", 0, 1.4, 1, "t", None),
    ("8631", 0.00, 8.40, 1.00, "b", None),
    ("8619", 3.45, 7.27, 1.12, "b", None),
    ("8636", 1.95, 9.07, 1.00, "b", None),
    ("8637", 2.45, 8.14, 1.00, "b", None),
    ("8641", 1.30, 6.95, 1.00, "b", None),
    ("8640", 4.75, 8.40, 1.00, "b", None),
    ("8625", 0.00, 2.27, 1.12, "b", None),
    ("card", 0, 2.6, 1, "e", None),
]
FIX = {"R": None, "$": None}
CENS = {"caralho,": "c*****o,"}
def words(clip, a, b):
    out = []
    for ch in C[f"IMG_{clip}"]:
        for w in ch["words"]:
            if a - 0.05 <= w[0] < b - 0.05: out.append([w[0], w[1], w[2]])
    # junta "R" "$" "138" -> "R$138"
    res = []
    i = 0
    while i < len(out):
        if out[i][2] == "R" and i + 2 < len(out) and out[i+1][2] == "$":
            res.append([out[i][0], out[i+2][1], "R$" + out[i+2][2]]); i += 3; continue
        res.append(out[i]); i += 1
    for w in res:
        w[2] = CENS.get(w[2], w[2]).replace("Fire", "FIRE")
    return res

os.makedirs(f"{D}/pieces", exist_ok=True)
t = 0.0; plan = []; lst = []
for k, (clip, a, b, z, part, endw) in enumerate(SEG):
    if b is None:
        for ch in C[f"IMG_{clip}"]:
            for w in ch["words"]:
                if w[2] == endw: b = round(w[1] + 0.35, 2)
    n = round((b - a) * FPS); d = n / FPS
    o = f"{D}/pieces/p{k:02d}.mp4"
    if clip == "card":
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x0b0b0b:s=1080x1920:r={FPS}",
               "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-frames:v", str(n), "-af", f"atrim=0:{d}",
               "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", o]
        ws = []
    else:
        cw = f"2160/{z}"; ch_ = f"3840/{z}"
        vf = (f"trim={a}:{b},setpts=PTS-STARTPTS,fps={FPS},crop={cw}:{ch_}:(iw-ow)/2:(ih-oh)*0.30,"
              f"scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=1.10:brightness=0.01,unsharp=5:5:0.5")
        af = f"atrim={a}:{b},asetpts=PTS-STARTPTS,highpass=f=80,apad,atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03"
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/src/IMG_{clip}.MOV", "-filter_complex",
               f"[0:v]{vf}[v];[0:a]{af}[a]", "-map", "[v]", "-map", "[a]", "-frames:v", str(n),
               "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", o]
        ws = [[round(w[0] - a + t, 3), round(w[1] - a + t, 3), w[2]] for w in words(clip, a, b)]
    subprocess.run(cmd, check=True)
    plan.append({"clip": clip, "part": part, "start": round(t, 3), "dur": d, "words": ws})
    lst.append(f"file '{o}'")
    print(k, clip, part, f"{t:.2f}+{d:.2f}", " ".join(w[2] for w in ws))
    t += d
open(f"{D}/pieces/list.txt", "w").write("\n".join(lst) + "\n")
json.dump({"dur": round(t, 3), "segs": plan}, open(f"{D}/plan.json", "w"), ensure_ascii=False, indent=1)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt",
                "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", f"{D}/plate.mp4"], check=True)
print("total", round(t, 2))
