import json, os, re, sys
PROJ = os.path.abspath(sys.argv[1]); P = json.load(open(sys.argv[2]))
DUR = P["dur"]; W = P["words"]; TEND = P["end"]
NV, NV2, CY, LC, WH = "#0A1A3F", "#06112B", "#00A8F1", "#73E2FD", "#FFFFFF"
IT = "font-style:italic"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
def wt(word, n=0, after=0):
    return [w for w in W if w[2].rstrip(",.").lower() == word.lower() and w[0] >= after][n][0]
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
el('<div id="topsh" § style="position:absolute;left:0;top:0;width:1080px;height:520px;background:linear-gradient(180deg,rgba(6,17,43,.65),rgba(6,17,43,0))"></div>', 0, TEND)
el('<div id="botsh" § style="position:absolute;left:0;top:1340px;width:1080px;height:580px;background:linear-gradient(180deg,rgba(6,17,43,0),rgba(6,17,43,.6))"></div>', 0, TEND)
# ----- cartões de informação (no alto, longe do rosto)
CARDS = [
    (wt("Arena"), "ARENA ZN", "Av. Eng. Caetano Álvares, 5380 · Zona Norte"),
    (wt("amanhã"), "AMANHÃ · DOMINGO 20/12", "Maruoka Run 5K"),
    (wt("FitDance", 0, 8), "AULÃO DE FITDANCE", "aberto para a mulherada"),
    (wt("brinde"), "BRINDE PRA QUEM PARTICIPAR", "com várias maquiagens"),
    (wt("inscreve"), "INSCRIÇÃO R$ 50", "link na bio"),
    (wt("dançar"), "SÓ QUER DANÇAR?", "pode vir também"),
    (wt("10", 0, 25), "FITDANCE · 10H", ""),
    (wt("oito"), "CORRIDA 5K · 8H", "domingo 20/12"),
]
for k, (s, big, small) in enumerate(CARDS):
    s = s - 0.05; e = CARDS[k+1][0] - 0.1 if k + 1 < len(CARDS) else TEND - 0.1
    sub = f'<div style="font-family:Montserrat;font-weight:700;font-size:36px;color:{LC};margin-top:8px;{IT if False else ""}">{small}</div>' if small else ""
    el(f'<div id="cd{k}" § style="position:absolute;left:70px;top:170px;width:940px;opacity:0"><div style="display:inline-block;background:{NV};border-left:14px solid {CY};border-radius:14px;padding:22px 34px 18px;box-shadow:0 14px 40px rgba(0,0,0,.45)"><div style="font-family:Anton;{IT};font-size:76px;line-height:1;color:{WH};white-space:nowrap">{big}</div>{sub}</div></div>', s, e - s)
    A(f'tl.fromTo("#cd{k}",{{opacity:0,x:-120,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,x:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"expo.out"}},{s:.3f});')
    A(f'tl.fromTo("#cd{k}",{{opacity:1}},{{opacity:0,duration:0.12,ease:"power2.in",immediateRender:false}},{e-0.12:.3f});')
# ----- legenda limpa
ws = [w for w in W if w[0] < TEND - 0.05]
groups, cur = [], []
for w in ws:
    if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.45): groups.append(cur); cur = []
    cur.append(w)
    if re.search(r"[.,?!]$", w[2]): groups.append(cur); cur = []
if cur: groups.append(cur)
for gi, g in enumerate(groups):
    s = g[0][0]; nxt = groups[gi+1][0][0] if gi + 1 < len(groups) else TEND
    e = max(min(nxt, g[-1][1] + 0.5, TEND), s + 0.3)
    spans = " ".join(f'<span id="w{gi}_{j}">{w[2].rstrip(",.").replace("...", "")}</span>' for j, w in enumerate(g))
    el(f'<div id="c{gi}" data-cap="1" §>{spans}</div>', s, e - s)
    A(f'tl.fromTo("#c{gi}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.14,ease:"power3.out"}},{s:.3f});')
    for j, w in enumerate(g):
        A(f'tl.set("#w{gi}_{j}",{{color:"{LC}"}},{w[0]:.3f});')
        if j < len(g) - 1: A(f'tl.set("#w{gi}_{j}",{{color:"{WH}"}},{g[j+1][0]:.3f});')
