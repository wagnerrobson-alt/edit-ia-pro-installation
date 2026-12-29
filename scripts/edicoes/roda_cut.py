import subprocess, os
B="/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D=f"{B}/roda"; FPS=30
SER=f"{B}/jo/proj/assets/LiberationSerif-Italic.ttf"; MON=f"{B}/jo/proj/assets/Montserrat-Variable.ttf"
GR="eq=contrast=1.10:saturation=0.95:gamma=0.97,colorbalance=rs=-0.03:bs=0.04:rh=0.05:bh=-0.04,vignette=PI/4.5"
SH=[("IMG_9033.mov",0.0,3.0,(1.0,1.08)),
("IMG_9036.mp4",0.0,2.6,(1.05,1.0)),("IMG_9034.mp4",0.5,2.5,(1.0,1.06)),("IMG_9035.mp4",19.5,3.0,(1.08,1.0)),("IMG_9037.mp4",0.5,2.5,(1.0,1.06)),
("IMG_9034.mp4",10.0,2.5,(1.06,1.0)),("IMG_9036.mp4",12.0,3.0,(1.0,1.06)),("IMG_9035.mp4",7.5,2.5,(1.06,1.0)),("IMG_9034.mp4",42.0,3.0,(1.0,1.08)),
("IMG_9034.mp4",12.6,2.4,(1.06,1.0)),("IMG_9036.mp4",16.5,3.0,(1.0,1.06)),("IMG_9035.mp4",93.0,3.0,(1.06,1.0)),("IMG_9034.mp4",59.0,3.0,(1.0,1.06)),
("IMG_9035.mp4",99.0,3.0,(1.06,1.0)),("IMG_9037.mp4",24.5,3.0,(1.0,1.04)),
("f2.jpg",0,3.0,(1.0,1.06)),("f1.jpg",0,3.6,(1.0,1.06)),("f3.jpg",0,5.0,(1.0,1.05))]
os.makedirs(f"{D}/pc",exist_ok=True); lst=[]; t=0; marks=[]
for k,(f,a,d,(z0,z1)) in enumerate(SH):
    n=round(d*FPS); o=f"{D}/pc/p{k:02d}.mp4"; src=f"{D}/src/{f}"
    zp=f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s=1080x1920:fps={FPS}"
    if f.endswith(".jpg"):
        if f=="f2.jpg":  # horizontal: fundo desfocado + foto inteira
            vf=(f"loop=-1:1,fps={FPS},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30,eq=brightness=-0.15[bg];"
                f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,scale=2160:3840,{zp}")
        else: vf=f"loop=-1:1,fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,{zp}"
        cmd=["ffmpeg","-nostdin","-v","error","-y","-i",src,"-filter_complex",f"[0:v]{vf},{GR}[v]","-map","[v]"]
    else:
        vf=f"trim={a}:{a+d+0.5},setpts=PTS-STARTPTS,fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,{zp},{GR}"
        cmd=["ffmpeg","-nostdin","-v","error","-y","-i",src,"-filter_complex",f"[0:v]{vf}[v]","-map","[v]"]
    subprocess.run(cmd+["-frames:v",str(n),"-an","-c:v","libx264","-crf","17","-preset","fast","-pix_fmt","yuv420p","-r","30",o],check=True)
    lst.append(f"file '{o}'"); marks.append(t); t+=n/FPS; print(k,f,round(t,2),flush=True)
open(f"{D}/pc/list.txt","w").write("\n".join(lst)+"\n"); DUR=t
def txt(s,font,size,y,t0,t1,alpha=1.0):
    s=s.replace(":","\\:").replace("'","\u2019")
    a=f"if(lt(t\\,{t0})\\,0\\,if(lt(t\\,{t0+0.6})\\,(t-{t0})/0.6\\,if(lt(t\\,{t1-0.5})\\,1\\,if(lt(t\\,{t1})\\,({t1}-t)/0.5\\,0))))*{alpha}"
    return f"drawtext=fontfile={font}:text='{s}':fontsize={size}:fontcolor=white:x=(w-text_w)/2:y={y}:alpha='{a}':shadowcolor=black@0.6:shadowx=0:shadowy=3"
E=marks[-1]; M=marks[-2]
ov=",".join([
 txt("INGÁ CAPOEIRA",MON,40,300,0.3,3.0,0.9), txt("última roda do ano",SER,96,360,0.6,3.0),
 txt("Horto Florestal",SER,54,1500,0.9,3.0,0.95),
 txt("com",SER,46,1530,M+0.3,E,0.9), txt("Mestre Vavá e Mestre Perna",SER,68,1590,M+0.5,E),
 txt("axé",SER,120,330,E+0.4,DUR-0.2), txt("até o ano que vem",SER,60,480,E+1.0,DUR-0.2,0.95),
 "drawbox=x=0:y=0:w=1080:h=150:color=black:t=fill","drawbox=x=0:y=1770:w=1080:h=150:color=black:t=fill",
 f"fade=t=in:d=0.6,fade=t=out:st={DUR-0.8:.2f}:d=0.8"])
# trilha: o próprio berimbau e o canto da roda (IMG_9035)
af=f"atrim=0:{DUR},asetpts=PTS-STARTPTS,highpass=f=60,loudnorm=I=-14:TP=-1.5:LRA=9,afade=t=in:d=0.8,afade=t=out:st={DUR-2.5:.2f}:d=2.5"
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",f"{D}/pc/list.txt","-i",f"{D}/src/IMG_9035.mp4",
  "-filter_complex",f"[0:v]setpts=N/30/TB,{ov}[v];[1:a]{af}[a]","-map","[v]","-map","[a]","-c:v","libx264","-crf","19","-preset","medium","-pix_fmt","yuv420p","-r","30",
  "-c:a","aac","-b:a","192k","-t",f"{DUR:.3f}","-movflags","+faststart","/home/user/ctfire/inga_capoeira_ultima_roda_do_ano.mp4"],check=True)
print("dur",DUR,"end photo at",E)
