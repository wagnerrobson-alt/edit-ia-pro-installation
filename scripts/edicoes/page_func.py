import sys, os, html
PROJ = os.path.abspath(sys.argv[1]); OR = "#FF5A00"; BK = "#101010"; DUR = 20.0
els, js = [], []
def rich(t):
    o = []; p = t.split("**")
    for i, x in enumerate(p):
        if x: o.append(f'<span class="or">{html.escape(x)}</span>' if i % 2 else html.escape(x))
    return "".join(o)
def fit(t, maxw=800, base=130, k=0.47): return int(min(base, maxw / (k * len(t.replace("**", "")))))
tr = [10]
def line(eid, txt, top, fs, t_in, t_out, font="Anton", extra=""):
    tr[0] += 1
    els.append(f'<div id="{eid}" class="clip ln" data-start="0" data-duration="{DUR}" data-track-index="{tr[0]}" '
               f'style="top:{top:.0f}px;font-size:{fs}px;font-family:{font};{extra}">{rich(txt)}</div>')
    js.append(f'tl.fromTo("#{eid}",{{opacity:0,y:70,clipPath:"inset(100% 0% 0% 0%)",filter:"blur(10px)"}},'
              f'{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",filter:"blur(0px)",duration:0.42,ease:"expo.out"}},{t_in:.3f});')
    if t_out: js.append(f'tl.fromTo("#{eid}",{{opacity:1,y:0,filter:"blur(0px)"}},{{opacity:0,y:-40,filter:"blur(8px)",duration:0.18,ease:"power2.in",immediateRender:false}},{t_out-0.18:.3f});')
def bar(eid, left, top, w, h, t_in, t_out, rot=0):
    tr[0] += 1
    els.append(f'<div id="{eid}" class="clip bar" data-start="0" data-duration="{DUR}" data-track-index="{tr[0]}" '
               f'style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;rotate:{rot}deg"></div>')
    js.append(f'tl.fromTo("#{eid}",{{opacity:0,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"power3.out"}},{t_in:.3f});')
    if t_out: js.append(f'tl.fromTo("#{eid}",{{opacity:1,clipPath:"inset(0% 0% 0% 0%)"}},{{opacity:0,clipPath:"inset(0% 0% 0% 100%)",duration:0.2,ease:"power2.in",immediateRender:false}},{t_out-0.2:.3f});')
# 0-3: abertura
line("a1", "QUE TAL SAIR", 1150, fit("QUE TAL SAIR"), 0.15, 2.95); line("a2", "DA **ROTINA?**", 1290, 150, 0.30, 2.95)
bar("ab", 440, 1460, 200, 10, 0.45, 2.95)
# 3-6: mais...
for i, (t, w) in enumerate([(2.967, "MAIS **FORÇA.**"), (3.933, "MAIS **DISPOSIÇÃO.**"), (4.9, "MAIS **RESISTÊNCIA.**")]):
    line(f"m{i}", w, 1060 + i*140, fit(w, base=118), t, 5.85)
bar("mb", 120, 1080, 10, 400, 3.0, 5.85)
# 6-9
line("r1", "TREINE NO", 1150, 130, 5.95, 9.0); line("r2", "SEU **RITMO.**", 1290, 150, 6.1, 9.0)
bar("rb", 440, 1460, 200, 10, 6.3, 9.0)
# 9-12 (no alto: rosto embaixo no fim do movimento)
line("e1", "COM A ENERGIA", 250, 120, 9.15, 11.85); line("e2", "DA **TURMA!**", 380, 150, 9.3, 11.85)
bar("eb", 440, 560, 200, 10, 9.5, 11.85)
# 12-15: FUNCIONAL gigante
tr[0] += 1
els.append(f'<div id="ghost" class="clip" data-start="0" data-duration="{DUR}" data-track-index="{tr[0]}">FUNCIONAL</div>')
js.append('tl.fromTo("#ghost",{opacity:0,x:120},{opacity:0.22,x:-60,duration:3.0,ease:"none"},11.9);')
js.append('tl.fromTo("#ghost",{opacity:0.22},{opacity:0,duration:0.2,ease:"none",immediateRender:false},14.9);')
letters = "FUNCIONAL"; lw = []
spans = "".join(f'<span id="fl{i}" class="fl">{c}</span>' for i, c in enumerate(letters))
tr[0] += 1
els.append(f'<div id="func" class="clip" data-start="0" data-duration="{DUR}" data-track-index="{tr[0]}">{spans}</div>')
for i in range(len(letters)):
    js.append(f'tl.fromTo("#fl{i}",{{opacity:0,y:180,clipPath:"inset(100% 0% 0% 0%)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.45,ease:"expo.out"}},{11.95+i*0.04:.3f});')
