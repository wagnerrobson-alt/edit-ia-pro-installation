import json, subprocess, numpy as np, os
from PIL import Image, ImageOps
B = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D = f"{B}/recap2"; S = f"{D}/src"; FPS = 30
beats = np.load(f"{B}/func/beats.npy"); M0 = 96.0
bt = [b - M0 for b in beats if b >= M0]
i_drop = next(i for i, b in enumerate(bt) if b >= 102 - M0 - 0.05)
PRE = [("f12.mp4", 4.0), ("f13.mp4", 0.5), ("f04.jpg", 0), ("f12.mp4", 8.5)]
FAST = [("f13.mp4", 12.0), ("f15.mp4", 20.0), ("f14.mp4", 24.5), ("f13.mp4", 44.5), ("f13.mp4", 36.5), ("f05.jpg", 0), ("f14.mp4", 28.0),
        ("f15.mp4", 44.0), ("f13.mp4", 56.0), ("f08.jpg", 0), ("f14.mp4", 12.0), ("f13.mp4", 4.5), ("f09.jpg", 0), ("f03.jpg", 0),
        ("f13.mp4", 28.0), ("f14.mp4", 4.0), ("f06.jpg", 0), ("f13.mp4", 20.0), ("f15.mp4", 52.0), ("f02.jpg", 0)]
SLOW = [("f13.mp4", 8.3), ("f13.mp4", 40.5), ("f14.mp4", 48.2), ("f10.jpg", 0)]
cuts = [0.0]
step = i_drop // len(PRE)
for k in range(1, len(PRE)): cuts.append(bt[k * step])
cuts.append(bt[i_drop]); j = i_drop
for _ in FAST: j += 2; cuts.append(bt[j])
for _ in SLOW: j += 4; cuts.append(bt[j])
END = 3.6
order = PRE + FAST + SLOW
os.makedirs(f"{D}/pieces", exist_ok=True); lst = []
GR = "eq=contrast=1.08:saturation=1.15:gamma=0.97,colorbalance=bs=.04:bm=.03:rs=-.02,unsharp=7:7:0.8"
for k, (f, ss) in enumerate(order):
    s, e = cuts[k], cuts[k + 1]; n = round(e * FPS) - round(s * FPS); o = f"{D}/pieces/p{k:02d}.mp4"
    if f.endswith(".jpg"):
        im = ImageOps.exif_transpose(Image.open(f"{S}/{f}")).convert("RGB"); w, h = im.size
        sc = max(2160 / w, 3840 / h); im = im.resize((int(w * sc) + 1, int(h * sc) + 1), Image.LANCZOS)
        x0 = (im.width - 2160) // 2; y0 = (im.height - 3840) // 2; im.crop((x0, y0, x0 + 2160, y0 + 3840)).save(f"{D}/pieces/p{k:02d}.jpg", quality=92)
        vf = f"zoompan=z='1.0+0.08*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps={FPS},setsar=1,{GR}"
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", f"{D}/pieces/p{k:02d}.jpg", "-vf", vf]
    else:
        z = 1.0 if k < len(PRE) else 1.08
        vf = (f"trim={ss}:{ss + n / FPS + 0.3},setpts=PTS-STARTPTS,fps={FPS},scale=1080*{z}:1920*{z}:force_original_aspect_ratio=increase:flags=lanczos,"
              f"crop=1080:1920,{GR}")
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{S}/{f}", "-vf", vf]
    subprocess.run(cmd + ["-an", "-frames:v", str(n), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), o], check=True); lst.append(o)
t = cuts[-1]; nE = round((t + END) * FPS) - round(t * FPS); o = f"{D}/pieces/end.mp4"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x06112B:s=1080x1920:r={FPS}", "-frames:v", str(nE),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", o], check=True); lst.append(o)
DUR = round((round(t * FPS) + nE) / FPS, 3)
open(f"{D}/pieces/list.txt", "w").write("".join(f"file '{x}'\n" for x in lst))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-c", "copy", f"{D}/video.mp4"], check=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/video.mp4", "-ss", str(M0), "-i", f"{B}/func/src/musica.mp3",
                "-filter_complex", f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st={DUR-2.0:.2f}:d=2.0,loudnorm=I=-14:TP=-1.5[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", f"{D}/plate.mp4"], check=True)
json.dump({"dur": DUR, "drop": bt[i_drop], "cuts": cuts, "end": t}, open(f"{D}/plan.json", "w"), indent=1)
print("total", DUR, "virada", round(bt[i_drop], 2), "cartela", round(t, 2))
