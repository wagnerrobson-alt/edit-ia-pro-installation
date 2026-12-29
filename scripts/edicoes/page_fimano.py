import sys
OUT = sys.argv[1]
DUR = 24.0; OR = "#FF5A00"; WH = "#FFFFFF"
T = [0, 3.4, 12.15, 15.85, 19.75, 24.0]
els = []; js = []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
A = js.append
def up(sel, t, dy=50, d=0.45): A(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},clipPath:"inset(0% 0% 100% 0%)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:{d},ease:"expo.out"}},{t:.3f});')
def pop(sel, t): A(f'tl.fromTo("{sel}",{{opacity:0,scale:1.6,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.35,ease:"power4.out"}},{t:.3f});')
def out(sel, t): A(f'tl.to("{sel}",{{opacity:0,y:-30,duration:0.25,ease:"power2.in"}},{t-0.25:.3f});')
PAD = "padding:.2em 0 .12em;margin-top:-.2em"
TX = "position:absolute;left:0;width:1080px;text-align:center;line-height:1;opacity:0"
LB = f"{TX};font-family:Montserrat;font-weight:800;font-size:46px;letter-spacing:12px;color:{OR}"
BIG = f"{TX};font-family:Anton;color:{WH};{PAD}"
SM = f"{TX};font-family:Montserrat;font-weight:700;font-size:48px;color:{WH}"
def pill(id_, top, txt, s, d, filled=False):
    st = f"background:{OR};color:{WH}" if filled else f"border:4px solid {OR};color:{OR}"
    el(f'<div id="{id_}" § style="position:absolute;left:360px;width:360px;top:{top}px;padding:14px 0 10px;border-radius:40px;{st};text-align:center;font-family:Montserrat;font-weight:900;font-size:46px;letter-spacing:6px;opacity:0">{txt}</div>', s, d)
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
el(f'<div id="bar" § style="position:absolute;left:440px;top:640px;width:200px;height:8px;border-radius:4px;background:{OR};opacity:0"></div>', T[1], T[4] - T[1])
# 1 — título
s, e = T[0], T[1]
el(f'<img id="lg1" § src="assets/logo.png" alt="" style="position:absolute;left:390px;top:640px;width:300px;height:auto;opacity:0"/>', s, e - s); pop("#lg1", 0.2)
el(f'<div id="b1a" § style="{BIG};top:900px;font-size:150px">HORÁRIOS</div>', s, e - s); up("#b1a", 0.5)
el(f'<div id="b1b" § style="{BIG};top:1070px;font-size:110px;color:{OR}">DE FIM DE ANO</div>', s, e - s); up("#b1b", 0.83)
for x in ("#lg1", "#b1a", "#b1b"): out(x, e)
# 2 — Natal (três datas)
s, e = T[1], T[2]
A(f'tl.fromTo("#bar",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:0.4,ease:"expo.out"}},{s:.3f});')
el(f'<div id="b2l" § style="{LB};top:560px">NATAL</div>', s, e - s); up("#b2l", s + 0.05, 30)
el(f'<div id="b2a" § style="{BIG};top:700px;font-size:150px">24/12</div>', s, e - s); pop("#b2a", 3.6)
el(f'<div id="b2b" § style="{SM};top:870px">ABERTO DAS <span style="color:{OR};font-weight:900">6H ÀS 12H</span></div>', s, e - s); up("#b2b", 3.9, 30)
el(f'<div id="b2c" § style="{BIG};top:1000px;font-size:150px">25/12</div>', s, e - s); pop("#b2c", 6.65)
pill("b2d", 1165, "FECHADO", s, e - s); up("#b2d", 6.95, 30)
el(f'<div id="b2e" § style="{BIG};top:1330px;font-size:150px">26/12</div>', s, e - s); pop("#b2e", 9.05)
el(f'<div id="b2f" § style="{SM};top:1500px">ABERTO DAS <span style="color:{OR};font-weight:900">8H ÀS 14H</span></div>', s, e - s); up("#b2f", 9.4, 30)
for x in ("#b2l", "#b2a", "#b2b", "#b2c", "#b2d", "#b2e", "#b2f"): out(x, e)
# 3 — entre as festas
s, e = T[2], T[3]
el(f'<div id="b3l" § style="{LB};top:560px">ABERTO ENTRE AS FESTAS</div>', s, e - s); up("#b3l", s + 0.05, 30)
el(f'<div id="b3a" § style="{BIG};top:760px;font-size:190px;color:{OR}">28, 29 E 30</div>', s, e - s); pop("#b3a", s + 0.25)
el(f'<div id="b3b" § style="{BIG};top:990px;font-size:120px">DE DEZEMBRO</div>', s, e - s); up("#b3b", s + 0.6)
for x in ("#b3l", "#b3a", "#b3b"): out(x, e)
# 4 — Ano Novo
s, e = T[3], T[4]
el(f'<div id="b4l" § style="{LB};top:560px">ANO NOVO</div>', s, e - s); up("#b4l", s + 0.05, 30)
for k, (d, t) in enumerate([("31/12", s + 0.25), ("01/01", s + 1.6), ("02/01", s + 2.1)]):
    el(f'<div id="b4d{k}" § style="{BIG};top:{720 + k * 190}px;font-size:170px">{d}</div>', s, e - s); pop(f"#b4d{k}", t)
pill("b4f", 1330, "FECHADO", s, e - s, True); up("#b4f", s + 2.5, 30)
for x in ["#b4l", "#b4f"] + [f"#b4d{k}" for k in range(3)]: out(x, e)
A(f'tl.to("#bar",{{opacity:0,duration:0.25}},{T[4] - 0.25:.3f});')
# 5 — retorno
s, e = T[4], T[5]
el(f'<div id="b5a" § style="{BIG};top:560px;font-size:330px;color:{OR};text-shadow:0 0 60px rgba(255,90,0,.6)">04/01</div>', s, e - s); pop("#b5a", s + 0.15)
el(f'<div id="b5b" § style="{SM};top:930px;font-size:44px;letter-spacing:4px">RETORNO DAS ATIVIDADES NORMAIS</div>', s, e - s); up("#b5b", s + 0.6, 30)
el(f'<div id="b5c" § style="{TX};top:1200px;font-family:Montserrat;font-weight:600;font-size:58px;line-height:1.25;color:{WH}">Boas festas,<br><b style="font-weight:900">família CT Fire!</b> 🔥</div>', s, e - s); up("#b5c", s + 2.5, 30)
el('<img id="lg2" § src="assets/logo.png" alt="" style="position:absolute;left:420px;top:1460px;width:240px;height:auto;opacity:0"/>', s, e - s)
A(f'tl.fromTo("#lg2",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{s + 2.9:.3f});')
page = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>CT FIRE · horários de fim de ano</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join("  " + e for e in els)}
</div><script>const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;</script></body></html>'''
open(OUT, "w").write(page); print("ok")
