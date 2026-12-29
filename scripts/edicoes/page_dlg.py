import json, os, re, sys
PROJ = os.path.abspath(sys.argv[1]); P = json.load(open(sys.argv[2]))
DUR = P["dur"]; OR = "#FF5A00"; WH = "#FFFFFF"; BK = "#0B0B0B"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
def pop(sel, t, dy=40): A(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"back.out(2.2)"}},{t:.3f});')
def out(sel, t): A(f'tl.fromTo("{sel}",{{opacity:1}},{{opacity:0,duration:0.15,ease:"power2.in",immediateRender:false}},{t-0.15:.3f});')
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
SKIP = {"Bye."}
# ---------- legendas ----------
cid = 0
for sg in P["segs"]:
    ws = [w for w in sg["words"] if w[2] not in SKIP]
    if not ws: continue
    groups, cur = [], []
    for i, w in enumerate(ws):
        if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.5): groups.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.,?!…]$", w[2]): groups.append(cur); cur = []
    if cur: groups.append(cur)
    segend = sg["start"] + sg["dur"]
    for gi, g in enumerate(groups):
        s = g[0][0]; nxt = groups[gi+1][0][0] if gi + 1 < len(groups) else segend
        e = min(nxt, g[-1][1] + 0.6, segend); e = max(e, s + 0.35)
        if e > segend: e = segend
        cid += 1
        spans = "".join(f'<span id="w{cid}_{j}" class="w">{w[2].rstrip(",.")}</span> ' for j, w in enumerate(g))
        el(f'<div id="c{cid}" data-cap="1" §>{spans.strip()}</div>', s, e - s)
        A(f'tl.fromTo("#c{cid}",{{opacity:0,y:18,scale:0.92}},{{opacity:1,y:0,scale:1,duration:0.16,ease:"power3.out"}},{s:.3f});')
        for j, w in enumerate(g):
            A(f'tl.set("#w{cid}_{j}",{{color:"{OR}"}},{w[0]:.3f});')
            if j < len(g) - 1: A(f'tl.set("#w{cid}_{j}",{{color:"{WH}"}},{g[j+1][0]:.3f});')
# ---------- informações da promoção (no peito, longe do rosto) ----------
IX={sg.get("clip")+sg["part"]:i for i,sg in enumerate(P["segs"])}
def wt(seg_i, word, nth=0):
    hits = [w for w in P["segs"][seg_i]["words"] if w[2].startswith(word)]
    return hits[nth][0]
PILL = "position:absolute;left:140px;width:800px;text-align:center;font-family:Anton;line-height:1;padding:22px 0 18px;border-radius:24px;opacity:0;box-shadow:0 10px 40px rgba(0,0,0,.45)"
if "8632m" in IX:
    s4 = P["segs"][IX["8632m"]]; e4 = s4["start"] + s4["dur"]
    t1 = wt(IX["8632m"], "compra"); t2 = wt(IX["8632m"], "ganha"); t3 = wt(IX["8632m"], "R$138")
    el(f'<div id="i1" § style="{PILL};top:1110px;background:{OR};color:{WH};font-size:84px">COMPRE 6 MESES</div>', t1, e4 - t1)
    pop("#i1", t1)
    el(f'<div id="i2" § style="{PILL};top:1240px;left:240px;width:600px;background:{WH};color:{BK};font-size:84px">GANHE +6</div>', t2, e4 - t2)
    pop("#i2", t2)
    A(f'tl.to(["#i1","#i2"],{{y:-150,scale:0.82,duration:0.3,ease:"power3.inOut"}},{t3-0.05:.3f});')
    el(f'<div id="i3" § style="{PILL};top:1215px;left:190px;width:700px;background:{BK};color:{WH};font-size:70px;border:4px solid {OR}">1 + 5x DE R$138<div style="font-family:Montserrat;font-weight:700;font-size:34px;margin-top:10px;color:#ddd">no cartão de crédito</div></div>', t3, e4 - t3)
    pop("#i3", t3 + 0.05)
    for s_ in ("#i1", "#i2", "#i3"): out(s_, e4)
    s6 = P["segs"][IX["8633m"]]; e6 = s6["start"] + s6["dur"]; tp = wt(IX["8633m"], "plano")
    el(f'<div id="i4" § style="{PILL};top:1150px;left:190px;width:700px;background:{OR};color:{WH};font-size:66px">PLANO ANUAL<div style="font-family:Montserrat;font-weight:800;font-size:34px;margin-top:10px">garanta na recepção do CT FIRE</div></div>', tp, e6 - tp)
    pop("#i4", tp); out("#i4", e6)
# ---------- cartela "erros de gravação" ----------
if "cardt" in IX:
    c7 = P["segs"][IX["cardt"]]; a7 = c7["start"]; d7 = c7["dur"]
    el(f'<div id="e1" § style="position:absolute;left:0;top:800px;width:1080px;text-align:center;font-family:Anton;font-size:150px;line-height:1.02;color:{WH};opacity:0">ERROS DE<br><span style="color:{OR}">GRAVAÇÃO</span></div>', a7, d7)
    A(f'tl.fromTo("#e1",{{opacity:0,scale:1.6,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"power4.out"}},{a7+0.05:.3f});')
    A(f'tl.to("#e1",{{scale:1.06,duration:{d7-0.4:.2f},ease:"none"}},{a7+0.35:.3f});')
    out("#e1", a7 + d7)
# ---------- final ----------
c15 = P["segs"][IX["carde"]]; a = c15["start"]; d = c15["dur"]
el(f'<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:340px;top:560px;width:400px;height:auto;opacity:0"/>', a, d)
A(f'tl.fromTo("#lg",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.45,ease:"expo.out"}},{a+0.05:.3f});')
el(f'<div id="f1" § style="position:absolute;left:0;top:1060px;width:1080px;text-align:center;font-family:Anton;font-size:118px;line-height:1;color:{WH};opacity:0">COMPRE 6 <span style="color:{OR}">GANHE +6</span></div>', a, d)
pop("#f1", a + 0.3)
el(f'<div id="f2" § style="position:absolute;left:0;top:1220px;width:1080px;text-align:center;font-family:Montserrat;font-weight:700;font-size:44px;color:#ddd;opacity:0">garanta seu plano anual na recepção</div>', a, d)
pop("#f2", a + 0.5, 20)
el(f'<div id="f3" § style="position:absolute;left:0;top:1320px;width:1080px;text-align:center;font-family:Montserrat;font-weight:800;font-size:42px;letter-spacing:2px;color:{OR};opacity:0">@ctfire_</div>', a, d)
pop("#f3", a + 0.65, 16)
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>CT FIRE · 6 mais 6</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
[data-cap]{{position:absolute;left:110px;width:860px;top:1420px;text-align:center;font-family:Montserrat;font-weight:800;font-size:66px;line-height:1.12;color:{WH};opacity:0;
 -webkit-text-stroke:10px #0b0b0b;paint-order:stroke fill;text-shadow:0 6px 22px rgba(0,0,0,.55)}}
.w{{color:{WH}}}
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
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("index ok", cid, "legendas", len(js))
