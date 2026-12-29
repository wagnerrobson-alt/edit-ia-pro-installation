import os, shutil, subprocess, numpy as np
B = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D = f"{B}/ano"
W, H = 1080, 1350; OR = "#FF5A00"; WH = "#FFFFFF"; BK = "#0B0B0B"
beats = np.load(f"{B}/func/beats.npy")
def grid(m0): return [round(b - m0, 3) for b in beats if b >= m0]
HEAD = '''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<title>{title}</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:{BK}}}#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{BK}}}
{css}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}" data-fps="30">
{els}
</div><script>const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["main"] = tl;</script></body></html>'''
def project(name, title, DUR, els, js, css="", extra=()):
    P = f"{D}/{name}"; os.makedirs(f"{P}/assets", exist_ok=True); os.makedirs(f"{P}/renders", exist_ok=True)
    for f in ["gsap.min.js", "Anton-Regular.ttf", "Montserrat-Variable.ttf", "logo.png", "logo_outline.png"] + list(extra):
        src = f if os.path.isabs(f) else f"{D}/assets/{f}"; shutil.copy(src, f"{P}/assets/{os.path.basename(f)}")
    open(f"{P}/index.html", "w").write(HEAD.format(W=W, H=H, BK=BK, title=title, DUR=DUR, css=css, els="\n".join("  " + e for e in els), js="\n".join(js)))
class C:
    def __init__(s): s.els = []; s.js = []; s.tr = 0
    def el(s, h, a, d):
        s.tr += 1; s.els.append(h.replace("§", f'class="clip" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="{s.tr}"', 1))
    def A(s, x): s.js.append(x)

# ===== 1) TEXTO NA BATIDA =====
M1 = 102.237 - 0.25; g = grid(M1)
WORDS = ["VALEU,", "2026!", "CADA", "TREINO.", "CADA", "GOTA", "DE SUOR", "VALEU", "A PENA.", "BORA,", "2027!"]
PAL = [(BK, OR), (OR, BK), (WH, BK), (BK, WH), (OR, WH), (BK, OR), (WH, OR), (OR, BK), (BK, WH), (WH, BK), (OR, WH)]
c = C(); times = [g[2 * k] for k in range(len(WORDS))]; END = g[2 * len(WORDS)]; DUR1 = round(END + 2.2, 2)
for k, (w, t) in enumerate(zip(WORDS, times)):
    bg, fg = PAL[k]; e = times[k + 1] if k + 1 < len(times) else END
    fs = 300 if len(w) <= 6 else 230
    c.el(f'<div id="bg{k}" § style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;background:{bg}"></div>', t, e - t)
    c.el(f'<div id="w{k}" § style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:{fs}px;line-height:1;color:{fg};padding:.2em 0 .12em;box-sizing:border-box">{w}</div>', t, e - t)
    c.A(f'tl.fromTo("#w{k}",{{scale:1.35,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.out"}},{t:.3f});')
    c.A(f'tl.to("#w{k}",{{scale:1.06,duration:{max(e - t - 0.16, 0.1):.2f},ease:"none"}},{t + 0.16:.3f});')
c.el(f'<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:340px;top:420px;width:400px;height:auto;opacity:0"/>', END, DUR1 - END)
c.A(f'tl.fromTo("#lg",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(2.2)"}},{END:.3f});')
c.el(f'<div id="ft" § style="position:absolute;left:0;width:{W}px;top:820px;text-align:center;font-family:Montserrat;font-weight:800;font-size:48px;letter-spacing:6px;color:{WH};opacity:0">FAMÍLIA CT FIRE</div>', END, DUR1 - END)
c.A(f'tl.fromTo("#ft",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},{END + 0.3:.3f});')
project("m1_texto", "CT FIRE · valeu 2026", DUR1, c.els, c.js)

