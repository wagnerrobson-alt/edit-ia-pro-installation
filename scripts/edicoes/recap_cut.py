import json, subprocess, numpy as np, os
B = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D = f"{B}/recap"; FPS = 30
C = json.load(open(f"{D}/cand.json"))
beats = np.load(f"{B}/func/beats.npy"); M0 = 96.0
bt = [b - M0 for b in beats if b >= M0]
# índice da primeira batida depois da virada (102s)
i_drop = next(i for i, b in enumerate(bt) if b >= 102 - M0 - 0.05)
cuts = [0.0]
pre = [0, 2, 1, 33]
step = max(1, i_drop // len(pre))
for k in range(1, len(pre)): cuts.append(bt[k * step] if k * step < i_drop else bt[i_drop - 1])
cuts.append(bt[i_drop])
fast = [5, 6, 3, 8, 12, 16, 18, 24, 25, 13, 20, 7, 4, 22, 10, 19, 34, 14, 23, 21, 11]
slow = [28, 29, 26, 27, 31]
j = i_drop
for _ in fast: j += 2; cuts.append(bt[j])
for _ in slow: j += 4; cuts.append(bt[j])
order = pre + fast + slow
ph_start = cuts[-1]
PH = [("photo", "/root/.claude/uploads/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/a67afc62-image.jpg", bt[j + 8] - ph_start),
      ("photo", f"{B}/natal/src/IMG_8688.JPG", 4.0)]
os.makedirs(f"{D}/pieces", exist_ok=True); lst = []; plan = []
GR = "eq=contrast=1.08:saturation=1.1,unsharp=5:5:0.5"
for k, ci in enumerate(order):
    f, ss = C[ci]; s, e = cuts[k], cuts[k + 1]; n = round(e * FPS) - round(s * FPS); o = f"{D}/pieces/p{k:02d}.mp4"
    z = 1.0 if k < len(pre) else 1.06
    vf = (f"trim={ss}:{ss + n / FPS + 0.3},setpts=PTS-STARTPTS,fps={FPS},scale=1080*{z}:1920*{z}:force_original_aspect_ratio=increase,"
          f"crop=1080:1920,{GR}")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{B}/{f}", "-vf", vf, "-an", "-frames:v", str(n), "-c:v", "libx264", "-crf", "16",
                    "-pix_fmt", "yuv420p", "-r", str(FPS), o], check=True)
    lst.append(o); plan.append({"src": f, "start": round(s, 3), "dur": round(n / FPS, 3)})
t = ph_start
from PIL import Image, ImageOps
for k, (_, f, d) in enumerate(PH):
    n = round((t + d) * FPS) - round(t * FPS); o = f"{D}/pieces/ph{k}.mp4"
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB"); w, h = im.size
    sc = max(2160 / w, 3840 / h); im = im.resize((int(w * sc) + 1, int(h * sc) + 1))
    x0 = (im.width - 2160) // 2; y0 = int((im.height - 3840) * 0.4); im.crop((x0, y0, x0 + 2160, y0 + 3840)).save(f"{D}/pieces/ph{k}.jpg", quality=92)
    vf = f"zoompan=z='1.0+0.06*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.4':d={n}:s=1080x1920:fps={FPS},setsar=1,{GR}"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", f"{D}/pieces/ph{k}.jpg", "-vf", vf, "-frames:v", str(n),
                    "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", o], check=True)
    lst.append(o); plan.append({"src": f, "start": round(t, 3), "dur": round(n / FPS, 3)}); t += n / FPS
DUR = round(round(t * FPS) / FPS, 3)
open(f"{D}/pieces/list.txt", "w").write("".join(f"file '{x}'\n" for x in lst))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-c", "copy", f"{D}/video.mp4"], check=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/video.mp4", "-ss", str(M0), "-i", f"{B}/func/src/musica.mp3",
                "-filter_complex", f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st={DUR-1.8:.2f}:d=1.8,loudnorm=I=-14:TP=-1.5[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", f"{D}/plate.mp4"], check=True)
json.dump({"dur": DUR, "drop": bt[i_drop], "shots": plan, "ph": ph_start}, open(f"{D}/plan.json", "w"), indent=1)
print("total", DUR, "drop", round(bt[i_drop], 2), "fotos em", round(ph_start, 2))
