import subprocess, os
B="/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D=f"{B}/roda"; FPS=30
SER=f"{B}/jo/proj/assets/LiberationSerif-Italic.ttf"; MON=f"{B}/jo/proj/assets/Montserrat-Variable.ttf"
GR="eq=contrast=1.16:saturation=0.88:gamma=0.95:brightness=-0.02,colorbalance=rs=-0.09:gs=-0.02:bs=0.09:rm=0.02:bm=-0.02:rh=0.09:gh=0.02:bh=-0.08,vignette=PI/3.8,noise=alls=9:allf=t"
Z1,Z2=(1.0,1.06),(1.06,1.0)
SH=[("BLACK",0,2.2,(1.0,1.0)),("IMG_9033.mov",0.0,3.0,(1.0,1.08)),
("IMG_9036.mp4",0.0,1.7,Z1),("IMG_9034.mp4",0.5,2.5,Z1),("IMG_9035.mp4",19.5,3.0,Z2),("IMG_9034.mp4",15.5,2.5,Z1),("IMG_9037.mp4",0.5,2.5,Z2),
("IMG_9035.mp4",24.0,2.5,Z1),("IMG_9034.mp4",10.0,2.5,Z2),("IMG_9036.mp4",5.5,2.5,Z1),("IMG_9036.mp4",12.0,3.0,Z2),("IMG_9037.mp4",4.0,2.5,Z1),
("IMG_9034.mp4",29.5,2.5,(1.0,1.08)),("IMG_9034.mp4",32.0,2.5,Z2),("IMG_9034.mp4",42.0,2.0,(1.0,1.08)),("IMG_9034.mp4",44.5,2.0,Z1),("IMG_9035.mp4",13.0,2.5,Z2),("IMG_9035.mp4",7.5,2.5,Z1),("IMG_9036.mp4",20.0,2.5,Z2),("IMG_9034.mp4",50.0,2.5,Z1),
("IMG_9035.mp4",44.0,2.5,Z2),("IMG_9034.mp4",12.6,2.4,Z1),("IMG_9037.mp4",17.0,2.5,Z2),("IMG_9036.mp4",16.5,3.0,Z1),("IMG_9034.mp4",53.0,2.5,Z2),("IMG_9035.mp4",40.0,2.0,Z1),("IMG_9035.mp4",93.0,2.0,Z1),("IMG_9037.mp4",21.0,2.5,Z2),("IMG_9034.mp4",59.0,3.0,Z1),("IMG_9034.mp4",63.5,3.0,Z2),("IMG_9034.mp4",72.0,2.5,Z1),("IMG_9035.mp4",99.0,3.0,Z1),
("IMG_9037.mp4",24.5,2.0,(1.0,1.04)),
("f2.jpg",0,3.0,(1.0,1.06)),("f1.jpg",0,3.6,(1.0,1.06)),("f3.jpg",0,5.0,(1.0,1.05))]
SLOWS={("IMG_9034.mp4",44.5),("IMG_9036.mp4",0.0),("IMG_9034.mp4",42.0),("IMG_9035.mp4",93.0),("IMG_9037.mp4",24.5)}
os.makedirs(f"{D}/pc4",exist_ok=True); lst=[]; t=0; marks=[]
for k,(f,a,d,(z0,z1)) in enumerate(SH):
    n=round(d*FPS); o=f"{D}/pc4/p{k:02d}.mp4"; src=f"{D}/src/{f}"
    zp=f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s=1080x1920:fps={FPS}"
    sp=0.6 if (f,a) in SLOWS else 1.0
    if sp<1: n=round(d/sp*FPS)
    if f=="BLACK":
        cmd=["ffmpeg","-nostdin","-v","error","-y","-f","lavfi","-i","color=black:s=1080x1920:r=30","-map","0:v"]
    elif f.endswith(".jpg"):
        if f=="f2.jpg":  # horizontal: fundo desfocado + foto inteira
            vf=(f"loop=-1:1,fps={FPS},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30,eq=brightness=-0.15[bg];"
                f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,scale=2160:3840,{zp}")
        else: vf=f"loop=-1:1,fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,{zp}"
        cmd=["ffmpeg","-nostdin","-v","error","-y","-i",src,"-filter_complex",f"[0:v]{vf},{GR}[v]","-map","[v]"]
    else:
        vf=f"trim={a}:{a+d+0.5},setpts=(PTS-STARTPTS)/{sp},{'framerate=fps=30:interp_start=0:interp_end=255:scene=100,' if sp<1 else ''}fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,{zp},{GR}"
        cmd=["ffmpeg","-nostdin","-v","error","-y","-i",src,"-filter_complex",f"[0:v]{vf}[v]","-map","[v]"]
    subprocess.run(cmd+["-frames:v",str(n),"-an","-c:v","libx264","-crf","17","-preset","fast","-pix_fmt","yuv420p","-r","30",o],check=True)
    lst.append(f"file '{o}'"); marks.append(t); t+=n/FPS; print(k,f,round(t,2),flush=True)
open(f"{D}/pc4/list.txt","w").write("\n".join(lst)+"\n"); DUR=t
def txt(s,font,size,y,t0,t1,alpha=1.0):
    s=s.replace(":","\\:").replace("'","\u2019")
    a=f"if(lt(t\\,{t0})\\,0\\,if(lt(t\\,{t0+0.6})\\,(t-{t0})/0.6\\,if(lt(t\\,{t1-0.5})\\,1\\,if(lt(t\\,{t1})\\,({t1}-t)/0.5\\,0))))*{alpha}"
    return f"drawtext=fontfile={font}:text='{s}':fontsize={size}:fontcolor=white:x=(w-text_w)/2:y={y}:alpha='{a}':shadowcolor=black@0.6:shadowx=0:shadowy=3"
E=marks[-1]; M=marks[-2]; I=marks[1]; V=marks[[x[:2] for x in SH].index(('IMG_9034.mp4',29.5))]
ov=",".join([
 txt("INGÁ CAPOEIRA APRESENTA",MON,34,930,0.4,2.1,0.85),
 txt("última roda do ano",SER,96,330,I+0.2,I+3.0), txt("Horto Florestal",SER,54,1500,I+0.5,I+3.0,0.95),
 txt("com",SER,46,1480,M+0.3,E,0.9), txt("Mestre Vavá e Mestre Perna",SER,68,1540,M+0.5,E),
 txt("Mestre Vavá",SER,72,1530,V+0.3,V+4.6),
 txt("axé",SER,120,300,E+0.4,DUR-0.2), txt("até o ano que vem",SER,60,450,E+1.0,DUR-0.2,0.95),
 "drawbox=x=0:y=0:w=1080:h=230:color=black:t=fill","drawbox=x=0:y=1690:w=1080:h=230:color=black:t=fill",
 f"fade=t=in:d=0.6,fade=t=out:st={DUR-0.8:.2f}:d=0.8"])
# trilha: o próprio berimbau e o canto da roda (IMG_9035)
af=f"adelay=1800|1800,atrim=0:{DUR},asetpts=PTS-STARTPTS,highpass=f=60,loudnorm=I=-14:TP=-1.5:LRA=9,afade=t=in:st=1.6:d=0.8,afade=t=out:st={DUR-2.5:.2f}:d=2.5"
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",f"{D}/pc4/list.txt","-i",f"{D}/src/IMG_9035.mp4",
  "-filter_complex",f"[0:v]setpts=N/30/TB,{ov}[v];[1:a]{af}[a]","-map","[v]","-map","[a]","-c:v","libx264","-crf","22","-maxrate","10M","-bufsize","20M","-preset","medium","-pix_fmt","yuv420p","-r","30",
  "-c:a","aac","-b:a","192k","-t",f"{DUR:.3f}","-movflags","+faststart","/home/user/ctfire/inga_capoeira_ultima_roda_cinema_v3.mp4"],check=True)
print("dur",DUR,"end photo at",E)
