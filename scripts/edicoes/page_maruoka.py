import sys, os
PROJ = os.path.abspath(sys.argv[1]); DUR = 15.0
NV, NV2, CY, LC, WH = "#0A1A3F", "#06112B", "#00A8F1", "#73E2FD", "#FFFFFF"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s}" data-duration="{d}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
IT = "font-style:italic"
def rise(sel, t, dy=60, dur=0.45):
    A(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},clipPath:"inset(100% 0% 0% 0%)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:{dur},ease:"expo.out"}},{t:.2f});')
def out(sel, t, dur=0.2):
    A(f'tl.fromTo("{sel}",{{opacity:1}},{{opacity:0,duration:{dur},ease:"power2.in",immediateRender:false}},{t-dur:.2f});')
# fundo marinho com brilho
el(f'<div id="bgg" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse 80% 50% at 50% 30%,#123A8A 0%,{NV} 55%,{NV2} 100%)"></div>', 0, DUR)
# linhas de velocidade (atrás de tudo)
import math
for k in range(9):
    y = 140 + k*205; w = 260 + (k*97) % 380; sp = 1.1 + (k % 4)*0.35
    el(f'<div id="sl{k}" § style="position:absolute;left:0;top:{y}px;width:{w}px;height:{3 + k%3}px;border-radius:3px;background:linear-gradient(90deg,rgba(115,226,253,0),{LC});opacity:0;rotate:-8deg"></div>', 0, DUR)
    for q in range(int(DUR/sp)+1):
        t = q*sp + (k*0.13) % sp
        if t > DUR - 0.2: break
        A(f'tl.fromTo("#sl{k}",{{opacity:0.55,x:1200}},{{opacity:0.55,x:-{w+100},duration:{sp:.2f},ease:"none",immediateRender:{"true" if q==0 else "false"}}},{t:.2f});')
# ---------- cena 1: corredores + 5K atrás
el('<img id="run" § src="assets/runners.png" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1055px;opacity:0"/>', 0, 6.6)
A('tl.fromTo("#run",{opacity:1,clipPath:"inset(100% 0% 0% 0%)",scale:1.12},{opacity:1,clipPath:"inset(0% 0% 0% 0%)",scale:1.0,duration:0.7,ease:"expo.out"},0.05);')
A('tl.fromTo("#run",{scale:1.0},{scale:1.06,duration:5.8,ease:"none",immediateRender:false},0.75);')
el(f'<div id="fade" § style="position:absolute;left:0;top:700px;width:1080px;height:400px;background:linear-gradient(180deg,rgba(10,26,63,0),{NV} 85%)"></div>', 0, 6.6)
sp5 = "".join(f'<span id="k{i}" class="ch">{c}</span>' for i, c in enumerate("5K"))
el(f'<div id="k5" data-layout-ignore § style="position:absolute;left:0;width:1080px;top:470px;text-align:center;font-family:Anton;{IT};font-size:660px;line-height:1;color:{WH};letter-spacing:-10px;padding:.24em 0 .16em 0;margin-top:-.24em;-webkit-text-stroke:8px {NV};paint-order:stroke fill;text-shadow:0 0 70px rgba(0,168,241,.75)">{sp5}</div>', 0, 3.5)
for i in range(2): A(f'tl.fromTo("#k{i}",{{opacity:0,y:-240,filter:"blur(14px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.35,ease:"power4.in"}},{0.55+i*0.08:.2f});')
out("#k5", 3.5)
el('<img id="runc" § src="assets/runners_cut.png" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1055px;opacity:0"/>', 0, 6.6)
A('tl.fromTo("#runc",{opacity:1,clipPath:"inset(100% 0% 0% 0%)",scale:1.12},{opacity:1,clipPath:"inset(0% 0% 0% 0%)",scale:1.0,duration:0.7,ease:"expo.out"},0.05);')
A('tl.fromTo("#runc",{scale:1.0},{scale:1.06,duration:5.8,ease:"none",immediateRender:false},0.75);')
for sel in ("#run", "#runc"):
    for k, (x, y) in enumerate([(14, -8), (-10, 6), (6, -3), (0, 0)]): A(f'tl.set("{sel}",{{x:{x},y:{y}}},{0.98+k*0.035:.3f});')
