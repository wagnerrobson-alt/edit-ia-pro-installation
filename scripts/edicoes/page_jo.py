import sys
OUT = sys.argv[1]; DUR = 48.0; WH = "#FFFFFF"; OR = "#FF5A00"
els = []; js = []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
A = js.append
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
# título
el(f'<div id="t1" § style="position:absolute;left:0;width:1080px;top:820px;text-align:center;font-family:Montserrat;font-weight:300;font-size:40px;letter-spacing:22px;color:{WH};opacity:0">AULA COM</div>', 0, 7.2)
el(f'<div id="t2" § style="position:absolute;left:0;width:1080px;top:880px;text-align:center;font-family:\'Liberation Serif\';font-size:130px;letter-spacing:14px;line-height:1.1;color:{WH};opacity:0;text-shadow:0 4px 30px rgba(0,0,0,.6)">MESTRA JÔ</div>', 0, 7.2)
el(f'<div id="t3" § style="position:absolute;left:390px;width:300px;top:1045px;height:2px;background:{OR};opacity:0"></div>', 0, 7.2)
A('tl.fromTo("#t1",{opacity:0,scale:1.08},{opacity:0.9,scale:1,duration:1.6,ease:"power2.out"},0.6);')
A('tl.fromTo("#t2",{opacity:0,y:20,filter:"blur(8px)"},{opacity:1,y:0,filter:"blur(0px)",duration:1.6,ease:"power2.out"},1.0);')
A('tl.fromTo("#t3",{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:1.2,ease:"power2.out"},1.8);')
for s_ in ("#t1", "#t2", "#t3"): A(f'tl.to("{s_}",{{opacity:0,duration:0.8,ease:"power1.in"}},{6.2:.2f});')
# legendas de cinema (letra da música)
L = [(7.5, 11.4, "já me alimentei com ladainhas,"), (11.6, 14.9, "fiz jejum de São Bento, pra poder jogar Angola."),
     (15.0, 18.9, "Foi lá perto da vila de Dona Maria do Camboatá."), (19.3, 22.4, "Olha, chega na venda, roupa de renda,"),
     (22.5, 26.8, "manda eu botar, ê Maria do Camboatá."), (37.9, 42.8, "Ê, Maria do Camboatá…")]
for k, (a, b, txt) in enumerate(L):
    el(f'<div id="s{k}" § style="position:absolute;left:110px;width:860px;top:1560px;text-align:center;font-family:\'Liberation Serif\';font-style:italic;font-size:52px;line-height:1.25;color:{WH};opacity:0;text-shadow:0 2px 12px rgba(0,0,0,.85)">{txt}</div>', a, b - a)
    A(f'tl.fromTo("#s{k}",{{opacity:0}},{{opacity:1,duration:0.35,ease:"power1.out"}},{a:.3f});')
    A(f'tl.to("#s{k}",{{opacity:0,duration:0.35,ease:"power1.in"}},{b - 0.35:.3f});')
# créditos finais
a = 43.6
el(f'<div id="c1" § style="position:absolute;left:0;width:1080px;top:330px;text-align:center;font-family:Montserrat;font-weight:300;font-size:36px;letter-spacing:18px;color:{WH};opacity:0">CAPOEIRA</div>', a, DUR - a)
el(f'<div id="c2" § style="position:absolute;left:0;width:1080px;top:385px;text-align:center;font-family:\'Liberation Serif\';font-style:italic;font-size:74px;color:{WH};opacity:0;text-shadow:0 3px 20px rgba(0,0,0,.6)">aula com Mestra Jô</div>', a, DUR - a)
el('<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:450px;top:1400px;width:180px;height:auto;opacity:0"/>', a, DUR - a)
A(f'tl.fromTo("#c1",{{opacity:0}},{{opacity:0.9,duration:1.0}},{a + 0.3:.2f});')
A(f'tl.fromTo("#c2",{{opacity:0,y:15}},{{opacity:1,y:0,duration:1.0,ease:"power2.out"}},{a + 0.6:.2f});')
A(f'tl.fromTo("#lg",{{opacity:0}},{{opacity:1,duration:1.0}},{a + 1.2:.2f});')
# faixas de cinema + fade
el('<div id="barT" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:170px;background:#000"></div>', 0, DUR)
el('<div id="barB" data-layout-ignore § style="position:absolute;left:0;top:1750px;width:1080px;height:170px;background:#000"></div>', 0, DUR)
el('<div id="fd" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000;opacity:1"></div>', 0, DUR)
A('tl.fromTo("#fd",{opacity:1},{opacity:0,duration:1.2,ease:"power1.out"},0);')
A(f'tl.fromTo("#fd",{{opacity:0}},{{opacity:1,duration:1.0,ease:"power1.in",immediateRender:false}},{DUR - 1.0:.2f});')
page = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Aula com Mestra Jô</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:"Liberation Serif";src:url("assets/LiberationSerif-Regular.ttf") format("truetype");font-style:normal;font-display:block}}
@font-face{{font-family:"Liberation Serif";src:url("assets/LiberationSerif-Italic.ttf") format("truetype");font-style:italic;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join("  " + e for e in els)}
</div><script>const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;</script></body></html>'''
open(OUT, "w").write(page); print("ok")
