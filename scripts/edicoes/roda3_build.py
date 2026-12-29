import subprocess, os, json, sys
B="/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D=f"{B}/roda2"; FPS=30
SER=f"{B}/jo/proj/assets/LiberationSerif-Italic.ttf"; ANT=f"{B}/ano/assets/Anton-Regular.ttf"; BLK=f"{B}/ano/assets/Montserrat-Black.ttf"; MED=f"{B}/ano/assets/Montserrat-Medium.ttf"; MON=f"{B}/ano/assets/Montserrat-Bold.ttf"
GR="eq=contrast=1.07:saturation=1.12:brightness=0.02,unsharp=5:5:0.8"
P=json.load(open(f"{D}/picks.json"))
BAD={("v02",2),("v27",0),("v27",2),("v28",1),("v22",0),("v22",1),("v22",2),("v22",3)}
def shots(clips,per):
    out=[]
    for r in range(per):
        for c in clips:
            pk=[p for k,p in enumerate(P[c]) if (c,k) not in BAD]
            if r<len(pk): out.append((f"src/{c}.mp4",pk[r][0],2.6,pk[r][1]))
    return out
def txt(s,font,size,y,t0,t1,alpha=1.0):
    s=s.replace(":","\\:").replace("'","\u2019")
    a=f"if(lt(t\\,{t0})\\,0\\,if(lt(t\\,{t0+0.6})\\,(t-{t0})/0.6\\,if(lt(t\\,{t1-0.5})\\,1\\,if(lt(t\\,{t1})\\,({t1}-t)/0.5\\,0))))*{alpha}"
    return f"drawtext=fontfile={font}:text='{s}':fontsize={size}:fontcolor=white:x=(w-text_w)/2:y={y}:alpha='{a}':shadowcolor=black@0.6:shadowx=0:shadowy=3"
def head(big,small,y,t0,t1,size=150):
    big=big.replace(":","\\:"); small=small.replace(":","\\:")
    a=f"if(lt(t\\,{t0})\\,0\\,if(lt(t\\,{t0+0.15})\\,(t-{t0})/0.15\\,if(lt(t\\,{t1-0.2})\\,1\\,if(lt(t\\,{t1})\\,({t1}-t)/0.2\\,0))))"
    out=[f"drawtext=fontfile={BLK}:text='{big}':fontsize={size}:fontcolor=white:x=70:y={y}:alpha='{a}':shadowcolor=black@0.35:shadowx=0:shadowy=4"]
    if small: out.append(f"drawtext=fontfile={MED}:text='{small}':fontsize=44:fontcolor=white:x=96:y={y+size+12}:alpha='{a}':box=1:boxcolor=0x1F4FB4:boxborderw=14")
    return out
