import sys, os, html
PROJ = os.path.abspath(sys.argv[1]); DUR = 20.0
frases = [
 (0.5, 3.3,  ["ninguém vê os dias", "em que você quase **não** **veio.**"]),
 (4.0, 6.9,  ["mas é **neles**", "que tudo muda."]),
 (7.6, 10.5, ["disciplina é treinar", "**mesmo** **sem** **vontade.**"]),
 (11.2, 14.1,["o corpo **responde**", "a quem não desiste."]),
 (14.8, 17.3,["um treino", "de cada **vez.**"]),
]
els, js = [], []; tr = 10
for i, (a, b, linhas) in enumerate(frases):
    for j, ln in enumerate(linhas):
        tr += 1; words = ln.split(" "); spans = []
        for k, w in enumerate(words):
            bold = w.startswith("**"); w2 = w.replace("**", "")
            spans.append(f'<span id="w{i}{j}{k}" class="w{" b" if bold else ""}"{" style=\"margin-left:14px\"" if k else ""}>{html.escape(w2)}</span>')
        els.append(f'<div id="l{i}{j}" class="clip ln" data-start="0" data-duration="{DUR}" data-track-index="{tr}" style="top:{1300+j*78}px">{"".join(spans)}</div>')
        for k in range(len(words)):
            t = a + j*0.35 + k*0.09
            js.append(f'tl.fromTo("#w{i}{j}{k}",{{opacity:0,y:18,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.55,ease:"power3.out"}},{t:.3f});')
        js.append(f'tl.fromTo("#l{i}{j}",{{opacity:1,filter:"blur(0px)"}},{{opacity:0,filter:"blur(10px)",duration:0.35,ease:"power2.in",immediateRender:false}},{b-0.35:.3f});')
# palavra final no drop
word = "constância."; c = (len(word)-1)/2
bigspans = "".join(f'<span id="g{i}" class="g">{html.escape(ch)}</span>' for i, ch in enumerate(word))
for i in range(len(word)):
    js.append(f'tl.fromTo("#g{i}",{{x:{(i-c)*34:.1f}}},{{x:0,duration:1.1,ease:"expo.out"}},17.65);')
js.append('tl.fromTo("#big",{opacity:0,filter:"blur(14px)"},{opacity:1,filter:"blur(0px)",duration:0.8,ease:"expo.out"},17.65);')
js.append('tl.fromTo("#big",{opacity:1},{opacity:0,duration:0.4,ease:"power2.in",immediateRender:false},19.45);')
js.append('tl.fromTo("#sub",{opacity:0,y:14},{opacity:0.85,y:0,duration:0.5,ease:"power3.out"},17.85);')
js.append('tl.fromTo("#sub",{opacity:0.85},{opacity:0,duration:0.4,ease:"power2.in",immediateRender:false},19.45);')
# transições: mergulho no preto e piscadas
k = 0
def dark(t0, up, hold, down, a=1.0):
    global k
    first = "true" if k == 0 else "false"; k += 1
    js.append(f'tl.fromTo("#dark",{{opacity:0}},{{opacity:{a},duration:{up},ease:"power1.in",immediateRender:{first}}},{t0:.3f});')
    js.append(f'tl.fromTo("#dark",{{opacity:{a}}},{{opacity:0,duration:{down},ease:"power1.out",immediateRender:false}},{t0+up+hold:.3f});')
dark(0.0, 0.01, 0.0, 0.6)            # abre do preto
dark(3.45, 0.15, 0.03, 0.2)          # mergulho
dark(7.13, 0.02, 0.07, 0.02)         # piscada
dark(7.3, 0.02, 0.05, 0.05)          # piscada dupla
dark(10.65, 0.15, 0.03, 0.2)
dark(14.33, 0.02, 0.07, 0.02)
dark(19.4, 0.55, 0.05, 0.0)          # fecha no preto
js.append('tl.fromTo("#flash",{opacity:0},{opacity:0.7,duration:0.04,ease:"none"},17.57);')
js.append('tl.fromTo("#flash",{opacity:0.7},{opacity:0,duration:0.35,ease:"power2.out",immediateRender:false},17.62);')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Motivacional</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
#plate{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
.full{{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}}
#shade{{opacity:1;background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(0,0,0,.45) 68%,rgba(0,0,0,.6) 85%,rgba(0,0,0,.7) 100%)}}
.ln{{position:absolute;left:140px;width:800px;text-align:center;font-family:Montserrat;font-weight:500;font-size:50px;line-height:1.2;
  color:#f2f2f2;white-space:nowrap;text-shadow:0 2px 18px rgba(0,0,0,.7);letter-spacing:.5px}}
.w{{display:inline-block;opacity:0}}
.b{{font-weight:800;color:#fff}}
.g{{display:inline-block;margin:0 6px}}
#big{{position:absolute;left:90px;width:900px;top:860px;text-align:center;font-family:Montserrat;font-weight:800;font-size:96px;line-height:1.2;
  color:#fff;opacity:0;white-space:nowrap;text-shadow:0 4px 30px rgba(0,0,0,.7)}}
#sub{{position:absolute;left:140px;width:800px;top:1000px;text-align:center;font-family:Montserrat;font-weight:500;font-size:40px;color:#ddd;opacity:0;letter-spacing:3px}}
#dark{{background:#000}}
#flash{{background:#fff}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
  <video id="plate" class="clip" src="assets/plate.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-track-index="0"></video>
  <div id="shade" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="1"></div>
  {chr(10).join("  "+e for e in els)}
  <div id="big" class="clip" data-start="0" data-duration="{DUR}" data-track-index="40">{bigspans}</div>
  <div id="sub" class="clip" data-start="0" data-duration="{DUR}" data-track-index="41">todo dia um pouco</div>
  <div id="flash" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="50"></div>
  <div id="dark" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="51"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>
'''
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("index ok")
