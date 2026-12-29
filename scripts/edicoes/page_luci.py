import sys, os
PROJ = os.path.abspath(sys.argv[1]); DUR = 15.9; OR = "#FF5A00"; PK = "#FF3D8B"; WH = "#FFFFFF"; BK = "#0B0B0B"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s}" data-duration="{d}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
TX = "position:absolute;left:0;width:1080px;text-align:center;line-height:1;opacity:0;white-space:nowrap;padding:.24em 0 .16em 0;margin-top:-.24em;text-shadow:0 6px 26px rgba(0,0,0,.6)"
def rise(sel, t, dy=60): A(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},clipPath:"inset(100% 0% 0% 0%)",filter:"blur(8px)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",filter:"blur(0px)",duration:0.35,ease:"expo.out"}},{t:.3f});')
def slam(sel, t): A(f'tl.fromTo("{sel}",{{opacity:0,scale:2.2,filter:"blur(16px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.28,ease:"power4.in"}},{t:.3f});')
def out(sel, t): A(f'tl.fromTo("{sel}",{{opacity:1}},{{opacity:0,duration:0.15,ease:"power2.in",immediateRender:false}},{t-0.15:.3f});')
def shake(sel, t, a=14):
    for k,(x,y) in enumerate([(a,-a*.6),(-a*.8,a*.5),(a*.5,a*.3),(0,0)]): A(f'tl.set("{sel}",{{x:{x:.0f},y:{y:.0f}}},{t+k*0.035:.3f});')
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
# moldura laranja do cartão com batida
el(f'<div id="card" § style="position:absolute;left:34px;top:673px;width:1000px;height:562px;border:6px solid {OR};border-radius:10px;opacity:0;box-shadow:0 0 40px rgba(255,90,0,.45)"></div>', 0, 13.0)
A('tl.fromTo("#card",{opacity:0},{opacity:1,duration:0.2,ease:"none"},0.05);')
beats = [1.515, 2.792, 4.069, 5.346, 6.623, 7.9, 9.154, 10.454, 11.731]
for t in beats:
    A(f'tl.fromTo("#card",{{boxShadow:"0 0 90px rgba(255,90,0,.95)"}},{{boxShadow:"0 0 40px rgba(255,90,0,.45)",duration:0.35,ease:"power2.out",immediateRender:false}},{t:.3f});')
out("#card", 13.0)
# 1) gancho
el(f'<div id="h1" § style="{TX};top:300px;font-family:Montserrat;font-weight:800;font-size:52px;color:{WH};letter-spacing:2px">PROCURANDO UM TREINO</div>', 0, 2.8)
el(f'<div id="h2" § style="{TX};top:385px;font-family:Anton;font-size:118px;color:{WH}">QUE NÃO É <span style="color:{OR}">CHATO?</span></div>', 0, 2.8)
rise("#h1", 0.1); slam("#h2", 0.55); shake("#h2", 0.83)
el(f'<div id="h3" § style="{TX};top:1310px;font-family:Montserrat;font-weight:700;font-size:48px;color:{WH}">então olha essa turma 👇</div>', 0, 2.8)
rise("#h3", 1.55, 30)
for s_ in ("#h1","#h2","#h3"): out(s_, 2.79)
# 2) FUNCIONAL + GAP
el(f'<div id="f1" § style="{TX};top:330px;font-family:Montserrat;font-weight:800;font-size:56px;letter-spacing:12px;color:{WH}">AULAS DE</div>', 2.79, 2.56)
el(f'<div id="f2" § style="{TX};top:410px;font-family:Anton;font-size:190px;color:{WH}">FUNCIONAL</div>', 2.79, 2.56)
el(f'<div id="f3" § style="{TX};top:1290px;font-family:Anton;font-size:230px;color:{OR};-webkit-text-stroke:8px #120600;paint-order:stroke fill;text-shadow:0 0 60px rgba(255,90,0,.6)">+ GAP</div>', 2.79, 2.56)
rise("#f1", 2.82); slam("#f2", 2.95); slam("#f3", 4.07); shake("#f3", 4.35, 18); shake("#plate", 4.35, 10)
for s_ in ("#f1","#f2","#f3"): out(s_, 5.34)
# 3) GAP = GLÚTEO • ABDÔMEN • PERNA
el(f'<div id="g1" § style="{TX};top:330px;font-family:Anton;font-size:200px;color:{OR}">G.A.P</div>', 5.34, 2.56)
slam("#g1", 5.38)
for k, (w, t) in enumerate([("GLÚTEO", 5.67), ("ABDÔMEN", 5.97), ("PERNA", 6.3)]):
    el(f'<div id="gc{k}" § style="position:absolute;left:{70+k*320}px;top:1300px;width:300px;height:110px;border-radius:55px;background:{OR if k!=1 else WH};color:{WH if k!=1 else BK};font-family:Anton;font-size:64px;line-height:110px;text-align:center;opacity:0">{w}</div>', 5.34, 2.56)
    A(f'tl.fromTo("#gc{k}",{{opacity:0,y:60,rotation:{-8+k*8}}},{{opacity:1,y:0,rotation:0,duration:0.35,ease:"back.out(2.6)"}},{t:.3f});')
