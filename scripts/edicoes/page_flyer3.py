import json, os, re, sys, random
from PIL import ImageFont
PROJ = os.path.abspath(sys.argv[1]); P = json.load(open(sys.argv[2]))
DUR = P["dur"]; S = P["segs"]; OR = "#FF5A00"; WH = "#FFFFFF"; BK = "#0B0B0B"
FS = 215; LH = 245; GAP = 48; MAXW = 1500
FONT = ImageFont.truetype(os.path.join(PROJ, "assets/Anton-Regular.ttf"), FS)
random.seed(7)
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
def st(i): return S[i]["start"]
def en(i): return S[i]["start"] + S[i]["dur"]
def shake(sel, t, a=14):
    for k, (x, y) in enumerate([(a, -a*.6), (-a*.8, a*.5), (a*.5, a*.3), (0, 0)]): A(f'tl.set("{sel}",{{x:{x:.0f},y:{y:.0f}}},{t+k*0.035:.3f});')
EMPH = re.compile(r"^(6|12|5|R\$138|Doze|Seis|CT|FIRE|burro|matemática|desconfiar|promoção|ganha|compra|preguiça|bolso|finalmente|anual|recepção|gente|sim|lógico|apenas|vantagem|prejuízo|garanta|meses|treinar|crédito|parcelinha)", re.I)

# ---------- fundo: brasa laranja + grão ----------
el('<img id="tex" § src="assets/tex2.jpg" alt="" style="position:absolute;left:-60px;top:-110px;width:1200px;height:2140px"/>', 0, DUR)
A(f'tl.fromTo("#tex",{{scale:1,rotation:0}},{{scale:1.3,rotation:-8,duration:{DUR:.2f},ease:"none"}},0);')
el('<div id="tint" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 35%,rgba(255,150,60,.25),rgba(0,0,0,0) 55%,rgba(90,15,0,.35))"></div>', 0, DUR)
# faíscas subindo
for k in range(26):
    x = random.randint(40, 1040); y0 = random.randint(1300, 1950); t0 = random.uniform(0, DUR - 4); dd = random.uniform(2.5, 4.5); sz = random.randint(5, 11)
    el(f'<div id="sp{k}" data-layout-ignore § style="position:absolute;left:{x}px;top:{y0}px;width:{sz}px;height:{sz}px;border-radius:50%;background:#FFF3C4;box-shadow:0 0 14px 4px rgba(255,230,150,.9);opacity:0"></div>', t0, dd)
    A(f'tl.fromTo("#sp{k}",{{y:0,x:0}},{{y:-{random.randint(500,1100)},x:{random.randint(-120,120)},duration:{dd:.2f},ease:"none"}},{t0:.3f});')
    A(f'tl.fromTo("#sp{k}",{{opacity:0}},{{opacity:0.9,duration:0.3,ease:"none"}},{t0:.3f});')
    A(f'tl.to("#sp{k}",{{opacity:0,duration:0.6,ease:"none"}},{t0+dd-0.6:.3f});')

# ---------- pessoa de quem fala (embaixo, sem texto por cima) ----------
PEOPLE = [("w", 0), ("a", 1), ("w2", 2), ("a2", 3), ("w", 4), ("a", 5), ("both", 6)]
DIM = {"w": (979, 1773), "w2": (1080, 1612), "a": (931, 1564), "a2": (1080, 1805), "both": (1080, 1522)}
for k, (nm, si) in enumerate(PEOPLE):
    s = st(si); e = en(si) if si < 6 else DUR
    W0, H0 = DIM[nm]; wd = 800 if nm != "both" else 1000; ht = int(H0 * wd / W0)
    top = 1070 if nm != "both" else 900
    if si == 6:  # no convite a dupla fica embaixo também; sobe no cartaz final
        top = 1070
    id_ = f"p{k}"
    el(f'<img id="{id_}" § src="assets/{nm}_bw.png" alt="" style="filter:drop-shadow(0 0 0 #000) drop-shadow(0 20px 40px rgba(0,0,0,.45));position:absolute;left:{(1080-wd)//2}px;top:{top}px;width:{wd}px;height:{ht}px;opacity:0;transform-origin:50% 0%"/>', s, e - s)
    A(f'tl.fromTo("#{id_}",{{opacity:0,y:300}},{{opacity:1,y:0,duration:0.35,ease:"expo.out"}},{s:.3f});')
    if si == 6:
        A(f'tl.to("#{id_}",{{y:-170,duration:0.5,ease:"power3.inOut"}},{st(7):.3f});')
    else:
        A(f'tl.to("#{id_}",{{scale:1.05,duration:{max(e-s-0.4,0.3):.2f},ease:"none"}},{s+0.35:.3f});')
        A(f'tl.fromTo("#{id_}",{{opacity:1}},{{opacity:0,duration:0.1,ease:"none",immediateRender:false}},{e-0.1:.3f});')
