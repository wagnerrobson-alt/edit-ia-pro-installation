import sys, os, html
PROJ = os.path.abspath(sys.argv[1]); DUR = 15.0; OR = "#FF6B26"
js = []
def A(s): js.append(s)
# ---------- glitch (abertura e fechamento)
def glitch(t0, ids, n=13, end_clear=True):
    jit = [(-18,6),(22,-4),(-9,10),(30,0),(-26,-8),(12,4),(-6,-12),(18,8),(-14,2),(8,-6),(-22,10),(4,0),(0,0)][:n]
    r, c, sl, bk = ids
    for k,(dx,dy) in enumerate(jit):
        t = t0 + k*0.055; last = k == len(jit)-1
        A(f'tl.set("{r}",{{x:{dx},y:{dy},opacity:{0 if last else 0.55}}},{t:.3f});')
        A(f'tl.set("{c}",{{x:{-dx},y:{-dy},opacity:{0 if last else 0.55}}},{t:.3f});')
        A(f'tl.set("{sl}",{{y:{(k*137+int(t0*97))%1500+150},opacity:{0 if (k%3==2 or last) else 0.9}}},{t:.3f});')
        A(f'tl.set("{bk}",{{opacity:{0.8 if (k%4==0 and not last) else 0}}},{t:.3f});')
glitch(0.0, ("#gr","#gc","#slice","#blk"))
glitch(13.95, ("#gr2","#gc2","#slice2","#blk2"), n=10)
A('tl.fromTo("#fadeout",{opacity:0},{opacity:1,duration:0.35,ease:"power1.in"},14.6);')
# ---------- parallax e câmera
A('tl.fromTo("#plate",{x:0},{x:-16,duration:15,ease:"none"},0);')
A('tl.fromTo("#txt",{x:0,y:0},{x:10,y:6,duration:13.5,ease:"none"},1.0);')
# punch de câmera na entrada do título
A('tl.fromTo("#plate",{y:0},{y:-24,duration:0.18,ease:"power2.out",immediateRender:false},0.72);')
A('tl.fromTo("#plate",{y:-24},{y:-10,duration:0.6,ease:"power2.out",immediateRender:false},0.9);')
A('tl.fromTo("#plate",{y:-10},{y:-18,duration:13.4,ease:"none",immediateRender:false},1.5);')
# ---------- luzes de palco (vazamento de luz)
A('tl.fromTo("#leak1",{opacity:0,x:-500},{opacity:0.55,x:300,duration:6,ease:"sine.inOut"},0.6);')
A('tl.fromTo("#leak1",{opacity:0.55,x:300},{opacity:0.15,x:900,duration:7,ease:"sine.inOut",immediateRender:false},6.6);')
A('tl.fromTo("#leak2",{opacity:0,x:600},{opacity:0.4,x:-200,duration:8,ease:"sine.inOut"},3.0);')
A('tl.fromTo("#leak2",{opacity:0.4},{opacity:0.1,duration:3.5,ease:"sine.inOut",immediateRender:false},11.0);')
A('tl.fromTo("#beam",{opacity:0,x:-900},{opacity:0.5,x:1100,duration:2.2,ease:"power1.inOut"},5.2);')
A('tl.fromTo("#beam",{opacity:0.5},{opacity:0,duration:0.01,immediateRender:false},7.41);')
A('tl.fromTo("#beam",{opacity:0,x:-900},{opacity:0.5,x:1100,duration:2.2,ease:"power1.inOut",immediateRender:false},10.4);')
# ---------- título
A('tl.fromTo("#ag",{opacity:0,x:-90,filter:"blur(10px)"},{opacity:1,x:0,filter:"blur(0px)",duration:0.5,ease:"expo.out"},0.7);')
word = "Semanal"
for i in range(len(word)):
    A(f'tl.fromTo("#s{i}",{{opacity:0,y:110,clipPath:"inset(100% 0% 0% 0%)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.55,ease:"expo.out"}},{0.82+i*0.045:.3f});')
for k,t in enumerate((1.7, 6.3, 11.3)):
    A(f'tl.fromTo("#semglow",{{opacity:0}},{{opacity:0.9,duration:0.25,ease:"power2.out",immediateRender:{"true" if k==0 else "false"}}},{t});')
    A(f'tl.fromTo("#semglow",{{opacity:0.9}},{{opacity:0,duration:0.9,ease:"power2.in",immediateRender:false}},{t+0.25});')