el(f'<div id="t1" § style="position:absolute;left:0;width:1080px;top:1330px;text-align:center;font-family:Anton;{IT};font-size:150px;line-height:1;color:{WH};padding:.24em 0 .16em 0;margin-top:-.24em;opacity:0">MARUOKA <span style="color:{CY}">RUN</span></div>', 0, 3.5)
rise("#t1", 1.1); out("#t1", 3.5)
el(f'<div id="t1b" § style="position:absolute;left:0;width:1080px;top:1510px;text-align:center;font-family:Montserrat;font-weight:700;font-size:44px;letter-spacing:8px;color:{LC};opacity:0">MARUOKA SUPLEMENTOS APRESENTA</div>', 0, 3.5)
rise("#t1b", 1.45, 20); out("#t1b", 3.5)
# ---------- cena 2: data e local
A('tl.fromTo("#run",{opacity:1},{opacity:0.28,duration:0.4,ease:"power2.out",immediateRender:false},3.4);')
A('tl.fromTo("#runc",{opacity:1},{opacity:0,duration:0.3,ease:"power2.out",immediateRender:false},3.4);')
el(f'<div id="d0" § style="position:absolute;left:0;width:1080px;top:640px;text-align:center;font-family:Montserrat;font-weight:800;font-size:56px;letter-spacing:14px;color:{LC};opacity:0">DOMINGO</div>', 3.5, 3.1)
rise("#d0", 3.6, 30)
days = ["​01", "​05", "​10", "15", "18", "20"]
dsp = "".join(f'<span id="dd{q}" class="nn">{d}</span>' for q, d in enumerate(days))
el(f'<div id="dd" § style="position:absolute;left:150px;width:520px;height:420px;top:730px;text-align:right;font-family:Anton;{IT};font-size:400px;line-height:1;color:{WH};opacity:0">{dsp}</div>', 3.5, 3.1)
A('tl.fromTo("#dd",{opacity:0,x:-60},{opacity:1,x:0,duration:0.4,ease:"expo.out"},3.7);')
for q in range(len(days)):
    t = 3.7 + q*0.07; A(f'tl.set("#dd{q}",{{opacity:1}},{t:.2f});')
    if q < len(days)-1: A(f'tl.set("#dd{q}",{{opacity:0}},{t+0.07:.2f});')
el(f'<div id="mm" § style="position:absolute;left:690px;top:810px;font-family:Anton;{IT};font-size:190px;line-height:1.1;color:{CY};opacity:0">/12</div>', 3.5, 3.1)
A('tl.fromTo("#mm",{opacity:0,x:60},{opacity:1,x:0,duration:0.4,ease:"expo.out"},4.1);')
el(f'<div id="hr" § style="position:absolute;left:390px;top:1190px;width:300px;height:110px;border-radius:55px;background:{CY};color:{NV};font-family:Anton;font-size:76px;line-height:110px;text-align:center;opacity:0">ÀS 8H</div>', 3.5, 3.1)
A('tl.fromTo("#hr",{opacity:0,y:40},{opacity:1,y:0,duration:0.4,ease:"back.out(2.5)"},4.4);')
el(f'<div id="loc" § style="position:absolute;left:140px;width:800px;top:1370px;text-align:center;opacity:0"><div style="font-family:Anton;{IT};font-size:110px;line-height:1.15;color:{WH}">📍 ARENA ZN</div><div style="font-family:Montserrat;font-weight:600;font-size:34px;line-height:1.35;color:#C9D6F2">Av. Eng. Caetano Álvares, 5380<br/>Vila Guaca · Zona Norte · SP</div></div>', 3.5, 3.1)
rise("#loc", 4.8)
for s_ in ("#d0", "#dd", "#mm", "#hr", "#loc"): out(s_, 6.6)
# ---------- cena 3: o que tem
A('tl.fromTo("#run",{opacity:0.28},{opacity:0,duration:0.3,ease:"none",immediateRender:false},6.4);')
el(f'<div id="ot" § style="position:absolute;left:0;width:1080px;top:380px;text-align:center;font-family:Anton;{IT};font-size:140px;line-height:1;color:{WH};padding:.24em 0 .16em 0;margin-top:-.24em;opacity:0">O QUE <span style="color:{CY}">TEM</span></div>', 6.6, 4.0)
rise("#ot", 6.7)
items = ["CORRIDA DE 5 KM", "CAMISETA OFICIAL", "MEDALHA", "MESA DE FRUTAS", "DEGUSTAÇÃO DE SUPLEMENTOS", "AULA DE FITDANCE", "DESAFIO DE FUTEVÔLEI"]
for k, it in enumerate(items):
    t = 7.0 + k*0.32; top = 620 + k*140
    el(f'<div id="it{k}" § style="position:absolute;left:150px;top:{top}px;width:780px;height:116px;border-radius:18px;background:rgba(255,255,255,.07);border-left:8px solid {CY};opacity:0">'
       f'<span style="position:absolute;left:24px;top:28px;width:60px;height:60px;border-radius:30px;background:{CY};color:{NV};font-family:Montserrat;font-weight:900;font-size:40px;line-height:60px;text-align:center">✓</span>'
       f'<span style="position:absolute;left:108px;top:26px;font-family:Montserrat;font-weight:800;font-size:{46 if len(it) < 20 else 37}px;line-height:64px;color:{WH};letter-spacing:1px">{it}</span></div>', 6.6, 4.0)
    A(f'tl.fromTo("#it{k}",{{opacity:0,x:-80,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,x:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.4,ease:"expo.out"}},{t:.2f});')
    out(f"#it{k}", 10.6)
