import json, os, re, sys
PROJ = os.path.abspath(sys.argv[1]); P = json.load(open(sys.argv[2]))
DUR = P["dur"]; S = P["segs"]; OR = "#FF5A00"; WH = "#FFFFFF"; BK = "#0B0B0B"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
def st(i): return S[i]["start"]
def en(i): return S[i]["start"] + S[i]["dur"]
def shake(sel, t, a=14, n=4):
    pts = [(a, -a*.6), (-a*.8, a*.5), (a*.5, a*.3), (-a*.4, -a*.3), (a*.3, a*.2), (0, 0)][:n] + [(0, 0)]
    for k, (x, y) in enumerate(pts): A(f'tl.set("{sel}",{{x:{x:.0f},y:{y:.0f}}},{t+k*0.035:.3f});')
def glitch(sel, t):
    for k, (a, b) in enumerate([(10, -8), (-12, 6), (6, -4), (0, 0)]):
        sh = f"{a}px 0 0 rgba(0,229,255,.85),{b}px 0 0 rgba(255,0,60,.85)" if a else "0 0 0 rgba(0,0,0,0)"
        A(f'tl.set("{sel}",{{textShadow:"{sh}"}},{t+k*0.04:.3f});')

# ---------- fundo ----------
el(f'<img id="tex" § src="assets/tex.jpg" alt="" style="position:absolute;left:-60px;top:-110px;width:1200px;height:2140px;opacity:1"/>', 0, DUR)
A(f'tl.fromTo("#tex",{{scale:1,rotation:0}},{{scale:1.25,rotation:6,duration:{DUR:.2f},ease:"none"}},0);')
el('<div id="tint" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,rgba(255,90,0,.18),rgba(0,0,0,.55) 70%)"></div>', 0, DUR)

# ---------- texto cinético (atrás das pessoas) ----------
EMPH = re.compile(r"^(6|12|5|R\$138|Doze|Seis|seis|CT|FIRE|burro|matemática|desconfiar|promoção|ganha|compra|preguiça|bolso|finalmente|anual|recepção|gente|sim|lógico|apenas|vantagem|prejuízo|Garanta)", re.I)
CEN = {}
gid = 0; styles = ["slam", "side", "rise", "slam", "rise", "side"]
cuts = [st(i) for i in range(1, len(S))]
for si, sg in enumerate(S[:7]):
    ws = sg["words"]
    groups, cur = [], []
    for w in ws:
        if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.5): groups.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.,?!…]$", w[2]): groups.append(cur); cur = []
    if cur: groups.append(cur)
    for gi, g in enumerate(groups):
        gid += 1
        s = g[0][0] - 0.04
        e = groups[gi+1][0][0] - 0.04 if gi + 1 < len(groups) else en(si) - 0.02
        e = max(e, s + 0.3)
        lines = [w[2].rstrip(",.") .upper() for w in g]
        n = len(lines); lh = [min(250, int(960 / (0.5 * max(len(x), 3)))) for x in lines]
        tot = sum(int(h * 0.92) for h in lh); y = 560 - tot // 2
        stl = styles[gid % len(styles)]
        for j, (w, txt, fs) in enumerate(zip(g, lines, lh)):
            emph = bool(EMPH.match(w[2]))
            col = OR if emph else WH
            outline = (not emph) and (j % 2 == 1) and n > 1
            css = (f"color:transparent;-webkit-text-stroke:5px {WH}" if outline else f"color:{col}")
            glow = ";filter:drop-shadow(0 0 30px rgba(255,90,0,.7))" if emph else ""
            id_ = f"g{gid}_{j}"
            el(f'<div id="{id_}" § style="position:absolute;left:0;width:1080px;top:{y}px;text-align:center;font-family:Anton;font-size:{fs}px;line-height:1;white-space:nowrap;opacity:0;{css}{glow}">{txt}</div>', s, e - s)
            t = max(w[0] - 0.03, s)
            if stl == "slam":
                A(f'tl.fromTo("#{id_}",{{opacity:0,scale:2.3}},{{opacity:1,scale:1,duration:0.2,ease:"power4.in"}},{t:.3f});')
            elif stl == "side":
                dx = -700 if j % 2 == 0 else 700
                A(f'tl.fromTo("#{id_}",{{opacity:0,x:{dx},skewX:{-25 if dx<0 else 25}}},{{opacity:1,x:0,skewX:0,duration:0.22,ease:"expo.out"}},{t:.3f});')
            else:
                A(f'tl.fromTo("#{id_}",{{opacity:0,y:120,clipPath:"inset(0% 0% 100% 0%)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.22,ease:"expo.out"}},{t:.3f});')
            if emph and not outline: glitch(f"#{id_}", t + 0.2); shake(f"#{id_}", t + 0.2, 12)
            ex = e
            cut = any(abs(ex - (c - 0.02)) < 0.05 or abs(ex - (c - 0.04)) < 0.05 for c in cuts)
            ok_out = ex - (0.16 if cut else 0.08) >= t + 0.24
            if not ok_out: pass
            elif cut:
                A(f'tl.fromTo("#{id_}",{{opacity:1,scale:1,rotation:0}},{{opacity:0,scale:2.6,rotation:{18 if j%2 else -18},duration:0.16,ease:"power3.in",immediateRender:false}},{ex-0.16:.3f});')
            else:
                A(f'tl.fromTo("#{id_}",{{opacity:1}},{{opacity:0,duration:0.08,ease:"none",immediateRender:false}},{ex-0.08:.3f});')
            y += int(fs * 0.92)