js.append('tl.fromTo("#func",{opacity:1,y:0,filter:"blur(0px)"},{opacity:0,y:-60,filter:"blur(10px)",duration:0.2,ease:"power2.in",immediateRender:false},14.9);')
line("ct", "**CT FIRE**", 1010, 170, 12.55, 15.1)
bar("f1", 0, 700, 1080, 6, 12.0, 15.1); bar("f2", 0, 1220, 1080, 6, 12.15, 15.1)
js.append('tl.fromTo("#func",{x:0},{x:-24,duration:2.6,ease:"none",immediateRender:false},12.3);')
# 15-18: horário
line("h1", "SEGUNDA E QUARTA", 620, 66, 15.15, 17.95, font="Montserrat", extra="font-weight:800;letter-spacing:4px")
line("h2", "ÀS", 760, 110, 15.35, 17.95)
nums = ["​00", "​03", "​06", "​09", "12", "14", "16", "17"]
tr[0] += 1
els.append(f'<div id="hh" class="clip" data-start="0" data-duration="{DUR}" data-track-index="{tr[0]}">' +
           "".join(f'<span id="n{i}" class="nn">{n}H</span>' for i, n in enumerate(nums)) + '</div>')
js.append('tl.fromTo("#hh",{opacity:0,y:80,clipPath:"inset(100% 0% 0% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"expo.out"},15.5);')
for i in range(len(nums)):
    t0 = 15.5 + i*0.07
    js.append(f'tl.set("#n{i}",{{opacity:1}},{t0:.3f});')
    if i < len(nums)-1: js.append(f'tl.set("#n{i}",{{opacity:0}},{t0+0.07:.3f});')
js.append('tl.fromTo("#hh",{scale:1},{scale:1.12,duration:0.18,ease:"power2.out",immediateRender:false},16.0);')
js.append('tl.fromTo("#hh",{scale:1.12},{scale:1,duration:0.35,ease:"back.out(2)",immediateRender:false},16.18);')
js.append('tl.fromTo("#hh",{opacity:1},{opacity:0,duration:0.18,ease:"power2.in",immediateRender:false},17.77);')
bar("hb1", 140, 600, 120, 8, 15.2, 17.95); bar("hb2", 820, 1370, 120, 8, 15.4, 17.95)
# escurecer 12-18
js.append('tl.fromTo("#dark",{opacity:0},{opacity:0.62,duration:0.15,ease:"none"},11.85);')
js.append('tl.fromTo("#dark",{opacity:0.62},{opacity:0,duration:0.1,ease:"none",immediateRender:false},17.9);')
# gradientes
js.append('tl.fromTo("#gradb",{opacity:0},{opacity:1,duration:0.2,ease:"none"},0);')
js.append('tl.fromTo("#gradb",{opacity:1},{opacity:0,duration:0.2,ease:"none",immediateRender:false},8.95);')
js.append('tl.fromTo("#gradt",{opacity:0},{opacity:1,duration:0.2,ease:"none"},9.0);')
js.append('tl.fromTo("#gradt",{opacity:1},{opacity:0,duration:0.2,ease:"none",immediateRender:false},11.8);')
# flashes
fl = [(0.733,.25),(1.367,.25),(2.333,.25),(2.967,.45),(3.933,.3),(4.9,.3),(5.867,.35),(9.067,.35),(11.9,.85),(15.1,.4),(17.967,.6)]
for k,(t,a) in enumerate(fl):
    js.append(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:{a},duration:0.04,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{max(0,t-0.03):.3f});')
    js.append(f'tl.fromTo("#flash",{{opacity:{a}}},{{opacity:0,duration:0.2,ease:"power2.out",immediateRender:false}},{t+0.01:.3f});')
