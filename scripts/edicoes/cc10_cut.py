import json, subprocess, os
D="/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad/cc10"; FPS=30; SP=1.12
C=json.load(open(f"{D}/c.json"))
ORDER=["IMG_8968","IMG_8970","IMG_8971","IMG_8972","IMG_8973"]
DROP={"IMG_8968":[(8.2,9.0),(40.8,43.4)],"IMG_8971":[(24.0,24.9),(30.0,36.2)],"IMG_8972":[(32.8,47.0)],"IMG_8973":[(32.5,36.1)]}
FIX={"bombeira,":"bobeira.","Estasiado":"extasiado.","Rapaziada,":"Rapaziada,"}
GR="eq=contrast=1.06:saturation=1.1:brightness=-0.01,unsharp=5:5:0.5"
segs=[]
for c in ORDER:
    ws=[w for ch in C[c] for w in ch["words"] if not any(a<=w[0]<b for a,b in DROP.get(c,[]))]
    cur=None
    for w in ws:
        if cur and w[0]-cur[1]<0.32: cur[1]=w[1]; cur[2].append(w)
        else:
            if cur: segs.append((c,)+tuple(cur))
            cur=[w[0],w[1],[w]]
    segs.append((c,)+tuple(cur))
os.makedirs(f"{D}/pieces",exist_ok=True); lst=[]; caps=[]; t=0.0; zoom=False
for k,(c,a,b,ws) in enumerate(segs):
    a=max(0,a-0.07); b=b+0.12
    n=max(4,round((b-a)/SP*FPS)); d=n/FPS; o=f"{D}/pieces/p{k:03d}.mp4"
    z=1.13 if zoom else 1.0; zoom=not zoom if (b-a)>1.2 else zoom
    vf=(f"trim={a}:{b+0.3},setpts=(PTS-STARTPTS)/{SP},fps={FPS},scale={round(1080*z)}:{round(1920*z)},crop=1080:1920:(iw-1080)/2:(ih-1920)*0.35,{GR}")
    af=f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={SP},apad,atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04"
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",f"{D}/src/{c}.mp4","-filter_complex",f"[0:v]{vf}[v];[0:a]{af}[a]","-map","[v]","-map","[a]","-frames:v",str(n),
        "-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p","-r","30","-c:a","pcm_s16le","-ar","48000","-ac","2",o],check=True)
    for w in ws: caps.append([round(t+(w[0]-a)/SP,3),round(t+(w[1]-a)/SP,3),FIX.get(w[2],w[2])])
    lst.append(f"file '{o}'"); t+=d
print("segs",len(segs),"dur",round(t,2))
open(f"{D}/pieces/list.txt","w").write("\n".join(lst)+"\n")
DUR=round(t+3.0,3)
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",f"{D}/pieces/list.txt","-vf","setpts=N/30/TB,tpad=stop_mode=clone:stop_duration=3",
  "-af",f"apad,atrim=0:{DUR},highpass=f=80,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-15:TP=-1.5:LRA=7","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-r","30",
  "-c:a","pcm_s16le","-ar","48000",f"{D}/plate_raw.mov"],check=True)
json.dump({"dur":DUR,"speech_end":round(t,3),"caps":caps},open(f"{D}/plan.json","w"))
