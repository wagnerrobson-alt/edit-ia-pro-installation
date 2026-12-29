import sys, os
PROJ = os.path.abspath(sys.argv[1]); DUR = 15.0
NV, NV2, CY, LC, WH = "#0A1A3F", "#06112B", "#00A8F1", "#73E2FD", "#FFFFFF"
B0, BP = 0.237, 0.3245
def bt(k): return round(B0 + BP * k, 3)
C1, C2, C3, C4 = bt(7), bt(16), bt(25), bt(34)   # trocas de cena na batida
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
IT = "font-style:italic"
PAD = "padding:.24em 0 .16em 0;margin-top:-.24em"
def slam(sel, t, s0=2.4): A(f'tl.fromTo("{sel}",{{opacity:0,scale:{s0},filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.24,ease:"power4.in"}},{t:.3f});')
def rise(sel, t, dy=60): A(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},clipPath:"inset(100% 0% 0% 0%)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.4,ease:"expo.out"}},{t:.3f});')
def out(sel, t, d=0.15): A(f'tl.fromTo("{sel}",{{opacity:1}},{{opacity:0,duration:{d},ease:"power2.in",immediateRender:false}},{t-d:.3f});')
def shake(sel, t, a=14):
    for k, (x, y) in enumerate([(a, -a*.6), (-a*.8, a*.5), (a*.5, a*.3), (0, 0)]): A(f'tl.set("{sel}",{{x:{x:.0f},y:{y:.0f}}},{t+k*0.035:.3f});')

# fundo marinho
el(f'<div id="bg" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse 80% 55% at 50% 40%,#123A8A 0%,{NV} 55%,{NV2} 100%)"></div>', 0, DUR)
# faixas diagonais de velocidade
for k in range(7):
    y = 120 + k * 270; w = 300 + (k * 131) % 420; sp = 0.9 + (k % 3) * 0.3
    el(f'<div id="sl{k}" data-layout-ignore § style="position:absolute;left:0;top:{y}px;width:{w}px;height:{4 + k % 3}px;border-radius:3px;background:linear-gradient(90deg,rgba(115,226,253,0),{LC});opacity:0;rotate:-10deg"></div>', 0, DUR)
    for q in range(int(DUR / sp) + 1):
        t = q * sp + (k * 0.17) % sp
        if t > DUR - sp: break
        A(f'tl.fromTo("#sl{k}",{{opacity:0.5,x:1250}},{{opacity:0.5,x:-{w+120},duration:{sp:.2f},ease:"none",immediateRender:{"true" if q==0 else "false"}}},{t:.3f});')

# ===== CENA 1: ÚLTIMA CHAMADA (sirene) =====
el(f'<div id="siren" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:{CY};opacity:0"></div>', 0, C1)
for k in range(7):
    t = bt(k)
    A(f'tl.fromTo("#siren",{{opacity:0.55}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:{"true" if k==0 else "false"}}},{t:.3f});')
el(f'<div id="a0" § style="position:absolute;left:0;width:1080px;top:560px;text-align:center;font-family:Montserrat;font-weight:800;font-size:46px;letter-spacing:14px;color:{LC};opacity:0">MARUOKA RUN 5K</div>', 0, C1)
rise("#a0", 0.1, 30)
el(f'<div id="a1" § style="position:absolute;left:0;width:1080px;top:650px;text-align:center;font-family:Anton;{IT};font-size:250px;line-height:.95;color:{WH};opacity:0;{PAD};text-shadow:0 0 60px rgba(0,168,241,.7)">ÚLTIMA</div>', 0, C1)
el(f'<div id="a2" § style="position:absolute;left:0;width:1080px;top:900px;text-align:center;font-family:Anton;{IT};font-size:250px;line-height:.95;color:{CY};opacity:0;{PAD};-webkit-text-stroke:6px {NV2};paint-order:stroke fill;text-shadow:0 0 60px rgba(0,168,241,.8)">CHAMADA</div>', 0, C1)
slam("#a1", bt(0)); shake("#a1", bt(0) + 0.24)
slam("#a2", bt(2)); shake("#a2", bt(2) + 0.24, 18)
for k in (4, 5, 6):
    A(f'tl.fromTo(["#a1","#a2"],{{scale:1.06}},{{scale:1,duration:0.25,ease:"power2.out",immediateRender:false}},{bt(k):.3f});')
el(f'<div id="a3" § style="position:absolute;left:290px;width:500px;top:1200px;height:86px;border-radius:43px;background:{WH};color:{NV};text-align:center;font-family:Montserrat;font-weight:900;font-size:40px;line-height:86px;letter-spacing:4px;opacity:0">DOMINGO • 20/12</div>', 0, C1)
A(f'tl.fromTo("#a3",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.3,ease:"back.out(2.4)"}},{bt(4):.3f});')
for s_ in ("#a0", "#a1", "#a2", "#a3"): out(s_, C1)

