import sys, os, html
PROJ = os.path.abspath(sys.argv[1])
OR = "#FF5A00"; DUR = 25.0
# (inicio, fim, linha1, linha2) ; **x** = laranja
cenas = [
 (0.20, 2.40, "TREINAR SOZINHO", "É BOM."),
 (2.70, 4.90, "COM UM AMIGO", "É MUITO **MELHOR.**"),
 (5.20, 7.40, "QUEM TREINA JUNTO", "**NÃO DESISTE.**"),
 (7.70, 9.90, "MOTIVAÇÃO", "EM **DOBRO.**"),
 (10.20, 12.40, "TRAGA QUEM VOCÊ", "**QUER BEM.**"),
 (12.70, 14.90, "SEU AMIGO TREINA", "**7 DIAS GRÁTIS.**"),
 (18.00, 20.90, "BORA", "**JUNTO?**"),
]
flashes = [(2.5, .55), (5.0, .3), (7.5, .55), (10.0, .3), (12.5, .55), (15.0, .3), (17.5, .5), (21.0, .3), (22.0, .8)]
def fit(txt, maxw=800, base=128, k=0.47):
    n = len(txt.replace("**", ""))
    return int(min(base, maxw / (k * n)))
def rich(t):
    out = []; parts = t.split("**")
    for i, p in enumerate(parts):
        if not p: continue
        out.append(f'<span class="or">{html.escape(p)}</span>' if i % 2 else html.escape(p))
    return "".join(out)
els = []; js = []
for i, (a, b, l1, l2) in enumerate(cenas):
    f1, f2 = fit(l1, base=112), fit(l2, base=150)
    y2 = 1500 - f2*0.95; y1 = y2 - f1*0.98
    for j, (txt, fs, y, d) in enumerate([(l1, f1, y1, 0.0), (l2, f2, y2, 0.12)]):
        eid = f"t{i}{j}"
        els.append(f'<div id="{eid}" class="clip ln" data-start="0" data-duration="{DUR}" data-track-index="{3+i}" '
                   f'style="top:{y:.0f}px;font-size:{fs}px">{rich(txt)}</div>')
        s = a + d
        js.append(f'tl.fromTo("#{eid}",{{opacity:0,y:60,clipPath:"inset(100% 0% 0% 0%)",filter:"blur(8px)"}},'
                  f'{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",filter:"blur(0px)",duration:0.45,ease:"expo.out"}},{s:.3f});')
        js.append(f'tl.fromTo("#{eid}",{{opacity:1,y:0}},{{opacity:0,y:-30,duration:0.22,ease:"power2.in",immediateRender:false}},{b-0.22:.3f});')
for k, (t, a) in enumerate(flashes):
    js.append(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:{a},duration:0.05,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{max(0,t-0.04):.3f});')
    js.append(f'tl.fromTo("#flash",{{opacity:{a}}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t+0.01:.3f});')
# gradiente some no fim
js.append('tl.fromTo("#grad",{opacity:0},{opacity:1,duration:0.3,ease:"none"},0);')
js.append('tl.fromTo("#grad",{opacity:1},{opacity:0,duration:0.2,ease:"none",immediateRender:false},21.9);')
# cartão final
js += [
 'tl.fromTo("#endbg",{opacity:0},{opacity:1,duration:0.15,ease:"none"},21.95);',
 'tl.fromTo("#glow",{opacity:0},{opacity:1,duration:1.2,ease:"power2.out"},22.0);',
 'tl.fromTo("#logo",{opacity:0,y:40,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.7,ease:"expo.out"},22.05);',
 'tl.fromTo("#e1",{opacity:0,y:50,clipPath:"inset(100% 0% 0% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.5,ease:"expo.out"},22.45);',
 'tl.fromTo("#e2",{opacity:0,y:70,clipPath:"inset(100% 0% 0% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.55,ease:"expo.out"},22.65);',
 'tl.fromTo("#bar",{opacity:0,clipPath:"inset(0% 50% 0% 50%)"},{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.5,ease:"power3.out"},22.75);',
 'tl.fromTo("#arroba",{opacity:0,y:20},{opacity:1,y:0,duration:0.4,ease:"power3.out"},22.85);',
 'tl.fromTo("#logo",{y:0},{y:-10,duration:2.5,ease:"none",immediateRender:false},22.75);',
 'tl.fromTo("#e2",{y:0},{y:-6,duration:2.1,ease:"none",immediateRender:false},23.2);',
]
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>CT FIRE · Traga um amigo</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#070707}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#070707}}
#plate{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
#grad{{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;
  background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,0) 48%,rgba(0,0,0,.55) 66%,rgba(0,0,0,.88) 84%,rgba(0,0,0,.92) 100%)}}
.ln{{position:absolute;left:140px;width:800px;text-align:center;font-family:Anton;color:#fff;line-height:1;
  letter-spacing:1px;opacity:0;padding:0.24em 0 0.16em 0;margin-top:-0.24em;text-shadow:0 6px 30px rgba(0,0,0,.55);white-space:nowrap}}
.or{{color:{OR}}}
#flash{{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0}}
#endbg{{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#070707;opacity:0}}
#glow{{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;
  background:radial-gradient(ellipse 70% 38% at 50% 40%,rgba(255,90,0,.30) 0%,rgba(255,90,0,.08) 45%,rgba(0,0,0,0) 70%)}}
#logo{{position:absolute;left:315px;top:330px;width:450px;height:auto;opacity:0}}
#e1{{position:absolute;left:140px;width:800px;top:980px;text-align:center;font-family:Anton;font-size:150px;line-height:1;color:#fff;opacity:0;letter-spacing:2px}}
#e2{{position:absolute;left:140px;width:800px;top:1130px;text-align:center;font-family:Anton;font-size:250px;line-height:1;color:{OR};opacity:0;letter-spacing:3px}}
#bar{{position:absolute;left:390px;top:1410px;width:300px;height:8px;background:{OR};opacity:0}}
#arroba{{position:absolute;left:140px;width:800px;top:1450px;text-align:center;font-family:Montserrat;font-weight:600;font-size:54px;color:#fff;opacity:0;letter-spacing:2px}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
  <video id="plate" class="clip" src="assets/plate.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-track-index="0"></video>
  <div id="grad" class="clip" data-start="0" data-duration="{DUR}" data-track-index="1"></div>
  {chr(10).join("  "+e for e in els)}
  <div id="endbg" class="clip" data-start="0" data-duration="{DUR}" data-track-index="20"></div>
  <div id="glow" class="clip" data-start="0" data-duration="{DUR}" data-track-index="21"></div>
  <img id="logo" class="clip" src="assets/logo.png" alt="" data-start="0" data-duration="{DUR}" data-track-index="22"/>
  <div id="e1" class="clip" data-start="0" data-duration="{DUR}" data-track-index="23">TRAGA UM</div>
  <div id="e2" class="clip" data-start="0" data-duration="{DUR}" data-track-index="24">AMIGO</div>
  <div id="bar" class="clip" data-start="0" data-duration="{DUR}" data-track-index="25"></div>
  <div id="arroba" class="clip" data-start="0" data-duration="{DUR}" data-track-index="26">@ctfire_</div>
  <div id="flash" class="clip" data-start="0" data-duration="{DUR}" data-track-index="30"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>
'''
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page)
print("index ok")