# ===== 2) LOGO ANIMADO =====
M2 = 96.0; g2 = grid(M2); DROP = [b for b in g2 if b >= 102 - M2 - 0.05][0]; DUR2 = round(DROP + 3.2, 2)
c = C()
LW = 560; LH = round(2410 * LW / 2831); LX = (W - LW) // 2; LY = 300
c.el(f'<div id="glow" § style="position:absolute;left:{W//2-450}px;top:{LY+LH//2-450}px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(255,90,0,.35),rgba(255,90,0,0) 65%);opacity:0"></div>', 0, DUR2)
c.el(f'<img id="ol" § src="assets/logo_outline.png" alt="" style="position:absolute;left:{LX}px;top:{LY}px;width:{LW}px;height:{LH}px;opacity:1;-webkit-mask-image:conic-gradient(from 0deg,#000 var(--p,0%),transparent var(--p,0%));mask-image:conic-gradient(from 0deg,#000 var(--p,0%),transparent var(--p,0%))"/>', 0, DUR2)
c.A('tl.fromTo("#ol",{"--p":"0%"},{"--p":"100%",duration:3.2,ease:"power1.inOut"},0.3);')
c.el(f'<img id="fill" § src="assets/logo.png" alt="" style="position:absolute;left:{LX}px;top:{LY}px;width:{LW}px;height:{LH}px;opacity:0;transform-origin:50% 100%"/>', 0, DUR2)
c.A(f'tl.fromTo("#fill",{{opacity:0,clipPath:"inset(100% 0% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:1.6,ease:"power2.inOut"}},3.4);')
c.A(f'tl.to("#ol",{{opacity:0,duration:0.5}},{4.8:.2f});')
c.A(f'tl.to("#fill",{{y:-60,scaleY:1.04,duration:0.18,ease:"power2.out"}},{DROP - 0.18:.3f});')
c.A(f'tl.to("#fill",{{y:0,scaleY:1,duration:0.5,ease:"bounce.out"}},{DROP:.3f});')
c.A(f'tl.fromTo("#glow",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.6,ease:"expo.out"}},{DROP:.3f});')
c.el(f'<div id="t2" § style="position:absolute;left:0;width:{W}px;top:{LY+LH+90}px;text-align:center;font-family:Anton;font-size:110px;line-height:1;color:{WH};opacity:0;padding:.2em 0 .12em;margin-top:-.2em">2027 <span style="color:{OR}">COMEÇA AQUI</span></div>', DROP, DUR2 - DROP)
c.A(f'tl.fromTo("#t2",{{opacity:0,y:40,clipPath:"inset(0% 0% 100% 0%)"}},{{opacity:1,y:0,clipPath:"inset(0% 0% 0% 0%)",duration:0.45,ease:"expo.out"}},{DROP + 0.35:.3f});')
project("m2_logo", "CT FIRE · logo 2027", DUR2, c.els, c.js)