# ===== CENA 2: É ESTE DOMINGO · 20 DEZ · 8H =====
el(f'<div id="b1" § style="position:absolute;left:0;width:1080px;top:330px;text-align:center;font-family:Montserrat;font-weight:800;font-size:64px;letter-spacing:10px;color:{LC};opacity:0">É ESTE</div>', C1, C2 - C1)
el(f'<div id="b2" § style="position:absolute;left:0;width:1080px;top:410px;text-align:center;font-family:Anton;{IT};font-size:220px;line-height:1;color:{WH};opacity:0;{PAD}">DOMINGO</div>', C1, C2 - C1)
rise("#b1", C1 + 0.02, 30); slam("#b2", bt(8)); shake("#b2", bt(8) + 0.24)
# cartão de calendário
el(f'<div id="cal" § style="position:absolute;left:300px;top:760px;width:480px;height:520px;border-radius:40px;background:{WH};overflow:hidden;opacity:0;box-shadow:0 30px 80px rgba(0,0,0,.5)"><div style="height:130px;background:{CY};color:{WH};font-family:Montserrat;font-weight:900;font-size:64px;line-height:130px;text-align:center;letter-spacing:10px">DEZ</div><div id="calnum" style="font-family:Anton;font-size:330px;line-height:390px;text-align:center;color:{NV}">20</div></div>', C1, C2 - C1)
A(f'tl.fromTo("#cal",{{opacity:0,rotationX:-90,y:80}},{{opacity:1,rotationX:0,y:0,duration:0.45,ease:"back.out(1.8)"}},{bt(10):.3f});')
A(f'tl.fromTo("#cal",{{rotation:0}},{{rotation:-3,duration:0.2,yoyo:true,repeat:1,ease:"sine.inOut"}},{bt(12):.3f});')
el(f'<div id="b3" § style="position:absolute;left:0;width:1080px;top:1340px;text-align:center;font-family:Anton;{IT};font-size:170px;line-height:1;color:{CY};opacity:0;{PAD};text-shadow:0 0 50px rgba(0,168,241,.7)">ÀS 8H</div>', C1, C2 - C1)
slam("#b3", bt(13)); shake("#b3", bt(13) + 0.24)
for s_ in ("#b1", "#b2", "#cal", "#b3"): out(s_, C2)

# ===== CENA 3: corredores + local =====
el('<img id="run" § src="assets/runners.png" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1055px;opacity:0"/>', C2, C3 - C2)
A(f'tl.fromTo("#run",{{opacity:1,clipPath:"inset(0% 0% 100% 0%)",scale:1.15}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",scale:1.0,duration:0.55,ease:"expo.out"}},{C2:.3f});')
A(f'tl.to("#run",{{scale:1.07,duration:{C3-C2-0.6:.2f},ease:"none"}},{C2+0.55:.3f});')
el(f'<div id="rf" § style="position:absolute;left:0;top:760px;width:1080px;height:320px;background:linear-gradient(180deg,rgba(10,26,63,0),{NV} 85%)"></div>', C2, C3 - C2)
el(f'<div id="c1" § style="position:absolute;left:0;width:1080px;top:1100px;text-align:center;font-family:Montserrat;font-weight:800;font-size:50px;letter-spacing:10px;color:{LC};opacity:0">LOCAL</div>', C2, C3 - C2)
el(f'<div id="c2" § style="position:absolute;left:0;width:1080px;top:1170px;text-align:center;font-family:Anton;{IT};font-size:210px;line-height:1;color:{WH};opacity:0;{PAD}">ARENA ZN</div>', C2, C3 - C2)
el(f'<div id="c3" § style="position:absolute;left:0;width:1080px;top:1410px;text-align:center;font-family:Montserrat;font-weight:700;font-size:46px;line-height:1.35;color:{WH};opacity:0">Av. Eng. Caetano Álvares, 5380<br><span style="color:{LC}">Zona Norte · São Paulo</span></div>', C2, C3 - C2)
rise("#c1", bt(17), 30); slam("#c2", bt(18)); shake("#c2", bt(18) + 0.24); rise("#c3", bt(20), 30)
for s_ in ("#run", "#rf", "#c1", "#c2", "#c3"): out(s_, C3)

