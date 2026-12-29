import json, os, subprocess, numpy as np
B = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"
D = f"{B}/costas"; FPS = 30
beats = np.load(f"{B}/func/beats.npy"); M0 = 101.912; T0 = 2.30
bt = [T0 + (b - M0) for b in beats if b >= M0 - 1e-6]
def beat(n): return round(bt[n], 3)
# (clip, src_start, timeline_end, zoom, speed, ydrop)
SHOTS = [
    ("IMG_8643.mov", 1.15, 1.30, 1.00, 1.0, 0.5),   # pino
    ("IMG_8645.mp4", 12.9, T0, 1.00, 1.0, 0.5),     # mão pega a barra
    ("IMG_8648.mp4", 6.0, beat(8), 1.00, 1.0, 0.3), # puxada de costas, diagonal
    ("IMG_8645.mp4", 16.0, beat(12), 1.15, 1.0, 0.5),  # pegada em close
    ("IMG_8646.mp4", 7.0, beat(17), 1.00, 1.0, 0.3),   # remada de frente
    ("IMG_8647.mp4", 6.85, beat(23), 1.30, 1.0, 0.0),  # expressão no esforço
    ("IMG_8644.mp4", 12.0, beat(33), 1.00, 1.0, 0.3),  # repetição inteira controlada
    ("IMG_8648.mp4", 20.0, beat(39), 1.12, 1.0, 0.2),
    ("IMG_8646.mp4", 13.5, beat(45), 1.00, 1.0, 0.3),
    ("IMG_8645.mp4", 18.0, beat(50), 1.15, 1.0, 0.5),
    ("IMG_8647.mp4", 19.55, beat(54), 1.00, 1.0, 0.2),  # solta o aparelho
    ("IMG_8647.mp4", 5.20, beat(64) + 0.45, 1.08, 0.5, 0.0),  # olha para a câmera (câmera lenta)
]
os.makedirs(f"{D}/pieces", exist_ok=True)
t = 0.0; plan = []; lst = []
GR = "eq=contrast=1.10:saturation=1.12:brightness=-0.01,colorbalance=rs=.03:gs=0:bs=-.03:rm=.02:bm=-.02,unsharp=5:5:0.7,vignette=PI/5"
for k, (clip, a, tend, z, sp, yd) in enumerate(SHOTS):
    n = round((tend - t) * FPS); d = n / FPS; srcd = d * sp
    o = f"{D}/pieces/c{k:02d}.mp4"
    slow = f",setpts={1/sp}*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc" if sp != 1 else ""
    vf = (f"trim={a}:{a+srcd+0.1},setpts=PTS-STARTPTS,fps={FPS}{slow},"
          f"crop=iw/{z}:ih/{z}:(iw-ow)/2:(ih-oh)*{yd},scale=1080:1920:flags=lanczos,{GR}")
    af = f"atrim={a}:{a+srcd},asetpts=PTS-STARTPTS" + (f",atempo={sp}" if sp != 1 else "") + f",apad,atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={max(d-0.03,0):.3f}:d=0.03"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/src/{clip}", "-filter_complex", f"[0:v]{vf}[v];[0:a]{af}[a]",
                    "-map", "[v]", "-map", "[a]", "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", o], check=True)
    plan.append({"clip": clip, "start": round(t, 3), "dur": d}); lst.append(f"file '{o}'")
    print(k, clip, f"{t:.2f}+{d:.2f}"); t += d
open(f"{D}/pieces/list.txt", "w").write("\n".join(lst) + "\n")
json.dump({"dur": round(t, 3), "shots": plan, "music_in": T0}, open(f"{D}/plan.json", "w"), indent=1)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-c", "copy", f"{D}/plate_raw.mov"], check=True)
# mix: som original cheio até a música entrar, depois baixo; música baixa no final
dur = t; tl = plan[-1]["start"]
mix = (f"[0:a]volume='if(lt(t,{T0}),1.0,0.28)':eval=frame[amb];"
       f"[1:a]atrim=0:{dur-T0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,volume='if(lt(t,{tl-T0:.3f}),0.9,0.9-0.6*min(1,(t-{tl-T0:.3f})/0.5))':eval=frame,afade=t=out:st={dur-T0-1.2:.3f}:d=1.2,adelay={int(T0*1000)}|{int(T0*1000)},apad[mus];"
       f"[amb][mus]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95,atrim=0:{dur:.3f}[a]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/plate_raw.mov", "-ss", str(M0), "-i", f"{B}/func/src/musica.mp3",
                "-filter_complex", mix, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", f"{D}/plate.mp4"], check=True)
print("total", round(dur, 2))
