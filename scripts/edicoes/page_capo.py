import sys, os
PROJ = os.path.abspath(sys.argv[1]); DUR = 15.0; OR = "#FF5A00"; YE = "#FFC21A"
els, js = [], []; tr = [0]
def el(html_, s, d):
    tr[0] += 1
    els.append(html_.replace("§", f'class="clip" data-start="{s}" data-duration="{d}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
sc = [(0, 3.4), (3.4, 3.2), (6.6, 3.0), (9.6, 3.2), (12.8, 2.2)]
# ---- fotos (fundo + recorte), com zoom lento igual nas duas camadas
for i, f in enumerate(["f1", "f2", "f3", "f4"]):
    s, d = sc[i]
    el(f'<img id="bg{i}" § src="assets/{f}.png" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1920px"/>', s, d)
    A(f'tl.fromTo("#bg{i}",{{scale:1.0}},{{scale:1.07,duration:{d},ease:"none"}},{s});')
    A(f'tl.fromTo("#bg{i}",{{x:{60 if i%2 else -60},filter:"blur(14px)"}},{{x:0,filter:"blur(0px)",duration:0.35,ease:"expo.out"}},{s});')
# ---- texto ATRÁS das pessoas
def big(id_, parts, top, fs, s, d, ls=-2):
    inner = "".join(f'<span style="color:{c}">{t}</span>' for t, c in parts)
    el(f'<div id="{id_}" § style="position:absolute;left:0;width:1080px;top:{top}px;text-align:center;font-family:Anton;font-size:{fs}px;line-height:1;letter-spacing:{ls}px;white-space:nowrap;opacity:0;padding:.24em 0 .16em 0;margin-top:-.24em">{inner}</div>', s, d)
big("cap", [("CAPO", OR), ("EIRA", YE)], 1060, 250, 0, 3.4)
A('tl.fromTo("#cap",{opacity:0,y:120,clipPath:"inset(100% 0% 0% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.6,ease:"expo.out"},0.35);')
A('tl.fromTo("#cap",{x:0},{x:-30,duration:3.0,ease:"none",immediateRender:false},0.4);')
big("vava", [("VA", YE), ("VA", OR)], 170, 430, 9.6, 3.2, ls=4)
A('tl.fromTo("#vava",{opacity:0,y:-100,clipPath:"inset(0% 0% 100% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.6,ease:"expo.out"},9.85);')
A('tl.fromTo("#vava",{x:0},{x:24,duration:2.8,ease:"none",immediateRender:false},10.0);')
# ---- recortes por cima do texto
for i, f in enumerate(["f1", "f2", "f3", "f4"]):
    s, d = sc[i]
    el(f'<img id="ct{i}" § src="assets/{f}_cut.png" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1920px"/>', s, d)
    A(f'tl.fromTo("#ct{i}",{{scale:1.0}},{{scale:1.07,duration:{d},ease:"none"}},{s});')
    A(f'tl.fromTo("#ct{i}",{{x:{60 if i%2 else -60},filter:"blur(14px)"}},{{x:0,filter:"blur(0px)",duration:0.35,ease:"expo.out"}},{s});')
# degradê de leitura embaixo (cenas 2 e 3)
el('<div id="gr" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(0,0,0,.55) 75%,rgba(0,0,0,.75) 100%)"></div>', 3.4, 6.2)
A('tl.fromTo("#gr",{opacity:0},{opacity:1,duration:0.3,ease:"none"},3.4);')
# ---- texto na frente
def small(id_, txt, top, s, d, t_in, fs=58, extra=""):
    el(f'<div id="{id_}" § style="position:absolute;left:140px;width:800px;top:{top}px;text-align:center;font-family:Montserrat;font-weight:500;font-size:{fs}px;color:#fff;opacity:0;{extra}"><span style="display:inline-block;background:rgba(0,0,0,.62);border-radius:40px;padding:4px 26px 8px 26px">{txt}</span></div>', s, d)
    A(f'tl.fromTo("#{id_}",{{opacity:0,y:20,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.45,ease:"power3.out"}},{t_in});')
small("s1a", "bora pra roda?", 960, 0, 3.4, 0.2)
small("s1b", "aulas de capoeira", 1350, 0, 3.4, 0.9, fs=46)
# cena 2: dias com ✓
days = ["SEGUNDA", "QUARTA", "SEXTA"]
for k, dname in enumerate(days):
    t = 3.75 + k*0.55
    el(f'<div id="dy{k}" § style="position:absolute;left:250px;top:{1150+k*125}px;width:580px;height:100px;border:3px solid rgba(255,255,255,.92);border-radius:16px;opacity:0;background:rgba(0,0,0,.25)">'
       f'<div style="position:absolute;left:30px;top:6px;font-family:Anton;font-size:76px;line-height:1.1;color:#fff;letter-spacing:2px">{dname}</div>'
       f'<div id="ck{k}" style="position:absolute;right:28px;top:8px;font-family:Montserrat;font-weight:800;font-size:72px;line-height:1.1;color:{YE};opacity:0">✓</div></div>', 3.4, 3.2)
    A(f'tl.fromTo("#dy{k}",{{opacity:0,x:-60,clipPath:"inset(0% 100% 0% 0%)"}},{{opacity:1,x:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.4,ease:"expo.out"}},{t:.2f});')
    A(f'tl.fromTo("#ck{k}",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:0.35,ease:"back.out(3)"}},{t+0.25:.2f});')
small("s2a", "toda", 1060, 3.4, 3.2, 3.55, fs=50)
# cena 3: às 19H neon
small("s3a", "às", 1040, 6.6, 3.0, 6.75, fs=64)
el(f'<div id="h19" § style="position:absolute;left:0;width:1080px;top:1110px;text-align:center;font-family:Anton;font-size:340px;line-height:1;color:#FFE3CC;opacity:0;padding:.24em 0 .16em 0;margin-top:-.24em;'
   f'text-shadow:0 0 12px {OR},0 0 30px {OR},0 0 60px {OR},0 0 110px rgba(255,90,0,.7)">19H</div>', 6.6, 3.0)
A('tl.fromTo("#h19",{opacity:0,y:60},{opacity:1,y:0,duration:0.5,ease:"expo.out"},6.95);')
for k, (t, o) in enumerate([(7.6,.55),(7.68,1),(7.8,.7),(7.88,1),(8.6,.8),(8.66,1)]):  # neon piscando
    A(f'tl.set("#h19",{{opacity:{o}}},{t});')
# cena 4: com MESTRE VAVA
small("s4a", "com", 120, 9.6, 3.2, 9.75, fs=56, extra="text-align:center")
el(f'<div id="mst" § style="position:absolute;left:140px;width:800px;top:1450px;text-align:center;font-family:Montserrat;font-weight:800;font-size:64px;letter-spacing:14px;color:#fff;opacity:0"><span style="display:inline-block;background:rgba(0,0,0,.62);border-radius:14px;padding:6px 10px 8px 24px">MESTRE VAVA</span></div>', 9.6, 3.2)
A('tl.fromTo("#mst",{opacity:0,y:30},{opacity:1,y:0,duration:0.45,ease:"power3.out"},10.3);')
el(f'<div id="mbar" § style="position:absolute;left:390px;top:1545px;width:300px;height:6px;background:{OR};opacity:0"></div>', 9.6, 3.2)
A('tl.fromTo("#mbar",{opacity:0,clipPath:"inset(0% 50% 0% 50%)"},{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.5,ease:"power3.out"},10.5);')
# cena 5: fechamento
el('<div id="end" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#0d0d0d;opacity:0"></div>', 12.8, 2.2)
A('tl.fromTo("#end",{opacity:0},{opacity:1,duration:0.15,ease:"none"},12.8);')
el(f'<div id="eglow" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;background:radial-gradient(ellipse 70% 35% at 50% 45%,rgba(255,90,0,.28),rgba(0,0,0,0) 70%)"></div>', 12.8, 2.2)
A('tl.fromTo("#eglow",{opacity:0},{opacity:1,duration:0.8,ease:"power2.out"},12.85);')
small("e1", "vem jogar com a gente", 560, 12.8, 2.2, 12.9, fs=54)
el(f'<div id="e2" § style="position:absolute;left:0;width:1080px;top:650px;text-align:center;font-family:Anton;font-size:170px;line-height:1;letter-spacing:-1px;white-space:nowrap;opacity:0;padding:.24em 0 .16em 0;margin-top:-.24em"><span style="color:{OR}">CAPO</span><span style="color:{YE}">EIRA</span></div>', 12.8, 2.2)
A('tl.fromTo("#e2",{opacity:0,y:60,clipPath:"inset(100% 0% 0% 0%)"},{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.5,ease:"expo.out"},13.0);')
el(f'<div id="e3" § style="position:absolute;left:140px;width:800px;top:860px;text-align:center;font-family:Montserrat;font-weight:700;font-size:44px;letter-spacing:3px;color:#fff;opacity:0">SEG • QUA • SEX — <span style="color:{OR}">19H</span></div>', 12.8, 2.2)
A('tl.fromTo("#e3",{opacity:0,y:20},{opacity:1,y:0,duration:0.4,ease:"power3.out"},13.2);')
el('<img id="elogo" § src="assets/logo.png" alt="" style="position:absolute;left:400px;top:1000px;width:280px;height:auto;opacity:0"/>', 12.8, 2.2)
A('tl.fromTo("#elogo",{opacity:0,y:30,filter:"blur(8px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.5,ease:"expo.out"},13.35);')
el('<div id="e4" § style="position:absolute;left:140px;width:800px;top:1270px;text-align:center;font-family:Montserrat;font-weight:600;font-size:42px;letter-spacing:2px;color:#ddd;opacity:0">@ctfire_</div>', 12.8, 2.2)
A('tl.fromTo("#e4",{opacity:0,y:16},{opacity:1,y:0,duration:0.35,ease:"power3.out"},13.45);')
# flashes nas trocas
el('<div id="flash" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0"></div>', 0, DUR)
for k, t in enumerate([3.4, 6.6, 9.6, 12.8]):
    A(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:0.55,duration:0.04,ease:"none",immediateRender:{"true" if k==0 else "false"}}},{t-0.03});')
    A(f'tl.fromTo("#flash",{{opacity:0.55}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t+0.01});')
page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Capoeira · Mestre Vava</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#0d0d0d}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0d0d0d}}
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
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("index ok")