# ===== 3) OFERTA =====
M3 = 102.237 - 0.3; g3 = grid(M3); DUR3 = 9.5
c = C(); bgimg = f"{D}/assets/IMG_8688_r.jpg"
c.el('<img id="bgi" § src="assets/IMG_8688_r.jpg" alt="" style="position:absolute;left:0;top:-285px;width:1080px;height:1920px;object-fit:cover;filter:brightness(.38) saturate(.7)"/>', 0, DUR3)
c.A(f'tl.fromTo("#bgi",{{scale:1.12}},{{scale:1,duration:{DUR3},ease:"none"}},0);')
c.el(f'<div id="o1" § style="position:absolute;left:0;width:{W}px;top:150px;text-align:center;font-family:Montserrat;font-weight:800;font-size:44px;letter-spacing:12px;color:{OR};opacity:0">COMECE 2027 NO</div>', 0, DUR3)
c.el(f'<div id="o2" § style="position:absolute;left:0;width:{W}px;top:220px;text-align:center;font-family:Anton;font-size:150px;line-height:1;color:{WH};opacity:0;padding:.2em 0 .12em;margin-top:-.2em">PLANO ANUAL</div>', 0, DUR3)
c.A(f'tl.fromTo("#o1",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{g3[0]:.3f});')
c.A(f'tl.fromTo("#o2",{{opacity:0,x:-500}},{{opacity:1,x:0,duration:0.4,ease:"expo.out"}},{g3[2]:.3f});')
c.el(f'<div id="o3" § style="position:absolute;left:0;width:{W}px;top:470px;text-align:center;font-family:Montserrat;font-weight:700;font-size:56px;color:{WH};opacity:0">TREINE <b style="font-weight:900">12 MESES</b></div>', 0, DUR3)
c.A(f'tl.fromTo("#o3",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{g3[6]:.3f});')
c.el(f'<div id="o4" § style="position:absolute;left:0;width:{W}px;top:560px;text-align:center;font-family:Anton;font-size:240px;line-height:1;color:{WH};opacity:0;padding:.2em 0 .12em;margin-top:-.2em">PAGUE <span id="n12" style="display:inline-block;position:relative">12<span id="strike" style="position:absolute;left:-6%;top:48%;width:112%;height:16px;background:{OR};transform-origin:0 50%"></span></span></div>', 0, DUR3)
c.A(f'tl.fromTo("#o4",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out"}},{g3[8]:.3f});')
c.A(f'tl.fromTo("#strike",{{scaleX:0}},{{scaleX:1,duration:0.25,ease:"power3.out"}},{g3[11]:.3f});')
c.A(f'tl.to("#n12",{{y:160,opacity:0,rotation:-12,duration:0.35,ease:"power3.in"}},{g3[13]:.3f});')
c.el(f'<div id="o5" § style="position:absolute;left:0;width:{W}px;top:560px;text-align:center;font-family:Anton;font-size:240px;line-height:1;color:{OR};opacity:0;padding:.2em 0 .12em;margin-top:-.2em;text-shadow:0 0 60px rgba(255,90,0,.6)"><span style="color:{WH}">PAGUE</span> 6</div>', 0, DUR3)
c.A(f'tl.to("#o4",{{opacity:0,duration:0.05}},{g3[14]:.3f});')
c.A(f'tl.fromTo("#o5",{{opacity:0,y:-160}},{{opacity:1,y:0,duration:0.4,ease:"bounce.out"}},{g3[14]:.3f});')
c.el(f'<div id="o6" § style="position:absolute;left:0;width:{W}px;top:880px;text-align:center;font-family:Montserrat;font-weight:800;font-size:52px;color:{WH};opacity:0">1 + 5x de <span style="color:{OR}">R$138</span> no cartão</div>', 0, DUR3)
c.A(f'tl.fromTo("#o6",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{g3[17]:.3f});')
c.el(f'<div id="btn" § style="position:absolute;left:190px;width:700px;top:1030px;height:130px;border-radius:65px;background:{OR};color:{WH};text-align:center;font-family:Anton;font-size:70px;line-height:130px;opacity:0;box-shadow:0 0 50px rgba(255,90,0,.6)">GARANTA NA RECEPÇÃO</div>', 0, DUR3)
c.A(f'tl.fromTo("#btn",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2.4)"}},{g3[19]:.3f});')
k = 21
while g3[k] < DUR3 - 0.4:
    c.A(f'tl.fromTo("#btn",{{scale:1.08}},{{scale:1,duration:0.3,ease:"power2.out",immediateRender:false}},{g3[k]:.3f});'); k += 2
c.el(f'<img id="lg3" § src="assets/logo.png" alt="" style="position:absolute;left:470px;top:1210px;width:140px;height:auto;opacity:0"/>', 0, DUR3)
c.A(f'tl.fromTo("#lg3",{{opacity:0}},{{opacity:1,duration:0.4}},{g3[19]:.3f});')
project("m3_oferta", "CT FIRE · plano anual 2027", DUR3, c.els, c.js, extra=[bgimg])
print("DUR", DUR1, DUR2, DUR3, "drop2", DROP)
open(f"{D}/meta.txt", "w").write(f"{M1} {DUR1}\n{M2} {DUR2}\n{M3} {DUR3}\n")
