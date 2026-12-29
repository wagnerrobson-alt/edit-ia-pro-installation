import json, os, subprocess, numpy as np
from PIL import Image, ImageOps, ImageFilter
B = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D = f"{B}/jo"; S = f"{D}/src"; FPS = 30
beats = list(np.load(f"{D}/mbeats.npy"))
DUR = 48.0
def snap(t): return min(beats, key=lambda b: abs(b - t))
GR = ("eq=contrast=1.12:saturation=0.88:brightness=-0.02:gamma=0.97,"
      "colorbalance=rs=-0.05:gs=0.0:bs=0.06:rm=0.02:bm=-0.01:rh=0.06:gh=0.02:bh=-0.05,"
      "vignette=PI/4.2,noise=alls=5:allf=t")
# (fonte, início na fonte, velocidade)
INTRO = [("photo:foto_7B36.jpg", 0, 1.0), ("IMG_8891", 3.0, 0.7)]
VERSE = [('IMG_8884', 4.0, 0.6), ('IMG_8894', 20.5, 0.6), ('IMG_8874', 14.0, 0.6), ('IMG_8882', 6.0, 0.6), ('IMG_8878', 1.5, 0.6), ('IMG_8889', 1.5, 0.6), ('IMG_8889', 13.5, 0.6), ('IMG_8888', 4.5, 0.6), ('IMG_8886', 1.0, 0.6), ('IMG_8879', 18.0, 0.6), ('IMG_8879', 21.5, 0.6), ('IMG_8876', 17.5, 0.6), ('IMG_8871', 7.5, 0.6), ('IMG_8878', 6.0, 0.6)]
FAST = [('IMG_8887', 13.15, 1), ('IMG_8887', 23.65, 1), ('IMG_8879', 12.15, 1), ('IMG_8879', 29.65, 1), ('IMG_8879', 15.15, 1), ('IMG_8886', 7.15, 1), ('IMG_8887', 10.15, 1), ('IMG_8885', 27.65, 1), ('IMG_8887', 3.15, 1), ('IMG_8887', 20.65, 1), ('IMG_8888', 0.65, 1), ('IMG_8882', 0.65, 1), ('IMG_8894', 0.65, 1), ('IMG_8885', 34.65, 1), ('IMG_8885', 13.15, 1), ('IMG_8894', 13.15, 1)]
CHORUS = [('IMG_8889', 5.5, 0.6), ('IMG_8889', 8.5, 0.6), ('IMG_8878', 12.0, 0.6), ('IMG_8885', 37.5, 0.6)]
OUTRO = [("photo:IMG_8898.JPG", 0, 1.0)]
cuts = [0.0, snap(3.5), snap(7.4)]
t = cuts[-1]
for _ in VERSE: t = snap(t + 1.4); cuts.append(t)
t = snap(27.0); cuts[-1] = t
for _ in FAST: t = snap(t + 0.7); cuts.append(t)
t = snap(38.0); cuts[-1] = t
for _ in CHORUS: t = snap(t + 1.4); cuts.append(t)
cuts[-1] = snap(43.5); cuts.append(DUR)
SH = INTRO + VERSE + FAST + CHORUS + OUTRO
assert len(cuts) == len(SH) + 1, (len(cuts), len(SH))
os.makedirs(f"{D}/pieces", exist_ok=True); lst = []; plan = []
for k, ((src, ss, sp), a, b) in enumerate(zip(SH, cuts[:-1], cuts[1:])):
    n = round(b * FPS) - round(a * FPS); o = f"{D}/pieces/p{k:02d}.mp4"
    if src.startswith("photo:"):
        im = ImageOps.exif_transpose(Image.open(f"{S}/{src[6:]}")).convert("RGB"); w, h = im.size
        if w > h:
            bg = im.resize((int(w * 1920 / h), 1920)); x0 = (bg.width - 1080) // 2
            bg = bg.crop((x0, 0, x0 + 1080, 1920)).filter(ImageFilter.GaussianBlur(30)); bg = Image.eval(bg, lambda v: int(v * .45))
            fg = im.resize((1080, int(h * 1080 / w))); bg.paste(fg, (0, (1920 - fg.height) // 2)); img = bg
        else:
            img = im.resize((1080, int(h * 1080 / w))); y0 = (img.height - 1920) // 2; img = img.crop((0, y0, 1080, y0 + 1920))
        img = img.resize((2160, 3840)); img.save(f"{D}/pieces/p{k:02d}.jpg", quality=92)
        vf = f"zoompan=z='1.0+0.06*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps={FPS},setsar=1,{GR}"
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", f"{D}/pieces/p{k:02d}.jpg", "-vf", vf]
    else:
        srcd = n / FPS * sp
        slow = f",setpts={1/sp:.4f}*PTS,minterpolate=fps={FPS}:mi_mode=blend" if sp != 1 else ""
        vf = (f"trim={ss}:{ss + srcd + 0.2},setpts=PTS-STARTPTS,fps={FPS},scale=1080:1920:flags=lanczos{slow},"
              f"zoompan=z='1.03+0.05*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s=1080x1920:fps={FPS},{GR}")
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{S}/{src}.MOV", "-vf", vf]
    subprocess.run(cmd + ["-an", "-frames:v", str(n), "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS), o], check=True)
    lst.append(f"file '{o}'"); plan.append({"src": src, "ss": ss, "start": round(a, 3), "end": round(b, 3)}); print(k, src, round(a, 2), flush=True)
open(f"{D}/pieces/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-vf", "setpts=N/30/TB",
                "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", f"{D}/plate.mp4"], check=True)
json.dump(plan, open(f"{D}/plan.json", "w"), indent=1); print("ok")
