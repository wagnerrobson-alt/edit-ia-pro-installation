import sys, os, html
PROJ = os.path.abspath(sys.argv[1]); DUR = 15.0
OR1, OR2 = "#FFB347", "#FF4A1C"
els, js = [], []
# glitch 0-1.0: cópias tingidas com deslocamento (lista fixa = determinístico)
jit = [(-18,6),(22,-4),(-9,10),(30,0),(-26,-8),(12,4),(-6,-12),(18,8),(-14,2),(8,-6),(-22,10),(4,0),(0,0)]
for k, (dx, dy) in enumerate(jit):
    t = k*0.06
    js.append(f'tl.set("#gr",{{x:{dx},y:{dy},opacity:{0.0 if k==len(jit)-1 else 0.55}}},{t:.3f});')
    js.append(f'tl.set("#gc",{{x:{-dx},y:{-dy},opacity:{0.0 if k==len(jit)-1 else 0.55}}},{t:.3f});')
    js.append(f'tl.set("#slice",{{y:{(k*137)%1500+150},opacity:{0 if k%3==2 or k==len(jit)-1 else 0.9}}},{t:.3f});')
fl = [0.0,0.12,0.3,0.42,0.6,0.66,0.84]
for k,t in enumerate(fl):
    js.append(f'tl.set("#blk",{{opacity:{0.85 if k%2==0 else 0}}},{t:.3f});')
js.append('tl.set("#blk",{opacity:0},0.9);')
# título
js.append('tl.fromTo("#ag",{opacity:0,x:-80,filter:"blur(10px)"},{opacity:1,x:0,filter:"blur(0px)",duration:0.5,ease:"expo.out"},0.7);')
word = "Semanal"
for i in range(len(word)):
    js.append(f'tl.fromTo("#s{i}",{{opacity:0,y:90,filter:"blur(12px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.55,ease:"expo.out"}},{0.85+i*0.05:.3f});')
js.append('tl.fromTo("#arr",{opacity:0,y:16},{opacity:0.85,y:0,duration:0.45,ease:"power3.out"},1.45);')
# shows: digitando
def typed(sel, t, n, dur):
    js.append(f'tl.fromTo("{sel}",{{opacity:1,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:{dur},ease:"steps({n})"}},{t:.3f});')
js.append('tl.fromTo("#d1",{opacity:0,y:40,filter:"blur(8px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.4,ease:"expo.out"},1.9);')
typed("#v1", 2.05, 24, 0.7); typed("#c1", 2.6, 16, 0.45)
js.append('tl.fromTo("#p2",{opacity:0,y:12},{opacity:1,y:0,duration:0.3,ease:"power3.out"},2.95);')
js.append('tl.fromTo("#d2",{opacity:0,y:40,filter:"blur(8px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.4,ease:"expo.out"},3.05);')
typed("#v2", 3.2, 12, 0.45); typed("#c2", 3.55, 12, 0.4)
js.append('tl.fromTo("#ln",{opacity:0,clipPath:"inset(0% 50% 0% 50%)"},{opacity:0.6,clipPath:"inset(0% 0% 0% 0%)",duration:0.5,ease:"power3.out"},1.95);')
# RICARDINHO: letras se aproximando
nome = "RICARDINHO"; c = (len(nome)-1)/2
for i in range(len(nome)):
    js.append(f'tl.fromTo("#r{i}",{{opacity:0,x:{(i-c)*30:.1f},filter:"blur(10px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:1.0,ease:"expo.out"}},{4.0+abs(i-c)*0.03:.3f});')
# respiração suave do título no fim
js.append('tl.fromTo("#sem",{y:0},{y:-6,duration:9.5,ease:"none",immediateRender:false},5.0);')
js.append('tl.fromTo("#fadeout",{opacity:0},{opacity:1,duration:0.45,ease:"power1.in"},14.55);')
semspans = "".join(f'<span id="s{i}" class="ch">{ch}</span>' for i, ch in enumerate(word))
nomespans = "".join(f'<span id="r{i}" class="ch">{ch}</span>' for i, ch in enumerate(nome))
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
#plate{{object-fit:cover}}
.g{{opacity:0;mix-blend-mode:screen}}
#gr{{filter:sepia(1) saturate(6) hue-rotate(-50deg) brightness(.8)}}
#gc{{filter:sepia(1) saturate(6) hue-rotate(150deg) brightness(.8)}}
#slice{{position:absolute;left:0;top:0;width:1080px;height:46px;opacity:0;background:linear-gradient(90deg,rgba(255,80,30,.0),rgba(255,120,60,.55),rgba(80,220,255,.45),rgba(255,255,255,0));}}
#blk{{background:#000;opacity:0}}
.ch{{display:inline-block;opacity:0}}
#ag{{position:absolute;left:500px;top:232px;width:440px;text-align:right;font-family:Montserrat;font-weight:800;font-style:italic;font-size:92px;line-height:1.1;color:#f4f1ee;opacity:0;padding:.18em 0 .12em 0;margin-top:-.18em}}
#sem{{position:absolute;left:110px;top:300px;width:860px;text-align:center;font-family:Montserrat;font-weight:900;font-style:italic;font-size:168px;line-height:1.1;letter-spacing:-5px;white-space:nowrap;
  color:#FF6B26;text-shadow:0 0 40px rgba(255,90,20,.45),0 6px 24px rgba(0,0,0,.5);padding:.14em 0 .12em 0;margin-top:-.14em}}
