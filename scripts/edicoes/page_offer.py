import sys, os
PROJ = os.path.abspath(sys.argv[1]); DUR = 15.0; OR = "#FF5A00"; BK = "#0B0B0B"; WH = "#FFFFFF"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s}" data-duration="{d}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
def rise(sel, t, dy=70, dur=0.4):
    A(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},clipPath:"inset(100% 0% 0% 0%)",filter:"blur(8px)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",filter:"blur(0px)",duration:{dur},ease:"expo.out"}},{t:.3f});')
def out(sel, t, dur=0.18):
    A(f'tl.fromTo("{sel}",{{opacity:1}},{{opacity:0,duration:{dur},ease:"power2.in",immediateRender:false}},{t-dur:.3f});')
def shake(sel, t, a=16):
    for k, (x, y) in enumerate([(a, -a*.6), (-a*.8, a*.5), (a*.5, a*.3), (-a*.3, -a*.2), (0, 0)]):
        A(f'tl.set("{sel}",{{x:{x:.0f},y:{y:.0f}}},{t+k*0.035:.3f});')
TXT = "position:absolute;left:0;width:1080px;text-align:center;line-height:1;opacity:0;white-space:nowrap;padding:.24em 0 .16em 0;margin-top:-.24em"
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
el(f'<div id="dim" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.15) 40%,rgba(0,0,0,.7) 75%,rgba(0,0,0,.85));opacity:0"></div>', 3.1, 8.0)
A('tl.fromTo("#dim",{opacity:0},{opacity:1,duration:0.2,ease:"none"},3.12);')
# brilho laranja de fundo no gancho e no final
el(f'<div id="glow" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 45%,rgba(255,90,0,.35),rgba(255,90,0,.08) 35%,rgba(0,0,0,0) 60%);opacity:0"></div>', 0, DUR)
A('tl.fromTo("#glow",{opacity:0},{opacity:1,duration:0.6,ease:"power2.out"},0.1);')
A('tl.fromTo("#glow",{opacity:1},{opacity:0,duration:0.15,ease:"none",immediateRender:false},3.0);')
A('tl.fromTo("#glow",{opacity:0},{opacity:1,duration:0.6,ease:"power2.out",immediateRender:false},11.1);')
# ---------- 0-3: E SE 6 MESES VIRASSEM 12?
el(f'<div id="n6" § style="{TXT};top:560px;font-family:Anton;font-size:620px;color:{WH};text-shadow:0 0 50px rgba(255,90,0,.5)">6</div>', 0, 3.1)
A('tl.fromTo("#n6",{opacity:0,scale:0.35,filter:"blur(10px)"},{opacity:1,scale:1.0,filter:"blur(0px)",duration:0.6,ease:"expo.out"},0.24);')
A('tl.fromTo("#n6",{scale:1.0},{scale:1.18,duration:1.0,ease:"none",immediateRender:false},0.84);')
A('tl.fromTo("#n6",{opacity:1,scale:1.18,filter:"blur(0px)"},{opacity:0,scale:1.6,filter:"blur(24px)",duration:0.16,ease:"power2.in",immediateRender:false},1.70);')
el(f'<div id="n12" § style="{TXT};top:560px;font-family:Anton;font-size:620px;color:{OR};letter-spacing:-12px;text-shadow:0 0 70px rgba(255,90,0,.65)">12</div>', 0, 3.1)
A('tl.fromTo("#n12",{opacity:0,scale:0.6,filter:"blur(24px)"},{opacity:1,scale:1.0,filter:"blur(0px)",duration:0.35,ease:"back.out(2.2)"},1.82);')
shake("#n12", 1.86)
q = ["E", "SE", "6", "MESES", "VIRASSEM", "12?"]; qt = [0.24, 0.54, 0.86, 1.19, 1.52, 1.82]
sp = "".join(f'<span id="q{i}" class="ch" style="{"color:"+OR if w in ("6","12?") else ""};margin-left:{0 if i==0 else 18}px">{w}</span>' for i, w in enumerate(q))
el(f'<div id="qq" § style="{TXT};opacity:1;top:1340px;font-family:Anton;font-size:74px;color:{WH}">{sp}</div>', 0, 3.1)
for i, t in enumerate(qt): A(f'tl.fromTo("#q{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.3,ease:"back.out(2)"}},{t:.3f});')
out("#n12", 3.1); out("#qq", 3.1)
# ---------- 3-7: COMPRE 6 MESES / GANHE +6 MESES
el(f'<div id="c1" § style="{TXT};top:1060px;font-family:Montserrat;font-weight:800;font-size:64px;letter-spacing:10px;color:{WH}">COMPRE</div>', 3.1, 3.83)
el(f'<div id="c2" § style="{TXT};top:1140px;font-family:Anton;font-size:190px;color:{WH}">6 MESES</div>', 3.1, 3.83)
rise("#c1", 3.12); rise("#c2", 3.42)
el(f'<div id="g1" § style="{TXT};top:1370px;font-family:Montserrat;font-weight:800;font-size:64px;letter-spacing:10px;color:{WH}">GANHE</div>', 3.1, 3.83)
el(f'<div id="g2" § style="{TXT};top:1450px;font-family:Anton;font-size:190px;color:{OR};text-shadow:0 0 50px rgba(255,90,0,.55)">+6 MESES</div>', 3.1, 3.83)
rise("#g1", 4.37)
A('tl.fromTo("#g2",{opacity:0,scale:2.4,filter:"blur(20px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"power4.in"},4.42);')
shake("#g2", 4.72, 18); shake("#plate", 4.72, 14)
for s_ in ("#c1", "#c2", "#g1", "#g2"): out(s_, 6.93)
# ---------- 7-11: UM ANO INTEIRO / PRA CUIDAR DE VOCÊ.
words1 = [("UM", 6.95, WH), ("ANO", 7.25, OR), ("INTEIRO", 7.58, OR)]
words2 = [("PRA", 8.53, WH), ("CUIDAR", 8.85, WH), ("DE", 9.16, WH), ("VOCÊ.", 9.48, OR)]
for line, (ws, top, fs) in enumerate([(words1, 1240, 140), (words2, 1410, 112)]):
    sp = "".join(f'<span id="w{line}{i}" class="ch" style="color:{c};margin-left:{0 if i==0 else 22}px">{w}</span>' for i, (w, t, c) in enumerate(ws))
    el(f'<div id="wl{line}" § style="{TXT};opacity:1;top:{top}px;font-family:Anton;font-size:{fs}px;text-shadow:0 8px 30px rgba(0,0,0,.6)">{sp}</div>', 6.9, 4.2)
    for i, (w, t, c) in enumerate(ws):
        A(f'tl.fromTo("#w{line}{i}",{{opacity:0,y:-80,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.28,ease:"power4.in"}},{t-0.25:.3f});')
    out(f"#wl{line}", 11.08)