el('<div id="fade" § style="position:absolute;left:0;top:1640px;width:1080px;height:280px;background:linear-gradient(180deg,rgba(120,20,0,0),rgba(120,20,0,.55))"></div>', 0, DUR)

# ---------- letra correndo (janela de cima) ----------
WIN_T, WIN_H = 110, 930; CX, CY = 540, WIN_H / 2 + 40
for si in range(7):
    ws = S[si]["words"]; s0 = st(si); e0 = en(si)
    # monta a página: palavras em linhas
    items = []; x = 0; line = 0
    for w in ws:
        txt = w[2].rstrip(",.").upper()
        wl = FONT.getlength(txt)
        if x > 0 and (x + wl > MAXW): line += 1; x = 0
        items.append({"t": w[0], "txt": txt, "x": x, "y": line * LH, "w": wl, "emph": bool(EMPH.match(w[2]))})
        x += wl + GAP
    rot = random.choice([-4, -3, 3, 4])
    pg = f"pg{si}"
    words_html = []
    for j, it in enumerate(items):
        col = BK if it["emph"] else WH
        glow = "text-shadow:0 0 0 rgba(0,0,0,0);" if it["emph"] else "text-shadow:0 7px 0 rgba(0,0,0,.85),0 14px 30px rgba(0,0,0,.35);"
        words_html.append(f'<div id="{pg}w{j}" style="position:absolute;left:{it["x"]:.0f}px;top:{it["y"]}px;font-family:Anton;font-size:{FS}px;line-height:1.1;white-space:nowrap;color:{col};{glow}opacity:.13">{it["txt"]}</div>')
        if it["emph"]:
            words_html.append(f'<div id="{pg}u{j}" style="position:absolute;left:{it["x"]:.0f}px;top:{it["y"]+226}px;width:{it["w"]:.0f}px;height:16px;border-radius:8px;background:#fff;box-shadow:0 5px 0 rgba(0,0,0,.85);transform-origin:0 50%;opacity:0"></div>')
    el(f'<div id="win{si}" § style="position:absolute;left:0;top:{WIN_T}px;width:1080px;height:{WIN_H}px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 14%,#000 82%,transparent 100%);mask-image:linear-gradient(180deg,transparent 0,#000 14%,#000 82%,transparent 100%)"><div id="{pg}" style="position:absolute;left:0;top:0;width:10px;height:10px;transform-origin:0 0">{"".join(words_html)}</div></div>', s0, e0 - s0)
    import math
    def cam(it, r=rot):
        cx, cy = it["x"] + it["w"] / 2, it["y"] + LH / 2; a_ = math.radians(r)
        return CX - (cx*math.cos(a_) - cy*math.sin(a_)), CY - (cx*math.sin(a_) + cy*math.cos(a_))
    x0, y0 = cam(items[0])
    A(f'tl.fromTo("#{pg}",{{x:{x0+500:.0f},y:{y0+200:.0f},rotation:{rot*3},scale:1.6,filter:"blur(14px)"}},{{x:{x0:.0f},y:{y0:.0f},rotation:{rot},scale:1,filter:"blur(0px)",duration:0.3,ease:"expo.out"}},{max(s0, items[0]["t"]-0.3):.3f});')
    busy = max(s0, items[0]["t"]-0.3) + 0.3
    for j, it in enumerate(items):
        t = it["t"]
        if j > 0:
            prev = items[j-1]; d = min(0.3, max(0.1, t - prev["t"]))
            xx, yy = cam(it); jump = it["y"] != prev["y"]
            ms = max(t - d*0.7, busy + 0.005); d = max(0.06, min(d, t + 0.12 - ms)); busy = ms + d
            A(f'tl.to("#{pg}",{{x:{xx:.0f},y:{yy:.0f},duration:{d:.3f},ease:"power3.inOut"}},{ms:.3f});')
            if jump and d >= 0.1:
                A(f'tl.fromTo("#{pg}",{{filter:"blur(0px)"}},{{filter:"blur(7px)",duration:{d/2:.3f},ease:"none",immediateRender:false}},{ms:.3f});')
                A(f'tl.to("#{pg}",{{filter:"blur(0px)",duration:{d/2-0.004:.3f},ease:"none"}},{ms+d/2+0.002:.3f});')
        A(f'tl.fromTo("#{pg}w{j}",{{opacity:.13,scale:1.25}},{{opacity:1,scale:1,duration:0.16,ease:"power3.out",immediateRender:false}},{t:.3f});')
        if j + 1 < len(items) and items[j+1]["y"] != it["y"]:
            pass
        if it["emph"]:
            A(f'tl.fromTo("#{pg}u{j}",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:0.22,ease:"expo.out"}},{t+0.05:.3f});')
    # saída em giro
    A(f'tl.to("#{pg}",{{scale:2.2,rotation:{rot*4},opacity:0,filter:"blur(12px)",duration:0.15,ease:"power3.in"}},{max(e0-0.16,busy+0.005):.3f});')