# ===== CENA 4: o que tem (faixas correndo) =====
el(f'<div id="d0" § style="position:absolute;left:0;width:1080px;top:300px;text-align:center;font-family:Anton;{IT};font-size:150px;line-height:1;color:{WH};opacity:0;{PAD}">O QUE TEM</div>', C3, C4 - C3)
slam("#d0", C3 + 0.02)
ROWS = [
    ("CORRIDA 5 KM", "MEDALHA", "CAMISETA OFICIAL"),
    ("MESA DE FRUTAS", "DEGUSTAÇÃO DE SUPLEMENTOS"),
    ("BRINDES", "AULA DE FITDANCE", "DESAFIO DE FUTEVÔLEI"),
]
for r, items in enumerate(ROWS):
    txt = "".join(f'<span style="margin:0 26px">{it}</span><span style="color:{CY}">✦</span>' for it in items) * 3
    bgc, fc = (CY, WH) if r % 2 == 0 else (WH, NV)
    y = 620 + r * 230
    el(f'<div id="dr{r}" § style="position:absolute;left:-200px;top:{y}px;width:1480px;height:170px;background:{bgc};rotate:{-4 if r%2==0 else 3}deg;overflow:hidden;opacity:0;box-shadow:0 18px 50px rgba(0,0,0,.4)"><div id="dt{r}" style="position:absolute;left:0;top:0;white-space:nowrap;font-family:Anton;{IT};font-size:110px;line-height:170px;color:{fc}">{txt}</div></div>', C3, C4 - C3)
    t = bt(26 + r)
    A(f'tl.fromTo("#dr{r}",{{opacity:0,x:{-1200 if r%2==0 else 1200}}},{{opacity:1,x:0,duration:0.35,ease:"expo.out"}},{t:.3f});')
    A(f'tl.fromTo("#dt{r}",{{x:{0 if r%2==0 else -1600}}},{{x:{-1600 if r%2==0 else 0},duration:{C4-t:.2f},ease:"none"}},{t:.3f});')
for s_ in ["#d0"] + [f"#dr{r}" for r in range(3)]: out(s_, C4)

# ===== CENA 5: preço + chamada final =====
el(f'<div id="e0" § style="position:absolute;left:0;width:1080px;top:300px;text-align:center;font-family:Montserrat;font-weight:800;font-size:54px;letter-spacing:10px;color:{LC};opacity:0">INSCRIÇÃO</div>', C4, DUR - C4)
rise("#e0", C4 + 0.02, 30)
el(f'<div id="e1" § style="position:absolute;left:0;width:1080px;top:380px;text-align:center;font-family:Anton;{IT};font-size:300px;line-height:1;color:{WH};opacity:0;{PAD};text-shadow:0 0 70px rgba(0,168,241,.8)"><span style="font-size:150px;color:{CY}">R$</span>50</div>', C4, DUR - C4)
slam("#e1", bt(35)); shake("#e1", bt(35) + 0.24, 18)
el(f'<div id="e2" § style="position:absolute;left:190px;width:700px;top:790px;height:130px;border-radius:65px;background:{CY};color:{WH};text-align:center;font-family:Anton;{IT};font-size:80px;line-height:130px;opacity:0;box-shadow:0 0 60px rgba(0,168,241,.7)">GARANTA SUA VAGA</div>', C4, DUR - C4)
A(f'tl.fromTo("#e2",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2.4)"}},{bt(37):.3f});')
for k in range(39, 45, 2):
    A(f'tl.fromTo("#e2",{{scale:1.07}},{{scale:1,duration:0.28,ease:"power2.out",immediateRender:false}},{bt(k):.3f});')
el(f'<div id="e3" § style="position:absolute;left:0;width:1080px;top:970px;text-align:center;font-family:Montserrat;font-weight:900;font-size:60px;letter-spacing:6px;color:{WH};opacity:0">INSCRIÇÕES NA BIO</div>', C4, DUR - C4)
rise("#e3", bt(38), 30)
el('<img id="lg" § src="assets/maruoka_logo.png" alt="" style="position:absolute;left:330px;top:1170px;width:420px;height:auto;opacity:0;border-radius:24px"/>', C4, DUR - C4)
A(f'tl.fromTo("#lg",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.45,ease:"expo.out"}},{bt(39):.3f});')
el(f'<div id="e4" § style="position:absolute;left:0;width:1080px;top:1470px;text-align:center;font-family:Montserrat;font-weight:800;font-size:46px;letter-spacing:3px;color:{LC};opacity:0">DOMINGO 20/12 • 8H • ARENA ZN</div>', C4, DUR - C4)
rise("#e4", bt(40), 24)

# flash nas trocas
el('<div id="fl" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0"></div>', 0, DUR)
for k, t in enumerate([C1, C2, C3, C4]):
    A(f'tl.fromTo("#fl",{{opacity:0}},{{opacity:0.8,duration:0.03,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t-0.03:.3f});')
    A(f'tl.fromTo("#fl",{{opacity:0.8}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t:.3f});')

page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Maruoka Run 5K · última chamada</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{NV2}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{NV2};perspective:1400px}}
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
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("ok", C1, C2, C3, C4, len(js))