def build(name,title,sub,clips,per,photo,ptxt,bed,bateria):
    W=f"{D}/pm_{name}"; os.makedirs(W,exist_ok=True)
    SH=[bateria]+shots(clips,per)+[("PHOTO",0,4.5,0)]
    best=sorted([s for s in SH if s[0].startswith("src/") and s[3]],key=lambda s:-s[3])[:2]
    lst=[]; t=0; marks=[]; zin=True
    for k,(f,a,d,sc) in enumerate(SH):
        sp=0.65 if (f,a,d,sc) in best[:1] else 1.0
        n=round(d/sp*FPS); o=f"{W}/p{k:02d}.mp4"; z0,z1=(1.0,1.06) if zin else (1.06,1.0); zin=not zin
        zp=f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s=1080x1920:fps={FPS}"
        if f=="BLACK": cmd=["ffmpeg","-nostdin","-v","error","-y","-f","lavfi","-i","color=black:s=1080x1920:r=30","-map","0:v"]
        elif f=="PHOTO":
            src=f"{D}/src/{photo}"; w,h=map(int,subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=width,height","-of","csv=p=0",src]).decode().split(","))
            if w>h: vf=(f"loop=-1:1,fps={FPS},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30,eq=brightness=-0.18[bg];"
                        f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,scale=2160:3840,{zp},{GR}")
            else: vf=f"loop=-1:1,fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,{zp},{GR}"
            cmd=["ffmpeg","-nostdin","-v","error","-y","-i",src,"-filter_complex",f"[0:v]{vf}[v]","-map","[v]"]
        else:
            fr=f"framerate=fps=30:interp_start=0:interp_end=255:scene=100," if sp<1 else ""
            vf=f"trim={a}:{a+d+0.5},setpts=(PTS-STARTPTS)/{sp},{fr}fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,{zp},{GR}"
            cmd=["ffmpeg","-nostdin","-v","error","-y","-i",f"{D}/{f}" if f.startswith("src/") else f,"-filter_complex",f"[0:v]{vf}[v]","-map","[v]"]
        if os.path.exists(o) and os.path.getsize(o)>1000: pass
        else: subprocess.run(cmd+["-frames:v",str(n),"-an","-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p","-r","30",o],check=True)
        lst.append(f"file '{o}'"); marks.append(t); t+=n/FPS
    open(f"{W}/list.txt","w").write("\n".join(lst)+"\n"); DUR=t; I=marks[0]; E=marks[-1]
    T=head(title[0],title[1],980,0.15,3.6,title[2] if len(title)>2 else 150)+head(sub,"",1215,0.4,3.6,54)
    T+=head(ptxt[0],ptxt[1],ptxt[2],E+0.3,DUR-0.05,ptxt[3])
    ov=",".join(T+[f"fade=t=in:d=0.3,fade=t=out:st={DUR-0.8:.2f}:d=0.8"])
    bsrc,boff=bed
    af=f"atrim={boff}:{boff+DUR},asetpts=PTS-STARTPTS,atrim=0:{DUR},highpass=f=60,loudnorm=I=-14:TP=-1.5:LRA=9,afade=t=in:d=0.4,afade=t=out:st={DUR-2.5:.2f}:d=2.5"
    out=f"/home/user/ctfire/roda_cortes_molde/{name}.mp4"; os.makedirs(os.path.dirname(out),exist_ok=True)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",f"{W}/list.txt","-i",bsrc,"-filter_complex",f"[0:v]setpts=N/30/TB,{ov}[v];[1:a]{af}[a]",
        "-map","[v]","-map","[a]","-c:v","libx264","-crf","22","-maxrate","10M","-bufsize","20M","-preset","medium","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k",
        "-t",f"{DUR:.3f}","-movflags","+faststart",out],check=True)
    print(name,round(DUR,1),flush=True)
S=f"{D}/src"; R1=f"{B}/roda/src"
BAT=[(f"{R1}/IMG_9033.mov",0.0,2.6,0),("src/v22.mp4",2.5,2.6,0),("src/v22.mp4",27.9,2.6,0)]
AX=("AXÉ!","até o ano que vem",1000,170)
NM=("MESTRE VAVÁ","e Mestre Perna",1430,110)
JOBS={
"01_melhores_momentos":(("ÚLTIMA RODA","do ano · Ingá Capoeira",118),"MELHORES MOMENTOS",["v01","v02","v04","v05","v07","v10","v12","v13","v16","v19","v20","v21","v23","v24","v25","v27"],1,"IMG_9039.jpg",AX,(f"{S}/v01.mp4",0),BAT[0]),
"02_parte1":(("ÚLTIMA RODA","do ano · Ingá Capoeira",118),"PARTE 1",["v01","v02","v03","v04"],3,"IMG_9038.jpg",AX,(f"{S}/v02.mp4",0),BAT[1]),
"03_parte2":(("ÚLTIMA RODA","do ano · Ingá Capoeira",118),"PARTE 2",["v05","v06","v07","v08"],3,"IMG_9041.jpg",NM,(f"{S}/v03.mp4",0),BAT[2]),
"04_parte3":(("ÚLTIMA RODA","do ano · Ingá Capoeira",118),"PARTE 3",["v09","v10","v11","v12"],3,"IMG_9044.jpg",AX,(f"{S}/v04.mp4",0),BAT[0]),
"05_parte4":(("ÚLTIMA RODA","do ano · Ingá Capoeira",118),"PARTE 4",["v13","v14","v16","v17"],3,"IMG_9042.jpg",NM,(f"{S}/v05.mp4",0),BAT[1]),
"06_parte5":(("ÚLTIMA RODA","do ano · Ingá Capoeira",118),"PARTE 5",["v18","v19","v20","v21"],3,"IMG_9040.jpg",NM,(f"{S}/v06.mp4",0),BAT[2]),
"07_parte6":(("ÚLTIMA RODA","do ano · Ingá Capoeira",118),"PARTE 6",["v23","v24","v25","v26","v27","v28"],2,"IMG_9043.jpg",AX,(f"{S}/v07.mp4",0),BAT[0]),
}
for k in sys.argv[1:] or JOBS: build(k,*JOBS[k])