# ---------- etiqueta de quem fala (fita laranja) ----------
NAMES = [(0, "WAGNER"), (1, "ARNALDO"), (2, "WAGNER"), (3, "ARNALDO"), (4, "WAGNER"), (5, "ARNALDO")]
for k, (si, nm) in enumerate(NAMES):
    s = st(si) + 0.15; e = en(si)
    el(f'<div id="nm{k}" § style="position:absolute;left:60px;top:1745px;padding:12px 30px 8px;background:{BK};color:{WH};font-family:Anton;font-size:54px;line-height:1;letter-spacing:4px;opacity:0;transform:rotate(-3deg);box-shadow:0 8px 24px rgba(0,0,0,.4)">{nm}</div>', s, e - s)
    A(f'tl.fromTo("#nm{k}",{{opacity:0,x:-260}},{{opacity:1,x:0,duration:0.3,ease:"back.out(2)"}},{s:.3f});')
    A(f'tl.fromTo("#nm{k}",{{opacity:1}},{{opacity:0,duration:0.1,immediateRender:false}},{e-0.1:.3f});')
el(f'<div id="tag" § style="position:absolute;right:60px;top:1760px;font-family:\'Permanent Marker\';font-size:46px;color:{WH};opacity:0;text-shadow:0 4px 0 rgba(0,0,0,.85)">#compre6ganhe6</div>', 0.3, st(7) - 0.3)
A('tl.fromTo("#tag",{opacity:0},{opacity:0.9,duration:0.4},0.3);')
A(f'tl.to("#tag",{{opacity:0,duration:0.15}},{st(7)-0.15:.3f});')

# ---------- cartaz final ----------
a = st(7); d = DUR - a
el(f'<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:400px;top:120px;width:280px;height:auto;opacity:0;filter:brightness(0) invert(1) drop-shadow(0 6px 0 rgba(0,0,0,.8))"/>', a, d)
A(f'tl.fromTo("#lg",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.35,ease:"expo.out"}},{a+0.1:.3f});')
el(f'<div id="k1" § style="position:absolute;left:0;width:1080px;top:310px;text-align:center;font-family:Anton;font-size:200px;line-height:1;color:{WH};opacity:0;text-shadow:0 9px 0 rgba(0,0,0,.85)">COMPRE 6</div>', a, d)
A(f'tl.fromTo("#k1",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.22,ease:"power4.in"}},{a+0.2:.3f});')
shake("#k1", a + 0.42, 14)
el(f'<div id="k2" § style="position:absolute;left:0;width:1080px;top:510px;text-align:center;font-family:\'Permanent Marker\';font-size:140px;line-height:1.1;color:{BK};opacity:0">ganhe +6</div>', a, d)
A(f'tl.fromTo("#k2",{{opacity:0,scale:0.4,rotation:-20}},{{opacity:1,scale:1,rotation:-6,duration:0.35,ease:"back.out(2.2)"}},{a+0.5:.3f});')
el(f'<div id="k3" § style="position:absolute;left:140px;width:800px;top:1600px;padding:18px 0 14px;text-align:center;background:{BK};color:{WH};font-family:Anton;font-size:62px;line-height:1;border-radius:18px;opacity:0;box-shadow:0 10px 30px rgba(0,0,0,.4)">PLANO ANUAL · 1 + 5x R$138</div>', a, d)
A(f'tl.fromTo("#k3",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.3,ease:"back.out(2)"}},{a+0.8:.3f});')
el(f'<div id="k4" § style="position:absolute;left:0;width:1080px;top:1720px;text-align:center;font-family:Montserrat;font-weight:800;font-size:40px;color:{WH};opacity:0;text-shadow:0 4px 0 #000">garanta na recepção · <span style="color:{WH}">@ctfire_</span></div>', a, d)
A(f'tl.fromTo("#k4",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{a+1.0:.3f});')

# ---------- flashes e grão ----------
el('<div id="fl" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#FFE6D2;opacity:0"></div>', 0, DUR)
for k, t in enumerate([st(i) for i in range(1, 8)]):
    A(f'tl.fromTo("#fl",{{opacity:0}},{{opacity:0.85,duration:0.03,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t-0.03:.3f});')
    A(f'tl.fromTo("#fl",{{opacity:0.85}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t:.3f});')
el('<div id="grain" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:.10;background-image:url(assets/grain.png);mix-blend-mode:overlay"></div>', 0, DUR)
for k in range(int(DUR * 12)):
    A(f'tl.set("#grain",{{backgroundPosition:"{(k*137)%400}px {(k*271)%400}px"}},{k/12:.3f});')

page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>CT FIRE · 6 mais 6 · letra correndo</title>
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
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("ok", len(js))