el(f'<div id="badge" § style="position:absolute;left:390px;top:1060px;width:300px;height:96px;border-radius:48px;background:{OR};color:#fff;font-family:Anton;font-size:64px;line-height:96px;text-align:center;opacity:0">12 MESES</div>', 6.9, 4.2)
A('tl.fromTo("#badge",{opacity:0,y:30},{opacity:1,y:0,duration:0.35,ease:"back.out(2.6)"},9.8);')
out("#badge", 11.08)
# ---------- 11-15: chamada
el('<img id="logo" § src="assets/logo.png" alt="" style="position:absolute;left:340px;top:380px;width:400px;height:auto;opacity:0"/>', 11.08, 3.92)
A('tl.fromTo("#logo",{opacity:0,y:40,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.5,ease:"expo.out"},11.15);')
el(f'<div id="v1" § style="{TXT};top:800px;font-family:Anton;font-size:150px;color:{WH}">VEM PRO</div>', 11.08, 3.92)
el(f'<div id="v2" § style="{TXT};top:950px;font-family:Anton;font-size:210px;color:{OR};text-shadow:0 0 60px rgba(255,90,0,.6)">CT FIRE</div>', 11.08, 3.92)
rise("#v1", 11.4); rise("#v2", 11.73, 90)
shake("#v2", 12.03, 12)
el(f'<div id="v3" § style="position:absolute;left:170px;top:1260px;width:740px;height:110px;border-radius:55px;border:4px solid {OR};background:rgba(255,90,0,.12);color:#fff;font-family:Montserrat;font-weight:800;font-size:40px;line-height:110px;text-align:center;opacity:0">Garanta seu plano na recepção.</div>', 11.08, 3.92)
A('tl.fromTo("#v3",{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:"back.out(2)"},12.36);')
el(f'<div id="v4" § style="{TXT};top:1420px;font-family:Montserrat;font-weight:700;font-size:40px;letter-spacing:4px;color:#bbb">compre 6 meses <span style="color:{OR}">+</span> ganhe 6</div>', 11.08, 3.92)
A('tl.fromTo("#v4",{opacity:0,y:16},{opacity:1,y:0,duration:0.35,ease:"power3.out"},12.68);')
# flashes nas batidas fortes
el('<div id="flash" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0"></div>', 0, DUR)
for k, (t, a) in enumerate([(1.82, .5), (3.117, .35), (4.72, .6), (6.925, .35), (11.081, .5), (12.03, .3)]):
    A(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:{a},duration:0.03,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t:.3f});')
    A(f'tl.fromTo("#flash",{{opacity:{a}}},{{opacity:0,duration:0.2,ease:"power2.out",immediateRender:false}},{t+0.03:.3f});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>CT FIRE · 6 + 6 meses</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
.ch{{display:inline-block;opacity:0}}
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
