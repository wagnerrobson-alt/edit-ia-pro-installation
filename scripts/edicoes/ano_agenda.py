import os, shutil, numpy as np
B = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D = f"{B}/ano"; P = f"{D}/m4_agenda"
W, H = 1080, 1350; OR = "#FF5A00"; WH = "#FFFFFF"; BK = "#0B0B0B"; GR = "#6B6B6B"
M0 = 100.0
g = [round(b - M0, 3) for b in np.load(f"{B}/func/beats.npy") if b >= M0]
drop = [b for b in g if b >= 102 - M0 - 0.05][0]; i0 = g.index(drop)
ROWS = [("24/12", "QUI", "6H ÀS 12H", "open"), ("25/12", "SEX", "FECHADO", "closed"), ("26/12", "SÁB", "8H ÀS 14H", "open"),
        ("28/12", "SEG", "ABERTO", "open"), ("29/12", "TER", "ABERTO", "open"), ("30/12", "QUA", "ABERTO", "open"),
        ("31/12", "QUI", "FECHADO", "closed"), ("01/01", "SEX", "FECHADO", "closed"), ("02/01", "SÁB", "FECHADO", "closed"),
        ("04/01", "SEG", "VOLTAMOS!", "back")]
times = [g[i0 + 2 * k] for k in range(len(ROWS))]
END = g[i0 + 2 * len(ROWS) + 8]; DUR = round(END + 3.2, 2)
els = []; js = []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
A = js.append
# título
el(f'<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:470px;top:60px;width:140px;height:auto;opacity:0"/>', 0, END)
A('tl.fromTo("#lg",{opacity:0,y:-20},{opacity:1,y:0,duration:0.4,ease:"power3.out"},0.1);')
el(f'<div id="t1" § style="position:absolute;left:0;width:{W}px;top:200px;text-align:center;font-family:Anton;font-size:96px;line-height:1;color:{WH};opacity:0;padding:.2em 0 .12em;margin-top:-.2em">HORÁRIO DE <span style="color:{OR}">FIM DE ANO</span></div>', 0, END)
A(f'tl.fromTo("#t1",{{opacity:0,scale:1.5,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.35,ease:"power4.out"}},{g[1]:.3f});')
el(f'<div id="ln" § style="position:absolute;left:140px;top:330px;width:800px;height:4px;background:{OR};opacity:0;transform-origin:50% 50%"></div>', 0, END)
A(f'tl.fromTo("#ln",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:0.5,ease:"expo.out"}},{g[3]:.3f});')
# linhas da agenda
for k, ((dt, wd, st, kind), t) in enumerate(zip(ROWS, times)):
    y = 370 + k * 86
    if kind == "open": badge = f"background:{OR};color:{WH}"
    elif kind == "closed": badge = f"background:transparent;border:3px solid {GR};color:#9A9A9A"
    else: badge = f"background:{WH};color:{BK}"
    dim = "opacity:.55;" if kind == "closed" else ""
    el(f'<div id="r{k}" § style="position:absolute;left:140px;top:{y}px;width:800px;height:76px;opacity:0">'
       f'<span style="position:absolute;left:0;top:6px;font-family:Anton;font-size:62px;line-height:1;color:{WH};{dim}">{dt}</span>'
       f'<span style="position:absolute;left:200px;top:20px;font-family:Montserrat;font-weight:700;font-size:32px;letter-spacing:4px;color:#BDBDBD;{dim}">{wd}</span>'
       f'<span style="position:absolute;right:0;top:8px;min-width:300px;padding:12px 26px 9px;box-sizing:border-box;border-radius:34px;text-align:center;font-family:Montserrat;font-weight:900;font-size:34px;letter-spacing:2px;{badge}">{st}</span></div>', t, END - t)
    A(f'tl.fromTo("#r{k}",{{opacity:0,x:-120}},{{opacity:1,x:0,duration:0.32,ease:"expo.out"}},{t:.3f});')
A(f'tl.fromTo("#r9",{{scale:1.08}},{{scale:1,duration:0.4,ease:"power2.out",immediateRender:false}},{g[i0 + 2 * len(ROWS) + 2]:.3f});')
for s_ in ["#lg", "#t1", "#ln"] + [f"#r{k}" for k in range(len(ROWS))]:
    A(f'tl.to("{s_}",{{opacity:0,duration:0.25,ease:"power2.in"}},{END - 0.25:.3f});')
# final
el(f'<div id="e1" § style="position:absolute;left:0;width:{W}px;top:430px;text-align:center;font-family:Anton;font-size:140px;line-height:1.05;color:{WH};opacity:0;padding:.2em 0 .12em;margin-top:-.2em">BOAS FESTAS,<br><span style="color:{OR}">FAMÍLIA CT FIRE!</span></div>', END, DUR - END)
A(f'tl.fromTo("#e1",{{opacity:0,scale:1.4,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.4,ease:"power4.out"}},{END + 0.05:.3f});')
el(f'<img id="lg2" § src="assets/logo.png" alt="" style="position:absolute;left:430px;top:830px;width:220px;height:auto;opacity:0"/>', END, DUR - END)
A(f'tl.fromTo("#lg2",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},{END + 0.5:.3f});')
os.makedirs(f"{P}/assets", exist_ok=True); os.makedirs(f"{P}/renders", exist_ok=True)
for f in ["gsap.min.js", "Anton-Regular.ttf", "Montserrat-Variable.ttf", "logo.png"]: shutil.copy(f"{D}/assets/{f}", f"{P}/assets/{f}")
page = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<title>CT FIRE · horário de fim de ano</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:{BK}}}#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(ellipse at 50% 30%,#1c1c1c,{BK} 70%)}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}" data-fps="30">
{chr(10).join("  " + e for e in els)}
</div><script>const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;</script></body></html>'''
open(f"{P}/index.html", "w").write(page)
open(f"{P}/meta.txt", "w").write(f"{M0} {DUR}\n"); print("DUR", DUR, "END", END)