# final
js += [
 'tl.fromTo("#endbg",{opacity:0},{opacity:1,duration:0.08,ease:"none"},17.95);',
 'tl.fromTo("#glow",{opacity:0},{opacity:1,duration:1.0,ease:"power2.out"},18.0);',
 'tl.fromTo("#logo",{opacity:0,y:40,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.55,ease:"expo.out"},18.0);',
 'tl.fromTo("#v1",{opacity:0,y:50,clipPath:"inset(100% 0% 0% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.4,ease:"expo.out"},18.15);',
 'tl.fromTo("#v2",{opacity:0,y:50,clipPath:"inset(100% 0% 0% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.4,ease:"expo.out"},18.28);',
 'tl.fromTo("#endbar",{opacity:0,clipPath:"inset(0% 50% 0% 50%)"},{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"power3.out"},18.4);',
 'tl.fromTo("#arroba",{opacity:0,y:20},{opacity:1,y:0,duration:0.3,ease:"power3.out"},18.0);',
 'tl.fromTo("#logo",{y:0},{y:-8,duration:1.4,ease:"none",immediateRender:false},18.55);',
]
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>CT FIRE · Funcional</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
#plate{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
.full{{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}}
#gradb{{background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.55) 62%,rgba(0,0,0,.88) 82%,rgba(0,0,0,.9) 100%)}}
#gradt{{background:linear-gradient(0deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 72%,rgba(0,0,0,.85) 100%)}}
#dark{{background:{BK}}}
.ln{{position:absolute;left:140px;width:800px;text-align:center;color:#fff;line-height:1;letter-spacing:1px;opacity:0;
  white-space:nowrap;padding:0.24em 0 0.16em 0;margin-top:-0.24em;text-shadow:0 6px 30px rgba(0,0,0,.55)}}
.or{{color:{OR}}}
.bar{{position:absolute;background:{OR};opacity:0}}
#ghost{{position:absolute;left:-200px;top:520px;width:1480px;text-align:center;font-family:Anton;font-size:420px;line-height:1;
  color:transparent;-webkit-text-stroke:3px {OR};opacity:0;white-space:nowrap;padding:0.24em 0 0.16em 0}}
#func{{position:absolute;left:140px;top:770px;width:800px;text-align:center;font-family:Anton;font-size:178px;line-height:1;
  color:#fff;white-space:nowrap;padding:0.24em 0 0.16em 0;margin-top:-0.24em}}
.fl{{display:inline-block;opacity:0;padding:0.2em 0 0.12em 0}}
#hh{{position:absolute;left:140px;top:880px;width:800px;height:440px;text-align:center;font-family:Anton;font-size:380px;line-height:1;
  color:{OR};opacity:0;padding:0.2em 0 0.1em 0;margin-top:-0.2em;text-shadow:0 10px 50px rgba(255,90,0,.35)}}
.nn{{position:absolute;left:0;top:0.2em;width:800px;opacity:0}}
#flash{{background:#fff}}
#endbg{{background:{BK}}}
#glow{{background:radial-gradient(ellipse 70% 38% at 50% 38%,rgba(255,90,0,.30) 0%,rgba(255,90,0,.08) 45%,rgba(0,0,0,0) 70%)}}
#logo{{position:absolute;left:315px;top:300px;width:450px;height:auto;opacity:0}}
#v1,#v2{{position:absolute;left:140px;width:800px;text-align:center;font-family:Anton;font-size:118px;line-height:1;color:#fff;opacity:0;
  padding:0.24em 0 0.16em 0;margin-top:-0.24em}}
#v1{{top:900px}} #v2{{top:1040px}}
#endbar{{position:absolute;left:440px;top:1210px;width:200px;height:8px;background:{OR};opacity:0}}
#arroba{{position:absolute;left:140px;width:800px;top:1260px;text-align:center;font-family:Montserrat;font-weight:800;font-size:56px;color:#fff;opacity:0;letter-spacing:2px}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
  <video id="plate" class="clip" src="assets/plate.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-track-index="0"></video>
  <div id="gradb" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="1"></div>
  <div id="gradt" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="2"></div>
  <div id="dark" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="3"></div>
  {chr(10).join("  "+e for e in els)}
  <div id="endbg" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="80"></div>
  <div id="glow" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="81"></div>
  <img id="logo" class="clip" src="assets/logo.png" alt="" data-start="0" data-duration="{DUR}" data-track-index="82"/>
  <div id="v1" class="clip" data-start="0" data-duration="{DUR}" data-track-index="83">VEM TREINAR</div>
  <div id="v2" class="clip" data-start="0" data-duration="{DUR}" data-track-index="84">COM A <span class="or">GENTE!</span></div>
  <div id="endbar" class="clip" data-start="0" data-duration="{DUR}" data-track-index="85"></div>
  <div id="arroba" class="clip" data-start="0" data-duration="{DUR}" data-track-index="86">@ctfire_</div>
  <div id="flash" class="clip full" data-start="0" data-duration="{DUR}" data-track-index="90"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>
'''
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("index ok")