for k,t in enumerate((5.3, 12.4)):
    A(f'tl.fromTo("#nomeglow",{{opacity:0}},{{opacity:0.8,duration:0.3,ease:"power2.out",immediateRender:{"true" if k==0 else "false"}}},{t});')
    A(f'tl.fromTo("#nomeglow",{{opacity:0.8}},{{opacity:0,duration:1.0,ease:"power2.in",immediateRender:false}},{t+0.3});')
A('tl.fromTo("#arr",{opacity:0,y:16},{opacity:0.9,y:0,duration:0.45,ease:"power3.out"},1.45);')
A('tl.fromTo("#eq",{opacity:0},{opacity:1,duration:0.3,ease:"none"},1.5);')
# equalizador: alturas fixas, trocadas a cada 0,1 s
import math
for b in range(5):
    for k in range(int((14.5-1.5)/0.1)):
        t = 1.5 + k*0.1
        h = 20 + 70*abs(math.sin(k*0.9 + b*1.7) * math.cos(k*0.37 + b))
        A(f'tl.set("#e{b}",{{clipPath:"inset({100-h:.0f}% 0% 0% 0%)"}},{t:.2f});')
A('tl.fromTo("#ln",{opacity:0,clipPath:"inset(0% 50% 0% 50%)"},{opacity:0.7,clipPath:"inset(0% 0% 0% 0%)",duration:0.5,ease:"power3.out"},1.9);')
# ---------- shows
def typed(sel, t, n, dur):
    A(f'tl.fromTo("{sel}",{{opacity:1,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:{dur},ease:"steps({n})"}},{t:.3f});')
for i, (t, nv, nc) in enumerate([(2.0, 24, 16), (3.0, 12, 12)]):
    A(f'tl.fromTo("#row{i}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:0.45,ease:"expo.out"}},{t:.2f});')
    A(f'tl.fromTo("#tag{i}",{{opacity:1,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.3,ease:"power3.out"}},{t+0.05:.2f});')
    A(f'tl.fromTo("#d{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.35,ease:"back.out(2)"}},{t+0.2:.2f});')
    typed(f"#v{i}", t+0.3, nv, 0.6 if i == 0 else 0.4); typed(f"#c{i}", t+0.8, nc, 0.4)
A('tl.fromTo("#p2",{opacity:0,y:14},{opacity:1,y:0,duration:0.35,ease:"back.out(3)"},3.7);')
# destaque em sequência (barra laranja e painel acendendo)
for i, (a, b) in enumerate([(6.6, 8.6), (8.6, 10.6)]):
    A(f'tl.fromTo("#hl{i}",{{opacity:0,clipPath:"inset(100% 0% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.3,ease:"power3.out"}},{a:.2f});')
    A(f'tl.fromTo("#hl{i}",{{opacity:1}},{{opacity:0,duration:0.3,ease:"power2.in",immediateRender:false}},{b-0.3:.2f});')
    A(f'tl.fromTo("#row{i}",{{x:0}},{{x:14,duration:0.3,ease:"power3.out",immediateRender:false}},{a:.2f});')
    A(f'tl.fromTo("#row{i}",{{x:14}},{{x:0,duration:0.3,ease:"power3.inOut",immediateRender:false}},{b-0.3:.2f});')
A('tl.fromTo("#p2",{y:0},{y:-12,duration:0.15,ease:"power2.out",immediateRender:false},8.75);')
A('tl.fromTo("#p2",{y:-12},{y:0,duration:0.4,ease:"bounce.out",immediateRender:false},8.9);')
# ---------- RICARDINHO
nome = "RICARDINHO"; c = (len(nome)-1)/2
for i in range(len(nome)):
    A(f'tl.fromTo("#r{i}",{{opacity:0,x:{(i-c)*34:.1f},filter:"blur(10px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:1.1,ease:"expo.out"}},{4.0+abs(i-c)*0.03:.3f});')
A('tl.fromTo("#nomeline",{opacity:0,clipPath:"inset(0% 50% 0% 50%)"},{opacity:0.8,clipPath:"inset(0% 0% 0% 0%)",duration:0.6,ease:"power3.out"},4.6);')

