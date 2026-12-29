import json, os, subprocess
D = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad/natal"; FPS = 30
C = json.load(open(f"{D}/chunks.json"))
GR = "eq=contrast=1.06:saturation=1.12:brightness=0.0,colorbalance=rs=.04:gs=.01:bs=-.04:rh=.03:bh=-.03,unsharp=5:5:0.5"
# (tipo, arquivo, src_ini, dur, vol_ambiente, zoom(z0,z1), ydrop)
V1, V2, V3, V4 = (0.0, 6.35), (6.78, 13.62), (13.98, 20.40), (20.86, 31.75)
SH = [
    ("v", "IMG_8680", 0.0, 2.9, 0.9, (1.0, 1.06), 0.5),   # mesa + árvore
    ("v", "IMG_8681", 0.3, 1.5, 0.25, (1.0, 1.05), 0.45),  # placa CT FIRE
    ("p", "IMG_8683", 0, 1.2, 0.25, (1.05, 1.13), 0.5),
    ("p", "IMG_8684", 0, 1.2, 0.25, (1.13, 1.05), 0.5),
    ("p", "IMG_8685", 0, 1.3, 0.25, (1.05, 1.12), 0.5),
    ("v", "IMG_8693", 1.6, 1.7, 1.0, (1.0, 1.04), 0.4),    # "bom dia, bom dia"
    ("v", "IMG_8682", 4.6, 2.8, 0.2, (1.0, 1.05), 0.4),    # alunos chegando
    ("p", "IMG_8686", 0, 1.3, 0.2, (1.04, 1.12), 0.35),
    ("p", "IMG_8687", 0, 1.3, 0.2, (1.12, 1.04), 0.35),
    ("v", "IMG_8697", 1.0, 1.5, 0.2, (1.0, 1.05), 0.4),
    ("v", "IMG_8696", 0.0, 2.75, 1.0, (1.0, 1.03), 0.3),   # "mais um ano, meu parceiro"
    ("v", "IMG_8697", 2.5, 2.0, 0.2, (1.0, 1.05), 0.4),
    ("v", "IMG_8682", 9.8, 2.0, 0.2, (1.0, 1.05), 0.4),
    ("p", "IMG_8694", 0, 1.3, 0.2, (1.03, 1.10), 0.35),
    ("v", "IMG_8699", 1.0, 1.2, 0.2, (1.0, 1.06), 0.5),
    ("p", "IMG_8690", 0, 2.9, 0.2, (1.0, 1.07), 0.5),
    ("p", "IMG_8692", 0, 2.8, 0.2, (1.07, 1.0), 0.5),
    ("p", "IMG_8688", 0, 7.1, 0.2, (1.0, 1.08), 0.4),     # foto do grupo + texto final
]
VOICE_AT = [(V1, 1.6), (V2, None), (V3, None), (V4, None)]
os.makedirs(f"{D}/pieces", exist_ok=True)
t = 0.0; plan = []; lst = []
for k, (kind, nm, a, d, vol, (z0, z1), yd) in enumerate(SH):
    n = round(d * FPS); d = n / FPS; o = f"{D}/pieces/p{k:02d}.mp4"
    zt = f"({z0}+({z1}-{z0})*on/{n})"
    if kind == "p":
        src = f"{D}/src/{nm}.JPG"
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(src)); w, h = im.size
        tmp = f"{D}/pieces/{nm}_r.jpg"
        if w > h:  # foto deitada: fundo desfocado + foto inteira no meio
            bg = im.resize((int(w * 3840 / h), 3840)).crop((0, 0, 2160, 3840))
            from PIL import ImageFilter
            bgc = im.resize((int(w * 3840 / h), 3840)); x0 = (bgc.width - 2160) // 2
            bg = bgc.crop((x0, 0, x0 + 2160, 3840)).filter(ImageFilter.GaussianBlur(40))
            bg = Image.eval(bg, lambda v: int(v * 0.55))
            fg = im.resize((2160, int(h * 2160 / w))); bg.paste(fg, (0, (3840 - fg.height) // 2)); bg.save(tmp, quality=92)
        else:
            im = im.resize((2160, int(h * 2160 / w))); y0 = int((im.height - 3840) * 0.5); im.crop((0, y0, 2160, y0 + 3840)).save(tmp, quality=92)
        vf = (f"zoompan=z='{zt}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*{yd}':d={n}:s=1080x1920:fps={FPS},setsar=1,{GR}")
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", tmp, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
               "-filter_complex", f"[0:v]{vf}[v];[1:a]atrim=0:{d}[a]", "-map", "[v]", "-map", "[a]"]
    else:
        src = f"{D}/src/{nm}.MOV"
        vf = (f"trim={a}:{a+d+0.1},setpts=PTS-STARTPTS,fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
              f"scale=2160:3840,zoompan=z='{zt}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*{yd}':d=1:s=1080x1920:fps={FPS},setsar=1,{GR}")
        af = f"atrim={a}:{a+d},asetpts=PTS-STARTPTS,highpass=f=90,volume={vol},apad,atrim=0:{d},afade=t=in:d=0.08,afade=t=out:st={d-0.08:.3f}:d=0.08"
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-filter_complex", f"[0:v]{vf}[v];[0:a]{af}[a]", "-map", "[v]", "-map", "[a]"]
    cmd += ["-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", o]
    subprocess.run(cmd, check=True)
    plan.append({"nm": nm, "start": round(t, 3), "dur": d}); lst.append(f"file '{o}'"); print(k, nm, f"{t:.2f}+{d:.2f}", flush=True); t += d
DUR = round(t, 3)
open(f"{D}/pieces/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-c", "copy", f"{D}/plate_raw.mov"], check=True)
# onde cada bloco da narração entra (logo depois das falas reais)
st = [p["start"] for p in plan]
at = [1.6, st[6], st[11], st[15]]
segs = [V1, V2, V3, V4]
fil = []; ins = []
for i, ((a, b), t0) in enumerate(zip(segs, at)):
    fil.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.05:.3f}:d=0.05,adelay={int(t0*1000)}|{int(t0*1000)}[v{i}]"); ins.append(f"[v{i}]")
words = []
for i, ((a, b), t0) in enumerate(zip(segs, at)):
    for ch in C["voz"]:
        for w in ch["words"]:
            if a - 0.02 <= w[0] < b:
                words.append([round(w[0] - a + t0, 3), round(w[1] - a + t0, 3), w[2].replace("City", "CT").replace("Família", "família")])
for nm, idx, a, b in [("IMG_8693", 5, 1.6, 3.3), ("IMG_8696", 10, 0.0, 2.75)]:
    for ch in C[nm]:
        for w in ch["words"]:
            if a <= w[0] < b - 0.1: words.append([round(w[0] - a + st[idx], 3), round(w[1] - a + st[idx], 3), w[2]])
words.sort()
fc = ";".join(fil) + f";[0:a]volume=1.0[amb];[amb]{''.join(ins)}amix=inputs={len(ins)+1}:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5:LRA=9,atrim=0:{DUR}[a]"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/plate_raw.mov", "-i", f"{D}/voz.mp3", "-filter_complex", fc,
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", f"{D}/plate.mp4"], check=True)
json.dump({"dur": DUR, "shots": plan, "words": words, "voice_at": at}, open(f"{D}/plan.json", "w"), ensure_ascii=False, indent=1)
print("total", DUR, "voz em", at)