el(f'<div id="g2" § style="{TX};top:1450px;font-family:Montserrat;font-weight:700;font-size:44px;color:{WH}">força, resistência e muita energia</div>', 5.34, 2.56)
rise("#g2", 6.65, 20)
for s_ in ["#g1","#g2"]+[f"#gc{k}" for k in range(3)]: out(s_, 7.9)
# 4) professora Luciana
el(f'<div id="p1" § style="{TX};top:340px;font-family:Montserrat;font-weight:800;font-size:56px;letter-spacing:8px;color:{WH}">COM A PROFESSORA</div>', 7.9, 2.55)
rise("#p1", 7.95)
nome = "LUCIANA"; c = (len(nome)-1)/2
sp = "".join(f'<span id="l{i}" class="ch">{ch}</span>' for i, ch in enumerate(nome))
el(f'<div id="p2" § style="{TX};opacity:1;top:1290px;font-family:Anton;font-size:220px;color:{OR};letter-spacing:6px;-webkit-text-stroke:8px #120600;paint-order:stroke fill;text-shadow:0 0 60px rgba(255,90,0,.55)">{sp}</div>', 7.9, 2.55)
for i in range(len(nome)): A(f'tl.fromTo("#l{i}",{{opacity:0,x:{(i-c)*60:.0f},filter:"blur(12px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.5,ease:"expo.out"}},{8.15+abs(i-c)*0.03:.3f});')
out("#p1", 10.45); out("#p2", 10.45)
# 5) quartas e sextas às 10h
for k, (w, t) in enumerate([("QUARTAS", 10.47), ("E SEXTAS", 10.78)]):
    el(f'<div id="d{k}" § style="{TX};top:{300+k*150}px;font-family:Anton;font-size:150px;color:{WH}">{w}</div>', 10.45, 2.56)
    slam(f"#d{k}", t)
nums = ["​00", "​03", "​06", "​08", "10"]
spn = "".join(f'<span id="n{q}" class="nn">ÀS {n}H</span>' for q, n in enumerate(nums))
el(f'<div id="hh" § style="position:absolute;left:0;width:1080px;height:300px;top:1290px;font-family:Anton;font-size:230px;line-height:1;color:{OR};opacity:0;-webkit-text-stroke:8px #120600;paint-order:stroke fill;text-shadow:0 0 30px {OR},0 0 70px rgba(255,90,0,.7)">{spn}</div>', 10.45, 2.56)
A('tl.fromTo("#hh",{opacity:0,y:50},{opacity:1,y:0,duration:0.35,ease:"expo.out"},11.1);')
for q in range(len(nums)):
    t = 11.1 + q*0.07; A(f'tl.set("#n{q}",{{opacity:1}},{t:.2f});')
    if q < len(nums)-1: A(f'tl.set("#n{q}",{{opacity:0}},{t+0.07:.2f});')
shake("#hh", 11.73, 12)
for s_ in ("#d0","#d1","#hh"): out(s_, 13.0)
# 6) turma
el(f'<div id="vig" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;background:linear-gradient(180deg,rgba(0,0,0,0) 44%,rgba(0,0,0,.72) 55%,rgba(0,0,0,.82) 80%,rgba(0,0,0,.85))"></div>', 13.0, 2.9)
A('tl.fromTo("#vig",{opacity:0},{opacity:1,duration:0.3,ease:"none"},13.0);')
el(f'<div id="t1" § style="{TX};top:1010px;font-family:Anton;font-size:140px;color:{WH}">VEM PRA <span style="color:{OR}">TURMA!</span></div>', 13.0, 2.9)
slam("#t1", 13.1); shake("#t1", 13.38, 10)
el(f'<div id="t2" § style="position:absolute;left:290px;top:1190px;width:500px;height:100px;border-radius:50px;background:{OR};color:#fff;font-family:Anton;font-size:60px;line-height:100px;text-align:center;opacity:0">QUA E SEX • 10H</div>', 13.0, 2.9)
A('tl.fromTo("#t2",{opacity:0,y:30},{opacity:1,y:0,duration:0.35,ease:"back.out(2.5)"},13.45);')
el('<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:420px;top:1320px;width:240px;height:auto;opacity:0"/>', 13.0, 2.9)
A('tl.fromTo("#lg",{opacity:0,y:30,filter:"blur(8px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.45,ease:"expo.out"},13.7);')
el(f'<div id="t3" § style="{TX};top:1540px;font-family:Montserrat;font-weight:700;font-size:40px;letter-spacing:2px;color:#eee">@ctfire_</div>', 13.0, 2.9)
A('tl.fromTo("#t3",{opacity:0,y:16},{opacity:1,y:0,duration:0.3,ease:"power3.out"},13.85);')
el('<div id="flash" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0"></div>', 0, DUR)
for k, t in enumerate([2.792, 4.35, 5.346, 7.9, 10.454, 13.008]):
    A(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:0.45,duration:0.03,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t:.3f});')
    A(f'tl.fromTo("#flash",{{opacity:0.45}},{{opacity:0,duration:0.2,ease:"power2.out",immediateRender:false}},{t+0.03:.3f});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Funcional + GAP · Prof. Luciana</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
.ch{{display:inline-block;opacity:0}}
.nn{{position:absolute;left:0;top:0;width:1080px;text-align:center;opacity:0}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join("  "+e for e in els)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>
'''
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("index ok", len(js))