# ----- cartela final
a = TEND; d = DUR - a
el(f'<div id="ebg" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse 80% 55% at 50% 40%,#123A8A 0%,{NV} 55%,{NV2} 100%)"></div>', a, d)
el('<img id="lg" § src="assets/maruoka_logo.png" alt="" style="position:absolute;left:310px;top:250px;width:460px;height:auto;opacity:0;border-radius:24px"/>', a, d)
A(f'tl.fromTo("#lg",{{opacity:0,y:30,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.45,ease:"expo.out"}},{a+0.05:.3f});')
el(f'<div id="e1" § style="position:absolute;left:0;width:1080px;top:560px;text-align:center;font-family:Anton;{IT};font-size:150px;line-height:1;color:{WH};opacity:0;padding:.24em 0 .16em;margin-top:-.24em;text-shadow:0 0 60px rgba(0,168,241,.7)">MARUOKA RUN 5K</div>', a, d)
A(f'tl.fromTo("#e1",{{opacity:0,scale:1.8,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"power4.out"}},{a+0.2:.3f});')
el(f'<div id="e2" § style="position:absolute;left:190px;width:700px;top:760px;height:110px;border-radius:55px;background:{CY};color:{WH};text-align:center;font-family:Anton;{IT};font-size:66px;line-height:110px;opacity:0">AMANHÃ · DOMINGO 20/12</div>', a, d)
A(f'tl.fromTo("#e2",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2.2)"}},{a+0.45:.3f});')
LINES = [("CORRIDA 5K", "8H"), ("AULÃO DE FITDANCE", "10H"), ("INSCRIÇÃO", "R$ 50")]
for k, (l, r) in enumerate(LINES):
    y = 940 + k * 120
    el(f'<div id="el{k}" § style="position:absolute;left:150px;width:780px;top:{y}px;height:96px;border-bottom:3px solid rgba(115,226,253,.35);opacity:0"><span style="position:absolute;left:0;top:14px;font-family:Montserrat;font-weight:800;font-size:52px;color:{WH}">{l}</span><span style="position:absolute;right:0;top:4px;font-family:Anton;{IT};font-size:70px;color:{CY}">{r}</span></div>', a, d)
    A(f'tl.fromTo("#el{k}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:0.35,ease:"expo.out"}},{a+0.65+k*0.12:.3f});')
el(f'<div id="e3" § style="position:absolute;left:0;width:1080px;top:1340px;text-align:center;font-family:Montserrat;font-weight:700;font-size:42px;line-height:1.35;color:{WH};opacity:0">ARENA ZN · Av. Eng. Caetano Álvares, 5380<br><span style="color:{LC}">Zona Norte · São Paulo</span></div>', a, d)
A(f'tl.fromTo("#e3",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{a+1.1:.3f});')
el(f'<div id="e4" § style="position:absolute;left:0;width:1080px;top:1520px;text-align:center;font-family:Montserrat;font-weight:900;font-size:54px;letter-spacing:5px;color:{WH};opacity:0">INSCRIÇÕES NA BIO</div>', a, d)
A(f'tl.fromTo("#e4",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2)"}},{a+1.3:.3f});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Maruoka Run 5K · convite</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{NV2}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{NV2}}}
[data-cap]{{position:absolute;left:110px;width:860px;top:1540px;text-align:center;font-family:Montserrat;font-weight:700;font-size:56px;line-height:1.15;color:{WH};opacity:0;text-shadow:0 3px 14px rgba(0,0,0,.6)}}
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
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("ok", len(groups), len(js))
