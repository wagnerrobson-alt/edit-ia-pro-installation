import subprocess, os, sys, json
P = os.path.abspath(sys.argv[1]); SRC = os.path.join(P, "src"); OUT = os.path.join(P, "plate"); os.makedirs(OUT, exist_ok=True)
FPS = 30
GRADE = "eq=contrast=1.1:saturation=1.05:brightness=-0.01,colorbalance=rs=0.02:bs=-0.02:rh=0.02:bh=-0.02,vignette=PI/5.5"
T=[0,2.133,3.733,5.333,6.933,8.533,10.133,11.733,13.333,14.9,16.5,18.133,20.0]
def D(i): return round(T[i+1]-T[i],3)
shots = [
  dict(n=1, kind="v", f="IMG_8563.mp4", ss=9.0, d=D(0), z=(1.00,1.10), dx=0.0),
  dict(n=2, kind="v", f="IMG_8560.mp4", ss=1.0, d=D(1), z=(1.00,1.08), dx=0.0),
  dict(n=3, kind="v", f="IMG_8560.mp4", ss=11.0, d=D(2), z=(1.10,1.18), dx=0.0),
  dict(n=4, kind="v", f="IMG_8562.mp4", ss=1.0, d=D(3), z=(1.00,1.08), dx=0.0),
  dict(n=5, kind="v", f="IMG_8562.mp4", ss=8.0, d=D(4), z=(1.00,1.07), dx=0.0),
  dict(n=6, kind="v", f="IMG_8563.mp4", ss=21.5, d=D(5), z=(1.00,1.08), dx=0.0),
  dict(n=7, kind="v", f="IMG_8563.mp4", ss=28.0, d=D(6), z=(1.10,1.18), dx=0.0),
  dict(n=8, kind="v", f="IMG_8564.mp4", ss=0.5, d=D(7), z=(1.00,1.08), dx=0.0),
  dict(n=9, kind="v", f="IMG_8564.mp4", ss=8.5, d=D(8), z=(1.08,1.16), dx=0.0),
  dict(n=10, kind="v", f="IMG_8565.mp4", ss=2.0, d=D(9), z=(1.00,1.08), dx=0.0),
  dict(n=11, kind="v", f="IMG_8565.mp4", ss=7.5, d=D(10), z=(1.08,1.16), dx=0.0),
  dict(n=12, kind="ramp", f="IMG_8563.mp4", ss=31.5, d=D(11), z=(1.00,1.12), dx=0.0, n1=0.6, slow=0.5),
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
lst = os.path.join(OUT, "list.txt"); open(lst,"w").write("".join(f"file '{f}'\n" for f in files))
run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",os.path.join(P,"proj","assets","plate.mp4")])
print("plate ok")