out("#ot", 10.6)
# ---------- cena 4: preço
el(f'<div id="pi" § style="position:absolute;left:0;width:1080px;top:700px;text-align:center;font-family:Montserrat;font-weight:800;font-size:60px;letter-spacing:12px;color:{LC};opacity:0">INSCRIÇÃO</div>', 10.6, 2.5)
rise("#pi", 10.7, 30)
vals = ["​00", "10", "20", "30", "40", "50"]
vsp = "".join(f'<span id="pv{q}" class="nn" style="width:1080px">R$ {v}</span>' for q, v in enumerate(vals))
el(f'<div id="pv" § style="position:absolute;left:0;width:1080px;height:420px;top:810px;text-align:center;font-family:Anton;{IT};font-size:330px;line-height:1;color:{WH};opacity:0;text-shadow:0 0 50px rgba(0,168,241,.55)">{vsp}</div>', 10.6, 2.5)
A('tl.fromTo("#pv",{opacity:0,y:60},{opacity:1,y:0,duration:0.4,ease:"expo.out"},10.85);')
for q in range(len(vals)):
    t = 10.85 + q*0.08; A(f'tl.set("#pv{q}",{{opacity:1}},{t:.2f});')
    if q < len(vals)-1: A(f'tl.set("#pv{q}",{{opacity:0}},{t+0.08:.2f});')
A('tl.fromTo("#pv",{scale:1},{scale:1.1,duration:0.15,ease:"power2.out",immediateRender:false},11.35);')
A('tl.fromTo("#pv",{scale:1.1},{scale:1,duration:0.35,ease:"back.out(2.5)",immediateRender:false},11.5);')
el(f'<div id="pk" § style="position:absolute;left:0;width:1080px;top:1260px;text-align:center;font-family:Montserrat;font-weight:800;font-size:44px;color:{WH};opacity:0">camiseta <span style="color:{CY}">+</span> medalha <span style="color:{CY}">+</span> kit de suplementos</div>', 10.6, 2.5)
rise("#pk", 11.6, 20)
for s_ in ("#pi", "#pv", "#pk"): out(s_, 13.1)
# ---------- cena 5: assinatura
el('<img id="lg" § src="assets/maruoka_logo.png" alt="" style="position:absolute;left:306px;top:600px;width:468px;height:262px;opacity:0"/>', 13.1, 1.9)
A('tl.fromTo("#lg",{opacity:0,y:30,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.5,ease:"expo.out"},13.15);')
el(f'<div id="e1" § style="position:absolute;left:0;width:1080px;top:960px;text-align:center;font-family:Anton;{IT};font-size:150px;line-height:1;color:{WH};padding:.24em 0 .16em 0;margin-top:-.24em;opacity:0">MARUOKA <span style="color:{CY}">RUN 5K</span></div>', 13.1, 1.9)
rise("#e1", 13.3)
el(f'<div id="e2" § style="position:absolute;left:0;width:1080px;top:1160px;text-align:center;font-family:Montserrat;font-weight:800;font-size:46px;letter-spacing:4px;color:{LC};opacity:0">20/12 • 8H • ARENA ZN</div>', 13.1, 1.9)
rise("#e2", 13.45, 20)
el(f'<div id="e3" § style="position:absolute;left:290px;top:1280px;width:500px;height:96px;border-radius:48px;background:{CY};color:{NV};font-family:Montserrat;font-weight:900;font-size:36px;line-height:96px;text-align:center;opacity:0">INSCRIÇÕES NA BIO</div>', 13.1, 1.9)
A('tl.fromTo("#e3",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"back.out(2.5)"},13.6);')
# ---------- transições: faixa ciano diagonal
el(f'<div id="wipe" § style="position:absolute;left:-300px;top:-200px;width:900px;height:2400px;background:linear-gradient(90deg,{CY},{LC});rotate:12deg;opacity:0"></div>', 0, DUR)
for q, t in enumerate([3.5, 6.6, 10.6, 13.1]):
    A(f'tl.fromTo("#wipe",{{opacity:1,x:-1300}},{{opacity:1,x:1700,duration:0.4,ease:"power2.inOut",immediateRender:{"true" if q==0 else "false"}}},{t-0.2:.2f});')
el('<div id="flash" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0"></div>', 0, DUR)
for k, t in enumerate([0.95, 11.35]):
    A(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:0.4,duration:0.03,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t});')
    A(f'tl.fromTo("#flash",{{opacity:0.4}},{{opacity:0,duration:0.2,ease:"power2.out",immediateRender:false}},{t+0.03});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Maruoka Run 5K · motion</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{NV}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{NV}}}
.ch{{display:inline-block;opacity:0}}
.nn{{position:absolute;left:0;top:0;width:520px;text-align:inherit;opacity:0}}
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
