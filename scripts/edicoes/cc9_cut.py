import json, subprocess, os
D = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad/cc9"; FPS = 30
GR = ("eq=contrast=1.12:saturation=0.85:brightness=-0.02:gamma=0.96,"
      "colorbalance=rs=-0.04:gs=0.0:bs=0.05:rm=0.03:bm=-0.01:rh=0.06:gh=0.02:bh=-0.05,vignette=PI/4.2,noise=alls=5:allf=t")
W = (1.0, .5, .45); WIDE2 = (1.18, .58, .42); WAG = (1.5, .74, .40); ARN = (1.5, .42, .40)
SEG = [
    ("IMG_8960", 103.6, 110.5, (1.0, .5, .5), (1.15, .4, .5)),
    ("IMG_8960", 110.5, 118.8, (1.9, .33, .52), (2.0, .33, .52)),
    ("IMG_8960", 118.9, 124.0, (2.2, .30, .50), (2.3, .30, .50)),
    ("IMG_8961", 12.6, 17.1, W, WIDE2), ("IMG_8961", 18.0, 19.5, WIDE2, WIDE2), ("IMG_8961", 20.5, 23.1, WIDE2, (1.25, .6, .42)),
    ("IMG_8961", 49.6, 56.8, WAG, (1.6, .74, .40)), ("IMG_8961", 88.8, 99.4, W, WIDE2), ("IMG_8961", 116.0, 122.4, WAG, (1.6, .74, .4)),
    ("IMG_8961", 135.7, 139.1, WIDE2, (1.25, .6, .42)), ("IMG_8961", 155.0, 164.5, (1.25, .6, .42), WIDE2), ("IMG_8961", 164.7, 175.0, WAG, (1.6, .74, .4)),
    ("IMG_8961", 175.3, 185.7, W, WIDE2), ("IMG_8961", 188.2, 197.4, WAG, (1.6, .74, .4)), ("IMG_8961", 219.9, 225.3, ARN, (1.6, .42, .4)),
    ("IMG_8961", 226.0, 234.6, WIDE2, W),
]
os.makedirs(f"{D}/pieces", exist_ok=True); lst = []; MAP = []; t = 0.0
for k, (c, a, b, (z0, x0, y0), (z1, x1, y1)) in enumerate(SEG):
    n = round((b - a) * FPS); d = n / FPS; o = f"{D}/pieces/p{k:02d}.mp4"
    e = f"(0.5-0.5*cos(PI*on/{n}))"
    z = f"({z0}+({z1}-{z0})*{e})"; cx = f"({x0}+({x1}-{x0})*{e})"; cy = f"({y0}+({y1}-{y0})*{e})"
    vf = (f"trim={a}:{a + d + 0.2},setpts=PTS-STARTPTS,fps={FPS},scale=1080:1920:flags=lanczos,scale=2160:3840,"
          f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))':d=1:s=1080x1920:fps={FPS},unsharp=5:5:0.6,{GR}")
    af = f"atrim={a}:{a + d},asetpts=PTS-STARTPTS,highpass=f=80,apad,atrim=0:{d},afade=t=in:d=0.04,afade=t=out:st={d - 0.06:.3f}:d=0.06"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/src/{c}.mp4", "-filter_complex", f"[0:v]{vf}[v];[0:a]{af}[a]", "-map", "[v]", "-map", "[a]",
                    "-frames:v", str(n), "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", o], check=True)
    lst.append(f"file '{o}'"); MAP.append([c, a, b, round(t, 3)]); t += d; print(k, c, a, round(t, 2), flush=True)
DUR = round(t + 4.0, 3)  # +4 s cartela final
open(f"{D}/pieces/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-vf", f"setpts=N/30/TB,tpad=stop_mode=add:stop_duration=4:color=black",
                "-af", f"apad,atrim=0:{DUR},acompressor=threshold=-20dB:ratio=3,loudnorm=I=-15:TP=-1.5:LRA=7", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "pcm_s16le", "-ar", "48000", f"{D}/plate_raw.mov"], check=True)
# trilha de Natal baixinha por baixo das falas
fc = (f"[0:a]asplit[v][sc];[1:a]aresample=48000,volume=0.5,apad,atrim=0:{DUR},afade=t=in:d=1.5,afade=t=out:st={DUR - 2.5}:d=2.5[m];"
      f"[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=500[dm];[v][dm]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/plate_raw.mov", "-stream_loop", "-1", "-i", f"{D}/../natal/noite_feliz.wav", "-filter_complex", fc,
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", f"{D}/plate.mp4"], check=True)
json.dump({"dur": DUR, "map": MAP, "speech_end": round(t, 3)}, open(f"{D}/plan.json", "w"), indent=1); print("total", DUR)
