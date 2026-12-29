import sys, os
PROJ = os.path.abspath(sys.argv[1]); DUR = 15.0
NV, CY, YE, GR, WH = "#13235A", "#0AA3DE", "#FDD32A", "#2FB04A", "#FFFFFF"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1
    els.append(h.replace("§", f'class="clip" data-start="{s}" data-duration="{d}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
SC = [(0, 3.3), (3.3, 3.3), (6.6, 3.0), (9.6, 3.0), (12.6, 2.4)]
def shake(sel, t, amp=14):
    seq = [(amp, -amp*.6), (-amp*.8, amp*.5), (amp*.5, amp*.3), (-amp*.3, -amp*.2), (0, 0)]
    for k, (x, y) in enumerate(seq): A(f'tl.set("{sel}",{{x:{x:.0f},y:{y:.0f}}},{t + k*0.035:.3f});')
def words_big(id_, parts, top, fs, s, d, t0, stroke=True, ls=0):
    # eco em contorno (atrás) + palavra cheia; letra por letra
    letters = [(ch, c) for w, c in parts for ch in w]
    if stroke:
        sp = "".join(f'<span class="ch" id="{id_}o{i}">{ch}</span>' for i, (ch, c) in enumerate(letters))
        el(f'<div id="{id_}o" data-layout-ignore § style="position:absolute;left:0;width:1080px;top:{top+14}px;text-align:center;font-family:Anton;font-size:{fs}px;line-height:1;letter-spacing:{ls}px;white-space:nowrap;color:transparent;-webkit-text-stroke:4px {NV};padding:.24em 0 .16em 0;margin-top:-.24em;opacity:.85">{sp}</div>', s, d)
    sp = "".join(f'<span class="ch" id="{id_}{i}" style="color:{c}">{ch}</span>' for i, (ch, c) in enumerate(letters))
    el(f'<div id="{id_}" data-layout-ignore § style="position:absolute;left:0;width:1080px;top:{top}px;text-align:center;font-family:Anton;font-size:{fs}px;line-height:1;letter-spacing:{ls}px;white-space:nowrap;padding:.24em 0 .16em 0;margin-top:-.24em;-webkit-text-stroke:5px {NV};paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.45)">{sp}</div>', s, d)
    for i in range(len(letters)):
        t = t0 + i*0.05
        A(f'tl.fromTo("#{id_}{i}",{{opacity:0,y:-160,filter:"blur(12px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.32,ease:"power4.in"}},{t:.3f});')
        if stroke: A(f'tl.fromTo("#{id_}o{i}",{{opacity:0,x:-14,y:-10}},{{opacity:1,x:14,y:10,duration:0.4,ease:"expo.out"}},{t+0.3:.3f});')
    return t0 + (len(letters)-1)*0.05 + 0.32
def marker(id_, txt, top, fs, color, s, d, t_in, rot=-4, bar=None):
    if bar is None:
        w = int(len(txt)*fs*0.62) + 60; bar = ((1080-w)//2, w, NV)
    if bar:
        el(f'<div id="{id_}b" § style="position:absolute;left:{bar[0]}px;top:{top+fs*0.08:.0f}px;width:{bar[1]}px;height:{fs*1.12:.0f}px;background:{bar[2]};border-radius:{fs*0.3:.0f}px;rotate:{rot}deg;opacity:0"></div>', s, d)
        A(f'tl.fromTo("#{id_}b",{{opacity:1,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"power3.out"}},{t_in:.2f});')
    el(f'<div id="{id_}" § style="position:absolute;left:0;width:1080px;top:{top}px;text-align:center;font-family:Marker;font-size:{fs}px;line-height:1.25;color:{color};rotate:{rot}deg;opacity:0;text-shadow:0 4px 16px rgba(0,0,0,.45)">{txt}</div>', s, d)
    A(f'tl.fromTo("#{id_}",{{opacity:0,y:30,filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.4,ease:"back.out(2)"}},{t_in+0.08:.2f});')
# ---------- cenas com foto (fundo, texto atrás, recorte)
for i, f in enumerate(["f1", "f2", "f3", "f4"]):
    s, d = SC[i]
    el(f'<img id="bg{i}" § src="assets/{f}.png" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1920px"/>', s, d)
    A(f'tl.fromTo("#bg{i}",{{scale:1.02}},{{scale:1.10,duration:{d},ease:"none"}},{s});')
    el(f'<div id="tint{i}" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(19,35,90,.35),rgba(19,35,90,0) 35%,rgba(19,35,90,0) 55%,rgba(19,35,90,.55));opacity:1"></div>', s, d)
# cena 1
t_end = words_big("cap", [("CAPO", CY), ("EIRA", YE)], 1060, 250, 0, 3.3, 0.45)
# cena 4 (atrás do mestre)
words_big("vv", [("VAV", YE), ("Á", CY)], 150, 420, 9.6, 3.0, 9.8, ls=6)
# recortes
for i, f in enumerate(["f1", "f2", "f3", "f4"]):
    s, d = SC[i]
    el(f'<img id="ct{i}" § src="assets/{f}_cut.png" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1920px"/>', s, d)
    A(f'tl.fromTo("#ct{i}",{{scale:1.02}},{{scale:1.10,duration:{d},ease:"none"}},{s});')
marker("m1", "bora pra roda?", 930, 74, WH, 0, 3.3, 0.15)
shake("#bg0", t_end); shake("#ct0", t_end); shake("#cap", t_end, 8)
marker("m1c", "aulas de capoeira", 1350, 50, YE, 0, 3.3, 1.2, rot=-2)
# cena 2: dias como cordas
marker("m2", "toda", 1040, 64, WH, 3.3, 3.3, 3.55)
rows = [("SEGUNDA", YE, NV), ("QUARTA", CY, WH), ("SEXTA", GR, WH)]
for k, (dn, bc, tc) in enumerate(rows):
    t = 3.8 + k*0.45; top = 1150 + k*130
    el(f'<div id="rb{k}" § style="position:absolute;left:180px;top:{top}px;width:720px;height:104px;border-radius:52px;background:{bc};opacity:0;box-shadow:0 10px 30px rgba(0,0,0,.35)"></div>', 3.3, 3.3)
    el(f'<div id="rt{k}" § style="position:absolute;left:250px;top:{top+4}px;font-family:Anton;font-size:80px;line-height:1.2;color:{tc};letter-spacing:3px;opacity:0">{dn}</div>', 3.3, 3.3)
    el(f'<div id="rc{k}" § style="position:absolute;left:800px;top:{top+12}px;width:80px;height:80px;border-radius:40px;background:{NV};color:{YE};font-family:Montserrat;font-weight:900;font-size:56px;line-height:80px;text-align:center;opacity:0">✓</div>', 3.3, 3.3)
    A(f'tl.fromTo("#rb{k}",{{opacity:1,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.4,ease:"power3.out"}},{t:.2f});')
    A(f'tl.fromTo("#rt{k}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:0.35,ease:"expo.out"}},{t+0.12:.2f});')
    A(f'tl.fromTo("#rc{k}",{{opacity:0,y:-40,rotation:-90}},{{opacity:1,y:0,rotation:0,duration:0.4,ease:"back.out(3)"}},{t+0.3:.2f});')
# cena 3: às 19H com eco
marker("m3", "às", 1000, 80, WH, 6.6, 3.0, 6.75)
nums = ["​00", "​04", "​08", "12", "16", "19"]
for j, (col, dx, dy, op) in enumerate([(CY, -18, -12, 1), (YE, 18, 12, 1), (WH, 0, 0, 1)]):
    sp = "".join(f'<span id="n{j}_{q}" class="nn">{n}H</span>' for q, n in enumerate(nums))
    style = (f"color:transparent;-webkit-text-stroke:5px {col}" if j < 2 else f"color:{WH};-webkit-text-stroke:6px {NV};paint-order:stroke fill;text-shadow:0 12px 40px rgba(0,0,0,.45)")
    el(f'<div id="h{j}" § style="position:absolute;left:0;width:1080px;height:420px;top:1090px;font-family:Anton;font-size:360px;line-height:1;opacity:0;{style}">{sp}</div>', 6.6, 3.0)
    A(f'tl.fromTo("#h{j}",{{opacity:0,x:0,y:60}},{{opacity:{op},x:{dx},y:{dy},duration:0.55,ease:"expo.out"}},{6.95 + j*0.06:.2f});')
    for q in range(len(nums)):
        t = 6.95 + q*0.07
        A(f'tl.set("#n{j}_{q}",{{opacity:1}},{t:.2f});')
        if q < len(nums)-1: A(f'tl.set("#n{j}_{q}",{{opacity:0}},{t+0.07:.2f});')
shake("#bg2", 7.4, 10); shake("#ct2", 7.4, 10)
# cena 4: textos na frente
marker("m4", "com o", 70, 64, WH, 9.6, 3.0, 9.7, rot=-3)
el(f'<div id="mv" § style="position:absolute;left:0;width:1080px;top:1440px;text-align:center;opacity:0"><span style="display:inline-block;background:{NV};color:{WH};font-family:Montserrat;font-weight:900;font-size:60px;letter-spacing:10px;padding:10px 22px 14px 32px;border-radius:14px;border-bottom:8px solid {YE}">MESTRE VAVÁ</span></div>', 9.6, 3.0)
A('tl.fromTo("#mv",{opacity:0,y:40},{opacity:1,y:0,duration:0.45,ease:"expo.out"},10.4);')
el('<div id="sbadge" § style="position:absolute;left:770px;top:1150px;width:190px;height:250px;border-radius:22px;background:#fff;opacity:0;box-shadow:0 12px 30px rgba(0,0,0,.35)"><img src="assets/sementes.png" alt="" style="position:absolute;left:15px;top:14px;width:160px;height:auto"/></div>', 9.6, 3.0)
A('tl.fromTo("#sbadge",{opacity:0,y:40,rotation:12},{opacity:1,y:0,rotation:-6,duration:0.55,ease:"back.out(2.4)"},10.7);')
# ---------- fechamento claro
el(f'<div id="wbg" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#F6F7FB;opacity:0"></div>', 12.6, 2.4)
A('tl.fromTo("#wbg",{opacity:0},{opacity:1,duration:0.05,ease:"none"},12.62);')
for k, c in enumerate([YE, CY, GR]):   # cordas decorativas no fundo
    el(f'<div id="ec{k}" § style="position:absolute;left:-100px;top:{1560+k*44}px;width:1300px;height:26px;border-radius:13px;background:{c};rotate:-8deg;opacity:0"></div>', 12.6, 2.4)
    A(f'tl.fromTo("#ec{k}",{{opacity:1,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.5,ease:"power3.out"}},{12.75+k*0.08:.2f});')
el('<img id="elogo" § src="assets/inga.png" alt="" style="position:absolute;left:160px;top:300px;width:760px;height:auto;opacity:0"/>', 12.6, 2.4)
A('tl.fromTo("#elogo",{opacity:0,y:40,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.55,ease:"expo.out"},12.75);')
el(f'<div id="et" § style="position:absolute;left:0;width:1080px;top:740px;text-align:center;font-family:Anton;font-size:120px;line-height:1;color:{NV};padding:.24em 0 .16em 0;margin-top:-.24em;opacity:0">AULAS DE <span style="color:{CY}">CAPOEIRA</span></div>', 12.6, 2.4)
A('tl.fromTo("#et",{opacity:0,y:50,clipPath:"inset(100% 0% 0% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.45,ease:"expo.out"},12.95);')
for k, (d_, c, tc) in enumerate([("SEG", YE, NV), ("QUA", CY, WH), ("SEX", GR, WH), ("19H", NV, YE)]):
    el(f'<div id="chip{k}" § style="position:absolute;left:{150+k*200}px;top:930px;width:180px;height:96px;border-radius:48px;background:{c};color:{tc};font-family:Anton;font-size:60px;line-height:96px;text-align:center;opacity:0">{d_}</div>', 12.6, 2.4)
    A(f'tl.fromTo("#chip{k}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.35,ease:"back.out(2.5)"}},{13.15+k*0.08:.2f});')
el('<img id="esem" § src="assets/sementes.png" alt="" style="position:absolute;left:433px;top:1100px;width:213px;height:300px;opacity:0"/>', 12.6, 2.4)
A('tl.fromTo("#esem",{opacity:0,y:30},{opacity:1,y:0,duration:0.45,ease:"expo.out"},13.3);')
# ---------- transição de cordas (3 faixas atravessando)
for k, c in enumerate([YE, CY, GR]):
    el(f'<div id="sw{k}" § style="position:absolute;left:-200px;top:{-300+k*0}px;width:1480px;height:2600px;opacity:0;pointer-events:none"><div style="position:absolute;left:{k*170}px;top:0;width:150px;height:2600px;background:{c};rotate:14deg"></div></div>', 0, DUR)
    for q, t in enumerate([3.3, 6.6, 9.6, 12.6]):
        A(f'tl.fromTo("#sw{k}",{{opacity:1,x:-1700}},{{opacity:1,x:1500,duration:0.42,ease:"power2.inOut",immediateRender:{"true" if q==0 else "false"}}},{t-0.21+k*0.03:.3f});')
el('<div id="flash" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0"></div>', 0, DUR)
for k, t in enumerate([t_end, 7.4]):
    A(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:0.35,duration:0.03,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t:.3f});')
    A(f'tl.fromTo("#flash",{{opacity:0.35}},{{opacity:0,duration:0.2,ease:"power2.out",immediateRender:false}},{t+0.03:.3f});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Ingá Capoeira · Mestre Vavá</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:Marker;src:url("assets/PermanentMarker-Regular.ttf") format("truetype");font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{NV}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{NV}}}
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