# ---------- pessoas recortadas (na frente do texto) ----------
PEOPLE = [("w", 0), ("a", 1), ("w2", 2), ("a2", 3), ("w", 4), ("a", 5), ("both", 6)]
DIM = {"w": (979, 1773), "w2": (1080, 1612), "a": (931, 1564), "a2": (1080, 1805), "both": (1080, 1522)}
for k, (nm, si) in enumerate(PEOPLE):
    s = st(si); e = en(si) if si < 6 else DUR
    W0, H0 = DIM[nm]; wd = 900 if nm != "both" else 1000; ht = int(H0 * wd / W0)
    top = 860 if nm != "both" else 900
    id_ = f"p{k}"
    el(f'<img id="{id_}" § src="assets/{nm}_duo.png" alt="" style="position:absolute;left:{(1080-wd)//2}px;top:{top}px;width:{wd}px;height:{ht}px;opacity:0;transform-origin:50% 20%;filter:drop-shadow(0 0 40px rgba(0,0,0,.8))"/>', s, e - s)
    A(f'tl.fromTo("#{id_}",{{opacity:0,scale:1.25,y:120,filter:"blur(18px) drop-shadow(0 0 40px rgba(0,0,0,.8))"}},{{opacity:1,scale:1,y:0,filter:"blur(0px) drop-shadow(0 0 40px rgba(0,0,0,.8))",duration:0.35,ease:"expo.out"}},{s:.3f});')
    A(f'tl.to("#{id_}",{{scale:1.06,duration:{max(e-s-0.4,0.3):.2f},ease:"none"}},{s+0.35:.3f});')
    if si < 6:
        A(f'tl.fromTo("#{id_}",{{opacity:1}},{{opacity:0,duration:0.1,ease:"none",immediateRender:false}},{e-0.1:.3f});')
# nome de quem fala (no canto, longe do rosto)
NAMES = [(0, "WAGNER"), (1, "ARNALDO"), (2, "WAGNER"), (3, "ARNALDO"), (4, "WAGNER"), (5, "ARNALDO")]
for k, (si, nm) in enumerate(NAMES):
    s = st(si) + 0.15; e = en(si)
    el(f'<div id="nm{k}" § style="position:absolute;left:70px;top:1690px;padding:10px 26px 6px;background:{OR};color:{BK};font-family:Anton;font-size:52px;line-height:1;letter-spacing:3px;opacity:0;transform:rotate(-4deg)">{nm}</div>', s, e - s)
    A(f'tl.fromTo("#nm{k}",{{opacity:0,x:-200}},{{opacity:1,x:0,duration:0.3,ease:"back.out(2)"}},{s:.3f});')
    A(f'tl.fromTo("#nm{k}",{{opacity:1}},{{opacity:0,duration:0.1,immediateRender:false}},{e-0.1:.3f});')

# ---------- cartaz final ----------
a = st(7); d = DUR - a
el(f'<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:400px;top:150px;width:280px;height:auto;opacity:0"/>', a, d)
A(f'tl.fromTo("#lg",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.35,ease:"expo.out"}},{a+0.05:.3f});')
el(f'<div id="k1" § style="position:absolute;left:0;width:1080px;top:330px;text-align:center;font-family:Anton;font-size:210px;line-height:1;color:{WH};opacity:0">COMPRE 6</div>', a, d)
A(f'tl.fromTo("#k1",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.22,ease:"power4.in"}},{a+0.15:.3f});')
shake("#k1", a + 0.37, 14); glitch("#k1", a + 0.37)
el(f'<div id="k2" § style="position:absolute;left:0;width:1080px;top:540px;text-align:center;font-family:\'Permanent Marker\';font-size:150px;line-height:1.1;color:{OR};opacity:0;filter:drop-shadow(0 0 30px rgba(255,90,0,.8))">ganhe +6</div>', a, d)
A(f'tl.fromTo("#k2",{{opacity:0,scale:0.4,rotation:-20}},{{opacity:1,scale:1,rotation:-6,duration:0.35,ease:"back.out(2.2)"}},{a+0.45:.3f});')
el(f'<div id="k3" § style="position:absolute;left:140px;width:800px;top:1560px;padding:18px 0 14px;text-align:center;background:{OR};color:{WH};font-family:Anton;font-size:64px;line-height:1;border-radius:18px;opacity:0">PLANO ANUAL · 1 + 5x R$138</div>', a, d)
A(f'tl.fromTo("#k3",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.3,ease:"back.out(2)"}},{a+0.75:.3f});')
el(f'<div id="k4" § style="position:absolute;left:0;width:1080px;top:1680px;text-align:center;font-family:Montserrat;font-weight:800;font-size:40px;color:{WH};opacity:0;text-shadow:0 4px 18px #000">garanta na recepção · <span style="color:{OR}">@ctfire_</span></div>', a, d)
A(f'tl.fromTo("#k4",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{a+0.95:.3f});')

# ---------- flashes nas trocas de cena ----------
el('<div id="fl" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0"></div>', 0, DUR)
for k, t in enumerate([st(i) for i in range(1, 8)]):
    A(f'tl.fromTo("#fl",{{opacity:0}},{{opacity:0.85,duration:0.03,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t-0.03:.3f});')
    A(f'tl.fromTo("#fl",{{opacity:0.85}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t:.3f});')
el('<div id="grain" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:.10;background-image:url(assets/grain.png);mix-blend-mode:overlay"></div>', 0, DUR)
for k in range(int(DUR * 12)):
    A(f'tl.set("#grain",{{backgroundPosition:"{(k*137)%400}px {(k*271)%400}px"}},{k/12:.3f});')

page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>CT FIRE · 6 mais 6 · flyer animado</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:"Permanent Marker";src:url("assets/PermanentMarker-Regular.ttf") format("truetype");font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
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
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("ok", gid, len(js))
