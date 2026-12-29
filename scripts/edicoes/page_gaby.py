import sys, os, html
PROJ = os.path.abspath(sys.argv[1]); OR = "#FF5A00"; DUR = 20.0
ex = [(2.133, 5.333, "01", "LEG PRESS"), (5.333, 8.533, "02", "CADEIRA EXTENSORA"), (8.533, 11.733, "03", "AGACHAMENTO"),
      (11.733, 14.9, "04", "AFUNDO BÚLGARO"), (14.9, 18.133, "05", "STIFF")]
els, js = [], []; tr = 10
def ent(sel, t, dy=60):
    js.append(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},clipPath:"inset(100% 0% 0% 0%)",filter:"blur(8px)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",filter:"blur(0px)",duration:0.4,ease:"expo.out"}},{t:.3f});')
def sai(sel, t):
    js.append(f'tl.fromTo("{sel}",{{opacity:1,y:0}},{{opacity:0,y:-30,duration:0.18,ease:"power2.in",immediateRender:false}},{t-0.18:.3f});')
for i, (a, b, n, nome) in enumerate(ex):
    tr += 1; fs = int(min(120, 640 / (0.47 * len(nome))))
    els.append(f'<div id="n{i}" class="clip num" data-start="0" data-duration="{DUR}" data-track-index="{tr}">{n}<span class="tot">/05</span></div>')
    tr += 1
    els.append(f'<div id="x{i}" class="clip ex" data-start="0" data-duration="{DUR}" data-track-index="{tr}" style="font-size:{fs}px">{html.escape(nome)}</div>')
    tr += 1
    els.append(f'<div id="b{i}" class="clip bar" data-start="0" data-duration="{DUR}" data-track-index="{tr}"></div>')
    ent(f"#n{i}", a+0.08); ent(f"#x{i}", a+0.18)
    js.append(f'tl.fromTo("#b{i}",{{opacity:0,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:{b-a-0.32:.2f},ease:"none"}},{a+0.1:.3f});')
    for s_ in (f"#n{i}", f"#x{i}", f"#b{i}"): sai(s_, b)
# abertura
ent("#t1", 0.2); ent("#t2", 0.45, 30); sai("#t1", 2.133); sai("#t2", 2.133)
# fim
ent("#f1", 18.25); ent("#f2", 18.4, 90)

js.append('tl.fromTo("#grad",{opacity:0},{opacity:1,duration:0.25,ease:"none"},0);')
fl = [2.133, 8.533, 14.9, 18.133]
for k, t in enumerate(fl):
    js.append(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:0.45,duration:0.04,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t-0.03:.3f});')
    js.append(f'tl.fromTo("#flash",{{opacity:0.45}},{{opacity:0,duration:0.2,ease:"power2.out",immediateRender:false}},{t+0.01:.3f});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Hoje foi assim · Gaby</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#101010}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#101010}}
#plate{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
.full{{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}}
#grad{{background:linear-gradient(180deg,rgba(0,0,0,0) 52%,rgba(0,0,0,.5) 68%,rgba(0,0,0,.85) 86%,rgba(0,0,0,.9) 100%)}}
.T{{position:absolute;left:140px;width:800px;line-height:1;opacity:0;white-space:nowrap;padding:0.24em 0 0.16em 0;margin-top:-0.24em;
  text-shadow:0 6px 28px rgba(0,0,0,.55)}}
.num{{position:absolute;left:140px;top:1250px;font-family:Anton;font-size:110px;line-height:1;color:{OR};opacity:0;padding:0.24em 0 0.16em 0;margin-top:-0.24em}}
.tot{{font-size:44px;color:#fff;opacity:.7;margin-left:10px}}
.ex{{position:absolute;left:140px;top:1380px;width:800px;font-family:Anton;line-height:1;color:#fff;opacity:0;white-space:nowrap;
  padding:0.24em 0 0.16em 0;margin-top:-0.24em;text-shadow:0 6px 28px rgba(0,0,0,.55)}}
.bar{{position:absolute;left:140px;top:1515px;width:800px;height:6px;background:{OR};opacity:0}}
#t1{{top:1290px;text-align:center;font-family:Anton;font-size:118px;color:#fff}}
#t2{{top:1440px;text-align:center;font-family:Montserrat;font-weight:700;font-size:52px;color:#fff}}
#t2 b{{color:{OR}}}
#f1{{top:1160px;text-align:center;font-family:Anton;font-size:150px;color:#fff}}
#f2{{top:1300px;text-align:center;font-family:Anton;font-size:200px;color:{OR}}}
#f3{{position:absolute;left:140px;width:800px;top:1520px;text-align:center;font-family:Montserrat;font-weight:700;font-size:44px;color:#fff;opacity:0}}
#flash{{background:#fff}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
  <video id="plate" class="clip" src="assets/plate.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-track-index="0"></video>
  <div id="grad" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="1"></div>
  <div id="t1" class="clip T" data-start="0" data-duration="{DUR}" data-track-index="2">HOJE FOI ASSIM</div>
  <div id="t2" class="clip T" data-start="0" data-duration="{DUR}" data-track-index="3">treino de pernas da <b>Gaby</b></div>
  {chr(10).join("  "+e for e in els)}
  <div id="f1" class="clip T" data-start="0" data-duration="{DUR}" data-track-index="40">TREINO</div>
  <div id="f2" class="clip T" data-start="0" data-duration="{DUR}" data-track-index="41">PAGO.</div>

  <div id="flash" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="50"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>
'''
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("index ok")