#arr{{position:absolute;left:140px;top:500px;width:800px;text-align:right;font-family:Montserrat;font-weight:600;font-size:28px;letter-spacing:4px;color:#ddd;opacity:0}}
#ln{{position:absolute;left:140px;top:552px;width:800px;height:2px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,160,90,.9),rgba(255,255,255,0));opacity:0}}
.day{{position:absolute;font-family:Montserrat;font-weight:900;font-style:italic;font-size:84px;line-height:1;color:#FF7A2E;opacity:0;padding:.16em .04em .1em 0;margin-top:-.16em}}
.ven{{position:absolute;font-family:Montserrat;font-weight:700;font-size:33px;line-height:1.1;color:#fff;opacity:0;white-space:nowrap}}
.cit{{position:absolute;font-family:Montserrat;font-weight:400;font-size:27px;line-height:1.1;color:#d9d4cf;opacity:0;letter-spacing:1px;white-space:nowrap}}
#p2{{position:absolute;left:560px;top:710px;font-family:Montserrat;font-weight:800;font-style:italic;font-size:28px;letter-spacing:3px;color:#FF7A2E;opacity:0}}
#d1{{left:150px;top:582px}} #v1{{left:262px;top:590px}} #c1{{left:262px;top:634px}}
#d2{{left:150px;top:698px}} #v2{{left:262px;top:706px}} #c2{{left:262px;top:750px}}
#nome{{position:absolute;left:140px;top:822px;width:800px;text-align:center;font-family:Caladea;font-size:72px;letter-spacing:10px;color:#f3ece4;line-height:1.1;padding:.1em 0;margin-top:-.1em;text-shadow:0 4px 24px rgba(0,0,0,.6)}}
#fadeout{{background:#000;opacity:0}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
  <video id="plate" class="clip full" src="assets/plate.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-track-index="0"></video>
  <img id="gr" class="clip full g" src="assets/foto.png" alt="" data-start="0" data-duration="1" data-track-index="1"/>
  <img id="gc" class="clip full g" src="assets/foto.png" alt="" data-start="0" data-duration="1.02" data-track-index="2"/>
  <div id="slice" class="clip" data-start="0" data-duration="{DUR}" data-track-index="3"></div>
  <div id="blk" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="4"></div>
  <div id="sem" class="clip" data-start="0" data-duration="{DUR}" data-track-index="11">{semspans}</div>
  <div id="ag" class="clip" data-start="0" data-duration="{DUR}" data-track-index="22">Agenda</div>
  <div id="arr" class="clip" data-start="0" data-duration="{DUR}" data-track-index="12">@RICARDINHOLIMMA</div>
  <div id="ln" class="clip" data-start="0" data-duration="{DUR}" data-track-index="13"></div>
  <div id="d1" class="clip day" data-start="0" data-duration="{DUR}" data-track-index="14">17</div>
  <div id="v1" class="clip ven" data-start="0" data-duration="{DUR}" data-track-index="15">BOTEQUIM CASA DO SALGADO</div>
  <div id="c1" class="clip cit" data-start="0" data-duration="{DUR}" data-track-index="16">VILA MADALENA - SP</div>
  <div id="p2" class="clip" data-start="0" data-duration="{DUR}" data-track-index="17">PART.</div>
  <div id="d2" class="clip day" data-start="0" data-duration="{DUR}" data-track-index="18">19</div>
  <div id="v2" class="clip ven" data-start="0" data-duration="{DUR}" data-track-index="19">FLOW EVENTOS</div>
  <div id="c2" class="clip cit" data-start="0" data-duration="{DUR}" data-track-index="20">LAVRAS - MG</div>
  <div id="nome" class="clip" data-start="0" data-duration="{DUR}" data-track-index="21">{nomespans}</div>
  <div id="fadeout" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="30"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>
'''
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("index ok")
