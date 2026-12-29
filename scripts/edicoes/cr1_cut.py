import json, subprocess, os
D="/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad/cr1"; FPS=30; SP=1.05
C=json.load(open(f"{D}/c.json"))["IMG_9113"]
RANGES=[("A",5.2,8.6),("B",9.8,14.6),("C",17.6,21.3),("D",57.6,64.2),("E",66.2,69.6)]
GR="eq=contrast=1.06:saturation=1.08:brightness=0.01,unsharp=5:5:0.6"
W=[w for ch in C for w in ch["words"]]
segs=[]
for tag,a0,b0 in RANGES:
    ws=[w for w in W if a0<=w[0]<b0]; cur=None
    for w in ws:
        if cur and w[0]-cur[1]<0.35: cur[1]=w[1]; cur[2].append(w)
        else:
            if cur: segs.append((tag,)+tuple(cur))
            cur=[w[0],w[1],[w]]
    segs.append((tag,)+tuple(cur))
os.makedirs(f"{D}/pieces",exist_ok=True); lst=[]; caps=[]; t=0.0; tags={}; zoom=False
for k,(tag,a,b,ws) in enumerate(segs):
    a=max(0,a-0.08); b=b+0.14; n=round((b-a)/SP*FPS); d=n/FPS; o=f"{D}/pieces/p{k:02d}.mp4"
    z=1.12 if zoom else 1.0; zoom=not zoom
    vf=f"trim={a}:{b+0.3},setpts=(PTS-STARTPTS)/{SP},fps={FPS},scale={round(1080*z)}:{round(1920*z)},crop=1080:1920:(iw-1080)/2:(ih-1920)*0.3,{GR}"
    af=f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={SP},apad,atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04"
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",f"{D}/src/IMG_9113.mp4","-filter_complex",f"[0:v]{vf}[v];[0:a]{af}[a]","-map","[v]","-map","[a]","-frames:v",str(n),
        "-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p","-r","30","-c:a","pcm_s16le","-ar","48000","-ac","2",o],check=True)
    for w in ws: caps.append([round(t+(w[0]-a)/SP,3),round(t+(w[1]-a)/SP,3),w[2],tag])
    tags.setdefault(tag,[t,0]); tags[tag][1]=t+d
    lst.append(f"file '{o}'"); t+=d
SE=t; DUR=round(t+2.8,3)
open(f"{D}/pieces/list.txt","w").write("\n".join(lst)+"\n")
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",f"{D}/pieces/list.txt","-vf","setpts=N/30/TB,tpad=stop_mode=clone:stop_duration=2.8",
  "-af",f"apad,atrim=0:{DUR},highpass=f=80,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=7","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-r","30",
  "-c:a","pcm_s16le","-ar","48000",f"{D}/plate_raw.mov"],check=True)
json.dump({"dur":DUR,"speech_end":round(SE,3),"caps":caps,"tags":tags},open(f"{D}/plan.json","w"))
print("dur",DUR,tags); print(" ".join(f"{c[0]}:{c[2]}" for c in caps))