semspans = "".join(f'<span id="s{i}" class="ch">{ch}</span>' for i, ch in enumerate(word))
nomespans = "".join(f'<span id="r{i}" class="ch">{ch}</span>' for i, ch in enumerate(nome))
eq = "".join(f'<div id="e{b}" class="bar" style="left:{b*12}px"></div>' for b in range(5))
CL = 'class="clip" data-start="0" data-duration="15"'
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Ricardinho · Agenda Semanal</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:Caladea;src:url("assets/Caladea-Regular.ttf") format("truetype");font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#080606}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#080606}}
.full{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
#plate{{position:absolute;left:-30px;top:-30px;width:1140px;height:1980px;object-fit:cover}}
.g{{opacity:0;mix-blend-mode:screen}}
.gr{{filter:sepia(1) saturate(6) hue-rotate(-50deg) brightness(.8)}}
.gc{{filter:sepia(1) saturate(6) hue-rotate(150deg) brightness(.8)}}
.slice{{position:absolute;left:0;top:0;width:1080px;height:46px;opacity:0;background:linear-gradient(90deg,rgba(255,80,30,0),rgba(255,120,60,.55),rgba(80,220,255,.45),rgba(255,255,255,0))}}
.blk{{background:#000;opacity:0}}
.leak{{position:absolute;width:900px;height:900px;border-radius:50%;opacity:0;mix-blend-mode:screen}}
#leak1{{left:0;top:-250px;background:radial-gradient(circle,rgba(255,120,40,.55) 0%,rgba(255,80,20,.18) 40%,rgba(0,0,0,0) 70%)}}
#leak2{{left:300px;top:900px;background:radial-gradient(circle,rgba(255,170,90,.45) 0%,rgba(255,90,30,.12) 45%,rgba(0,0,0,0) 70%)}}
#beam{{position:absolute;left:0;top:-200px;width:260px;height:2400px;opacity:0;rotate:18deg;mix-blend-mode:screen;
  background:linear-gradient(90deg,rgba(255,200,150,0),rgba(255,190,140,.35),rgba(255,200,150,0))}}
#txt{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.ch{{display:inline-block;opacity:0}}
#ag{{position:absolute;left:500px;top:232px;width:440px;text-align:right;font-family:Montserrat;font-weight:800;font-style:italic;font-size:92px;line-height:1.1;color:#f4f1ee;opacity:0;padding:.18em 0 .12em 0;margin-top:-.18em}}
#semwrap{{position:absolute;left:110px;top:290px;width:860px;height:240px;overflow:hidden}}
#sem{{position:absolute;left:0;top:26px;width:860px;text-align:center;font-family:Montserrat;font-weight:900;font-style:italic;font-size:168px;line-height:1.1;letter-spacing:-5px;white-space:nowrap;
  color:{OR};text-shadow:0 0 40px rgba(255,90,20,.45),0 6px 24px rgba(0,0,0,.5);padding:.14em 0 .12em 0;margin-top:-.14em}}
#arr{{position:absolute;left:140px;top:500px;width:800px;text-align:right;font-family:Montserrat;font-weight:600;font-size:28px;letter-spacing:4px;color:#ddd;opacity:0}}
#eq{{position:absolute;left:452px;top:500px;width:60px;height:34px;opacity:0}}
.bar{{position:absolute;bottom:0;width:7px;height:34px;background:{OR};border-radius:2px}}
#ln{{position:absolute;left:140px;top:552px;width:800px;height:2px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,160,90,.9),rgba(255,255,255,0));opacity:0}}
.row{{position:absolute;left:140px;width:800px;height:104px;opacity:0}}
#row0{{top:572px}} #row1{{top:688px}}
.panel{{position:absolute;left:0;top:0;width:800px;height:104px;border-radius:14px;background:rgba(10,8,8,.38)}}
.hl{{position:absolute;left:0;top:0;width:800px;height:104px;border-radius:14px;opacity:0;
  background:linear-gradient(90deg,rgba(255,107,38,.38),rgba(255,107,38,.06) 70%,rgba(0,0,0,0))}}
