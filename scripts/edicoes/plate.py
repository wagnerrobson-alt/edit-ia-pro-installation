import subprocess, os, sys, json
P = os.path.abspath(sys.argv[1]); SRC = os.path.join(P, "src"); OUT = os.path.join(P, "plate"); os.makedirs(OUT, exist_ok=True)
FPS = 30
GRADE = "eq=contrast=1.08:saturation=0.92:brightness=-0.01,colorbalance=rs=0.04:gs=0.0:bs=-0.04:rh=0.03:bh=-0.03,vignette=PI/5"
shots = [
  dict(n=1, kind="v", f="160111f4-IMG_8156.mp4", ss=52.0, d=2.5, z=(1.00,1.12), dx=-0.02),
  dict(n=2, kind="v", f="b17b297f-IMG_8152.mp4", ss=4.4,  d=2.5, z=(1.04,1.14), dx=0.02),
  dict(n=3, kind="v", f="dff9fc2b-IMG_8151.mp4", ss=5.6,  d=2.5, z=(1.00,1.12), dx=-0.02),
  dict(n=4, kind="i", f="dc67afe1-image.jpg",    d=2.5, z=(1.00,1.12), dx=0.03),
  dict(n=5, kind="i", f="aed89e5e-image.webp",   d=2.5, z=(1.00,1.10), dx=-0.03),
  dict(n=6, kind="i", f="1fd1d542-image.webp",   d=2.5, z=(1.02,1.12), dx=0.03),
  dict(n=7, kind="i", f="522e39a1-image.webp",   d=2.5, z=(1.00,1.10), dx=-0.02),
  dict(n=8, kind="ramp", f="83b1f554-IMG_8148.mov", ss=5.4, d=3.5, z=(1.00,1.12), dx=0.0, n1=2.0, slow=0.5),
  dict(n=9, kind="v", f="dff9fc2b-IMG_8151.mp4", ss=15.6, d=1.0, z=(1.06,1.12), dx=0.0),
]
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
def zoomchain(d, z, dx, W2=2160, H2=3840):
    z0, z1 = z; N = d*30
    zt = f"({z0}+({z1}-{z0})*(1-pow(1-on/{N},2)))"
    x = f"(iw-iw/zoom)/2+{dx}*iw*(on/{N}-0.5)"
    return (f"scale={W2}:{H2}:force_original_aspect_ratio=increase:flags=lanczos,crop={W2}:{H2},"
            f"zoompan=z='{zt}':x='{x}':y='(ih-ih/zoom)/2':d=1:s=1080x1920:fps=30,setsar=1")
files = []
for s in shots:
    o = os.path.join(OUT, f"s{s['n']:02d}.mov"); src = os.path.join(SRC, s["f"]); d = s["d"]; N = round(d*FPS)
    if s["kind"] == "i":
        vf = f"fps={FPS},setpts=N/{FPS}/TB," + zoomchain(d, s["z"], s["dx"]) + ",tmix=frames=2," + GRADE
        cmd = ["ffmpeg","-nostdin","-v","error","-y","-loop","1","-t",str(d+0.2),"-i",src,"-vf",vf]
    elif s["kind"] == "v":
        vf = f"fps={FPS},setpts=PTS-STARTPTS," + zoomchain(d, s["z"], s["dx"]) + ",tmix=frames=2," + GRADE
        cmd = ["ffmpeg","-nostdin","-v","error","-y","-ss",str(s["ss"]),"-t",str(d+0.3),"-i",src,"-vf",vf]
    else:  # speed ramp: normal n1 s, then slow
        n1, sl = s["n1"], s["slow"]; rest = (d - n1) * sl
        vf = (f"fps={FPS},setpts=PTS-STARTPTS,split[a][b];[a]trim=0:{n1},setpts=PTS-STARTPTS[a1];"
              f"[b]trim={n1}:{n1+rest+0.1},setpts=(PTS-STARTPTS)/{sl},minterpolate=fps={FPS}:mi_mode=blend[b1];"
              f"[a1][b1]concat=n=2:v=1:a=0,setpts=N/{FPS}/TB," + zoomchain(d, s["z"], s["dx"]) + ",tmix=frames=2," + GRADE)
        cmd = ["ffmpeg","-nostdin","-v","error","-y","-ss",str(s["ss"]),"-t",str(n1+rest+0.4),"-i",src,"-filter_complex",vf]
    cmd += ["-an","-frames:v",str(N),"-r",str(FPS),"-c:v","libx264","-preset","medium","-crf","14","-pix_fmt","yuv420p",o]
    run(cmd); files.append(o); print("ok", o, flush=True)
# end card plate: black 3 s
o = os.path.join(OUT, "s10.mov")
run(["ffmpeg","-nostdin","-v","error","-y","-f","lavfi","-i","color=c=0x070707:s=1080x1920:r=30","-frames:v","90","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",o]); files.append(o)
lst = os.path.join(OUT, "list.txt"); open(lst,"w").write("".join(f"file '{f}'\n" for f in files))
run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",os.path.join(P,"proj","assets","plate.mp4")])
print("plate ok")
