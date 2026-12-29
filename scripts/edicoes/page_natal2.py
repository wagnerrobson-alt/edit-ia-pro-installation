import json, os, re, sys, random
PROJ = os.path.abspath(sys.argv[1]); P = json.load(open(sys.argv[2]))
DUR = P["dur"]; OR = "#FF5A00"; WH = "#FFFFFF"; GD = "#FFD27A"
random.seed(11)
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
el('<div id="shade" § style="position:absolute;left:0;top:1150px;width:1080px;height:770px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.45) 50%,rgba(0,0,0,.6))"></div>', 0, DUR)
# neve leve
for k in range(34):
    x = random.randint(0, 1080); sz = random.randint(5, 12); dd = random.uniform(5, 9); t0 = random.uniform(-dd, DUR - 1)
    s = max(t0, 0); d = min(dd - (s - t0), DUR - s)
    if d < 0.5: continue
    y0 = -40 + (s - t0) / dd * 2000
    el(f'<div id="sn{k}" data-layout-ignore § style="position:absolute;left:{x}px;top:0;width:{sz}px;height:{sz}px;border-radius:50%;background:#fff;opacity:{random.uniform(.35,.75):.2f};filter:blur({1 if sz>8 else 0}px)"></div>', s, d)
    A(f'tl.fromTo("#sn{k}",{{y:{y0:.0f},x:0}},{{y:{y0 + d/dd*2000:.0f},x:{random.randint(-80,80)},duration:{d:.2f},ease:"none"}},{s:.3f});')
# legendas
W = P["words"]; tf = [sh["start"] for sh in P["shots"] if sh["nm"] == "IMG_8688"][0] + 0.15
ws = W
groups, cur = [], []
for w in ws:
    if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.45): groups.append(cur); cur = []
    cur.append(w)
    if re.search(r"[.,?!]$", w[2]): groups.append(cur); cur = []
if cur: groups.append(cur)
for gi, g in enumerate(groups):
    s = g[0][0]; nxt = groups[gi+1][0][0] if gi + 1 < len(groups) else DUR - 0.3
    e = max(min(nxt, g[-1][1] + 0.5), s + 0.35)
    spans = " ".join(f'<span id="w{gi}_{j}">{w[2].rstrip(",.")}</span>' for j, w in enumerate(g))
    el(f'<div id="c{gi}" data-cap="1" §>{spans}</div>', s, e - s)
    A(f'tl.fromTo("#c{gi}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.16,ease:"power3.out"}},{s:.3f});')
    for j, w in enumerate(g):
        A(f'tl.set("#w{gi}_{j}",{{color:"{GD}"}},{w[0]:.3f});')
        if j < len(g) - 1: A(f'tl.set("#w{gi}_{j}",{{color:"{WH}"}},{g[j+1][0]:.3f});')
# texto final
a = tf - 0.05; d = DUR - a
el(f'<div id="f1" § style="position:absolute;left:0;width:1080px;top:230px;text-align:center;font-family:Caveat;font-weight:700;font-size:170px;line-height:1;color:{WH};opacity:0;padding:.2em 0 .12em;margin-top:-.2em;text-shadow:0 6px 30px rgba(0,0,0,.65)">Feliz Natal,</div>', a, d)
A(f'tl.fromTo("#f1",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.6,ease:"expo.out"}},{a:.3f});')
el(f'<div id="f2" § style="position:absolute;left:0;width:1080px;top:410px;text-align:center;font-family:Anton;font-size:120px;line-height:1;color:{OR};opacity:0;padding:.2em 0 .12em;margin-top:-.2em;text-shadow:0 6px 30px rgba(0,0,0,.6)">FAMÍLIA FIRE! <span style="font-family:\'Noto Color Emoji\'">🔥🎄</span></div>', a, d)
A(f'tl.fromTo("#f2",{{opacity:0,scale:1.5,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.45,ease:"power4.out"}},{a+0.75:.3f});')
el('<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:430px;top:1600px;width:200px;height:auto;opacity:0;filter:drop-shadow(0 4px 14px rgba(0,0,0,.6))"/>', a, d)
A(f'tl.fromTo("#lg",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{a+1.3:.3f});')
el('<div id="topsh" § style="position:absolute;left:0;top:0;width:1080px;height:700px;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0))"></div>', a, d)
A(f'tl.fromTo("#topsh",{{opacity:0}},{{opacity:1,duration:0.6,ease:"none"}},{a:.3f});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Café de Natal · CT Fire</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:Caveat;src:url("assets/Caveat.ttf") format("truetype");font-weight:400 700;font-display:block}}
@font-face{{font-family:"Noto Color Emoji";src:url("assets/NotoColorEmoji.ttf") format("truetype");font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
[data-cap]{{position:absolute;left:110px;width:860px;top:1430px;text-align:center;font-family:Montserrat;font-weight:800;font-size:58px;line-height:1.15;color:{WH};opacity:0;
 text-shadow:0 3px 0 rgba(0,0,0,.55),0 6px 24px rgba(0,0,0,.6)}}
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