.hlbar{{position:absolute;left:0;top:10px;width:6px;height:84px;background:{OR};border-radius:3px}}
.tag{{position:absolute;left:14px;top:12px;width:96px;height:80px;border-radius:12px;background:{OR};opacity:0}}
.day{{position:absolute;left:14px;top:10px;width:96px;text-align:center;font-family:Montserrat;font-weight:900;font-style:italic;font-size:62px;line-height:1.2;color:#120a06;opacity:0}}
.ven{{position:absolute;left:128px;top:18px;font-family:Montserrat;font-weight:700;font-size:33px;line-height:1.15;color:#fff;opacity:0;white-space:nowrap}}
.cit{{position:absolute;left:128px;top:60px;font-family:Montserrat;font-weight:400;font-size:27px;line-height:1.15;color:#d9d4cf;opacity:0;letter-spacing:1px;white-space:nowrap}}
#p2{{position:absolute;left:420px;top:20px;font-family:Montserrat;font-weight:800;font-style:italic;font-size:28px;letter-spacing:3px;color:{OR};opacity:0}}
#nomewrap{{position:absolute;left:140px;top:812px;width:800px;height:100px;overflow:hidden}}
#nome{{position:absolute;left:0;top:10px;width:800px;text-align:center;font-family:Caladea;font-size:72px;letter-spacing:10px;color:#f3ece4;line-height:1.1;padding:.1em 0;margin-top:-.1em;text-shadow:0 4px 24px rgba(0,0,0,.6)}}
#semglow{{position:absolute;left:0;top:26px;width:860px;text-align:center;font-family:Montserrat;font-weight:900;font-style:italic;font-size:168px;line-height:1.1;letter-spacing:-5px;white-space:nowrap;
  color:#FFB070;filter:blur(18px);opacity:0;padding:.14em 0 .12em 0;margin-top:-.14em}}
#nomeglow{{position:absolute;left:0;top:10px;width:800px;text-align:center;font-family:Caladea;font-size:72px;letter-spacing:10px;color:#FF8A3D;line-height:1.1;filter:blur(14px);opacity:0;padding:.1em 0;margin-top:-.1em}}
#nomeline{{position:absolute;left:340px;top:908px;width:400px;height:2px;background:linear-gradient(90deg,rgba(255,255,255,0),{OR},rgba(255,255,255,0));opacity:0}}
#fadeout{{background:#000;opacity:0}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
  <video id="plate" {CL} src="assets/plate.mp4" muted playsinline data-track-index="0"></video>
  <div id="leak1" class="clip leak" data-start="0" data-duration="15" data-track-index="1"></div>
  <div id="leak2" class="clip leak" data-start="0" data-duration="15" data-track-index="2"></div>
  <div id="beam" {CL} data-track-index="3"></div>
  <div id="txt" {CL} data-track-index="10">
    <div id="semwrap"><div id="sem">{semspans}</div><div id="semglow" data-layout-ignore>Semanal</div></div>
    <div id="ag">Agenda</div>
    <div id="eq">{eq}</div>
    <div id="arr">@RICARDINHOLIMMA</div>
    <div id="ln"></div>
    <div id="row0" class="row"><div class="panel"></div><div id="hl0" class="hl"><div class="hlbar"></div></div><div id="tag0" class="tag"></div><div id="d0" class="day">17</div>
      <div id="v0" class="ven">BOTEQUIM CASA DO SALGADO</div><div id="c0" class="cit">VILA MADALENA - SP</div></div>
    <div id="row1" class="row"><div class="panel"></div><div id="hl1" class="hl"><div class="hlbar"></div></div><div id="tag1" class="tag"></div><div id="d1" class="day">19</div>
      <div id="v1" class="ven">FLOW EVENTOS</div><div id="p2">PART.</div><div id="c1" class="cit">LAVRAS - MG</div></div>
    <div id="nomewrap"><div id="nome">{nomespans}</div><div id="nomeglow" data-layout-ignore>RICARDINHO</div></div>
    <div id="nomeline"></div>
  </div>
  <img id="gr" class="clip full g gr" src="assets/foto.png" alt="" data-start="0" data-duration="1" data-track-index="20"/>
  <img id="gc" class="clip full g gc" src="assets/foto.png" alt="" data-start="0" data-duration="1.02" data-track-index="21"/>
  <div id="slice" class="clip slice" data-start="0" data-duration="1" data-track-index="22"></div>
  <div id="blk" class="clip full blk" data-start="0" data-duration="1" data-track-index="23"></div>
  <img id="gr2" class="clip full g gr" src="assets/foto.png" alt="" data-start="13.9" data-duration="1.1" data-track-index="24"/>
  <img id="gc2" class="clip full g gc" src="assets/foto.png" alt="" data-start="13.9" data-duration="1.08" data-track-index="25"/>
  <div id="slice2" class="clip slice" data-start="13.9" data-duration="1.1" data-track-index="26"></div>
  <div id="blk2" class="clip full blk" data-start="13.9" data-duration="1.1" data-track-index="27"></div>
  <div id="fadeout" class="clip full" data-start="0" data-duration="15" data-track-index="30"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>
'''
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("index ok", len(js), "tweens")
