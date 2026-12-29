import subprocess, os, sys
B="/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"
BLK=f"{B}/ano/assets/Montserrat-Black.ttf"; MED=f"{B}/ano/assets/Montserrat-Medium.ttf"
OUT="/home/user/ctfire/roda_jogos_completos"; os.makedirs(OUT,exist_ok=True)
GR="eq=contrast=1.07:saturation=1.12:brightness=0.02,unsharp=5:5:0.8"
def head(big,small,y,t0,t1,size):
    a=f"if(lt(t\\,{t0})\\,0\\,if(lt(t\\,{t0+0.15})\\,(t-{t0})/0.15\\,if(lt(t\\,{t1-0.2})\\,1\\,if(lt(t\\,{t1})\\,({t1}-t)/0.2\\,0))))"
    o=[f"drawtext=fontfile={BLK}:text='{big}':fontsize={size}:fontcolor=white:x=70:y={y}:alpha='{a}':shadowcolor=black@0.35:shadowx=0:shadowy=4"]
    if small: o.append(f"drawtext=fontfile={MED}:text='{small}':fontsize=44:fontcolor=white:x=96:y={y+size+12}:alpha='{a}':box=1:boxcolor=0x1F4FB4:boxborderw=14")
    return o
SRC=[f"{B}/roda2/src/v{i:02d}.mp4" for i in range(1,29)]+[f"{B}/roda/src/IMG_903{i}.mp4" for i in (4,5,6,7)]
n=0
for f in SRC:
    if f.endswith("v22.mp4"): label="A BATERIA"
    else: n+=1; label=f"JOGO {n:02d}"
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).decode())
    w,h=[int(x) for x in subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",f]).decode().strip().splitlines()[0].split(",") if x.strip()][:2]
    rot=subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream_side_data=rotation","-of","csv=p=0",f]).decode().strip().strip(",")
    if rot in ("-90","90"): w,h=h,w
    if w>h: base=("split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30,eq=brightness=-0.15[bg];"
                  "[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2")
    else: base="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    E=max(4.0,dur-3.2)
    T=head("ÚLTIMA RODA","do ano · Ingá Capoeira",980,0.15,4.0,118)+head(label,"",1215,0.4,4.0,54)+head("AXÉ!","até o ano que vem",1000,E,dur-0.1,170)
    WM=[f"drawtext=fontfile={BLK}:text='INGÁ CAPOEIRA':fontsize=40:fontcolor=white@0.8:x=w-tw-50:y=110:shadowcolor=black@0.5:shadowx=0:shadowy=2",
        f"drawbox=x=iw-50-352:y=162:w=352:h=7:color=0x1F4FB4@0.85:t=fill"]
    vf=f"[0:v]fps=30,{base},{GR},"+",".join(WM+T)+f",fade=t=in:d=0.3,fade=t=out:st={dur-0.6:.2f}:d=0.6[v]"
    af=f"[0:a]highpass=f=60,loudnorm=I=-14:TP=-1.5:LRA=9,afade=t=in:d=0.3,afade=t=out:st={dur-1.0:.2f}:d=1.0[a]"
    name=label.lower().replace(" ","_").replace("a_bateria","00_a_bateria")
    out=f"{OUT}/{name}.mp4"
    if os.path.exists(out): continue
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",f,"-filter_complex",vf+";"+af,"-map","[v]","-map","[a]","-c:v","libx264","-crf","22","-maxrate","8M","-bufsize","16M",
        "-preset","medium","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
    print(name, round(dur,1), os.path.basename(f), flush=True)
