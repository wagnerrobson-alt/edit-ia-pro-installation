import subprocess, os, sys
P = os.path.abspath(sys.argv[1]); SRC = os.path.join(P, "src"); OUT = os.path.join(P, "plate"); os.makedirs(OUT, exist_ok=True)
T = [0, 1.515, 2.792, 4.069, 5.346, 6.623, 7.9, 9.154, 10.454, 11.731, 13.008, 16.0]
shots = [("v3.mov",25.0),("v3.mov",70.0),("v4.mov",12.0),("v7.mov",15.0),("v5.mov",25.0),("v4.mov",40.0),
         ("v2.mov",8.0),("v3.mov",95.0),("v7.mov",40.0),("v5.mov",45.0)]
GR = "eq=contrast=1.1:saturation=1.12:brightness=0.01,colorbalance=rs=0.03:bs=-0.03"
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
files = []
for i, (f, ss) in enumerate(shots):
    d = round(T[i+1]-T[i], 3); N = round(d*30); o = os.path.join(OUT, f"s{i:02d}.mov")
    z0, z1 = (1.0, 1.08) if i % 2 == 0 else (1.08, 1.0)
    fc = (f"[0:v]fps=30,setpts=PTS-STARTPTS,{GR},split[a][b];"
          f"[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.22:saturation=0.8[bg];"
          f"[b]scale=2000:-2:flags=lanczos,zoompan=z='{z0}+({z1}-{z0})*on/{N}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s=1000x562:fps=30[fg];"
          f"[bg][fg]overlay=40:679,setsar=1")
    run(["ffmpeg","-nostdin","-v","error","-y","-ss",str(ss),"-t",str(d+0.3),"-i",os.path.join(SRC,f),"-filter_complex",fc,
         "-an","-frames:v",str(N),"-r","30","-c:v","libx264","-preset","medium","-crf","15","-pix_fmt","yuv420p",o]); files.append(o)
# foto da turma, tela cheia com zoom lento
d = round(T[-1]-T[-2], 3); N = round(d*30); o = os.path.join(OUT, "s99.mov")
fc = (f"[0:v]fps=30,{GR},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];"
      f"[b]scale=2160:-2:flags=lanczos,zoompan=z='1.0+0.06*on/{N}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.3':d=1:s=1080x1440:fps=30[fg];[bg][fg]overlay=0:200,setsar=1")
run(["ffmpeg","-nostdin","-v","error","-y","-loop","1","-t",str(d+0.2),"-i",os.path.join(SRC,"turma.jpg"),"-filter_complex",fc,
     "-frames:v",str(N),"-c:v","libx264","-crf","15","-pix_fmt","yuv420p",o]); files.append(o)
lst = os.path.join(OUT,"list.txt"); open(lst,"w").write("".join(f"file '{f}'\n" for f in files))
run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",os.path.join(P,"proj","assets","plate.mp4")])
print("plate ok")
