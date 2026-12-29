import json, os, sys
PROJ = os.path.abspath(sys.argv[1]); P = json.load(open(sys.argv[2]))
DUR = P["dur"]; SH = P["shots"]; OR = "#FF5A00"; WH = "#FFFFFF"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
def st(i): return SH[i]["start"]
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;transform-origin:50% 40%"></video>', 0, DUR)
for i in range(1, len(SH)):
    A(f'tl.fromTo("#plate",{{scale:1.05}},{{scale:1,duration:0.3,ease:"power3.out",immediateRender:false}},{st(i):.3f});')
el('<div id="shade" § style="position:absolute;left:0;top:1080px;width:1080px;height:840px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.55) 45%,rgba(0,0,0,.7))"></div>', 0, DUR)
# título
el(f'<div id="t1" § style="position:absolute;left:0;width:1080px;top:760px;text-align:center;font-family:Anton;font-size:190px;line-height:1;color:{WH};opacity:0;padding:.2em 0 .12em;margin-top:-.2em;text-shadow:0 8px 30px rgba(0,0,0,.6)">COSTAS</div>', 0, st(2))
el(f'<div id="t2" § style="position:absolute;left:0;width:1080px;top:975px;text-align:center;font-family:Montserrat;font-weight:800;font-size:64px;letter-spacing:6px;line-height:1;color:{WH};opacity:0;text-shadow:0 6px 24px rgba(0,0,0,.6)">FORÇA <span style="color:{OR}">E</span> CONTROLE</div>', 0, st(2))
A('tl.fromTo("#t1",{opacity:0,scale:1.8,filter:"blur(12px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"power4.out"},0.08);')
A('tl.fromTo("#t2",{opacity:0,y:30,clipPath:"inset(0% 0% 100% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"expo.out"},0.45);')
A(f'tl.to(["#t1","#t2"],{{opacity:0,scale:1.15,filter:"blur(10px)",duration:0.15,ease:"power2.in"}},{st(2)-0.15:.3f});')
# narração em texto (uma frase por cena)
LINES = [
    (2, 3, "HOJE É <o>COSTAS</o>", "big"),
    (3, 4, "ajusta a <b>pegada</b>", ""),
    (4, 5, "firma o <b>corpo</b>", ""),
    (5, 6, "puxa com <b>intenção</b>", ""),
    (6, 7, "controla a <b>volta</b>", ""),
    (7, 8, "a <b>carga</b> desafia,", ""),
    (8, 9, "mas a <b>execução</b> precisa<br>continuar bem feita", ""),
    (9, 11, "bora fazer cada<br><b>repetição</b> valer", ""),
]
for k, (a, b, txt, kind) in enumerate(LINES):
    s = st(a) + 0.05; e = st(b) if b < len(SH) else DUR
    html = txt.replace("<b>", f'<span style="color:{OR};font-weight:900">').replace("</b>", "</span>").replace("<o>", f'<span style="color:{OR}">').replace("</o>", "</span>")
    if kind == "big":
        css = f"font-family:Anton;font-size:150px;line-height:1;color:{WH};top:1300px"
    else:
        css = f"font-family:Montserrat;font-weight:800;font-size:70px;line-height:1.15;color:{WH};top:1330px"
    el(f'<div id="n{k}" § style="position:absolute;left:90px;width:900px;text-align:center;opacity:0;padding:.2em 0 .12em;margin-top:-.2em;{css};text-shadow:0 5px 22px rgba(0,0,0,.7)">{html}</div>', s, e - s)
    A(f'tl.fromTo("#n{k}",{{opacity:0,y:40,clipPath:"inset(0% 0% 100% 0%)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.3,ease:"expo.out"}},{s:.3f});')
    A(f'tl.fromTo("#n{k}",{{opacity:1}},{{opacity:0,duration:0.12,ease:"power2.in",immediateRender:false}},{e-0.12:.3f});')
# pergunta final
s = st(11) + 0.15
el(f'<div id="q1" § style="position:absolute;left:60px;width:960px;top:1270px;text-align:center;font-family:Anton;font-size:104px;line-height:1.02;white-space:nowrap;color:{WH};opacity:0;padding:.2em 0 .12em;margin-top:-.2em;text-shadow:0 6px 26px rgba(0,0,0,.7)">QUEM TAMBÉM TREINA<br><span style="color:{OR}">COSTAS HOJE?</span></div>', s, DUR - s)
A(f'tl.fromTo("#q1",{{opacity:0,scale:1.5,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"power4.out"}},{s:.3f});')
el(f'<div id="q2" § style="position:absolute;left:0;width:1080px;top:1580px;text-align:center;font-family:Montserrat;font-weight:700;font-size:44px;color:#eee;opacity:0;text-shadow:0 4px 18px rgba(0,0,0,.7)">comenta aqui embaixo</div>', s + 0.5, DUR - s - 0.5)
A(f'tl.fromTo("#q2",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{s+0.5:.3f});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Treino de costas</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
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
