import os, shutil, subprocess
B = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; D = f"{B}/ano/m5_dinamico"
W, H = 1080, 1350; OR = "#FF5A00"; WH = "#FFFFFF"; BK = "#0B0B0B"; DUR = 24.0
S = [0, 3.45, 6.55, 8.95, 12.25, 15.9, 19.8, 22.3, 24.0]
os.makedirs(f"{D}/assets", exist_ok=True); os.makedirs(f"{D}/renders", exist_ok=True); os.makedirs(f"{D}/pieces", exist_ok=True)
# ---------- fundo ----------
def cuts(a, b, clips, br):
    n = len(clips); step = (b - a) / n
    return [(f, ss, a + i * step, a + (i + 1) * step, br) for i, (f, ss) in enumerate(clips)]
PL = []
PL += cuts(S[0], S[1], [("costas/src/IMG_8648.mp4", 7.0), ("arnaldo/src/IMG_8580.mov", 0.8), ("costas/src/IMG_8647.mp4", 7.0), ("luciana/src/v3.mov", 1.0), ("gaby/src/IMG_8562.mp4", 1.0)], 0.5)
PL += [("natal/src/IMG_8680.MOV", 0.2, S[1], S[2], 0.4), (None, 0, S[2], S[3], 0)]
PL += [("natal/src/IMG_8681.MOV", 0.3, S[3], S[4], 0.35)]
PL += cuts(S[4], S[5], [("costas/src/IMG_8646.mp4", 7.0), ("cap4/src/IMG_8573.mp4", 1.0), ("motiv/src/IMG_8392.mp4", 1.0)], 0.4)
PL += [(None, 0, S[5], S[8], 0)]
lst = []
for k, (f, ss, a, b, br) in enumerate(PL):
    n = round(b * 30) - round(a * 30); o = f"{D}/pieces/p{k:02d}.mp4"
    if f is None: cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x0B0B0B:s={W}x{H}:r=30", "-frames:v", str(n)]
    else:
        vf = (f"trim={ss}:{ss + n / 30 + 0.3},setpts=PTS-STARTPTS,fps=30,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              f"zoompan=z='1.0+0.08*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps=30,eq=saturation=0.7:contrast=1.12,colorchannelmixer=rr={br}:gg={br}:bb={br}")
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{B}/{f}", "-vf", vf, "-an", "-frames:v", str(n)]
    subprocess.run(cmd + ["-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", o], check=True); lst.append(f"file '{o}'")
open(f"{D}/pieces/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-vf", "setpts=N/30/TB",
                "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", f"{D}/assets/plate.mp4"], check=True)
for f in ["gsap.min.js", "Anton-Regular.ttf", "Montserrat-Variable.ttf", "logo.png"]: shutil.copy(f"{B}/ano/assets/{f}", f"{D}/assets/{f}")
# ---------- animação ----------
els = []; js = []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
A = js.append
TX = f"position:absolute;left:0;width:{W}px;text-align:center;line-height:1;opacity:0"
BIG = f"{TX};font-family:Anton;color:{WH};padding:.2em 0 .12em;margin-top:-.2em"
def slam(sel, t, s0=2.4): A(f'tl.fromTo("{sel}",{{opacity:0,scale:{s0},filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.24,ease:"power4.in"}},{t:.3f});')
def up(sel, t, dy=40): A(f'tl.fromTo("{sel}",{{opacity:0,y:{dy}}},{{opacity:1,y:0,duration:0.32,ease:"back.out(2.2)"}},{t:.3f});')
def shake(sel, t, a=16):
    for k, (x, y) in enumerate([(a, -a * .6), (-a * .8, a * .5), (a * .5, a * .3), (0, 0)]): A(f'tl.set("{sel}",{{x:{x:.0f},y:{y:.0f}}},{t + k * 0.035:.3f});')
def out(sel, t): A(f'tl.to("{sel}",{{opacity:0,scale:1.25,filter:"blur(10px)",duration:0.18,ease:"power2.in"}},{t - 0.18:.3f});')
def pill(id_, top, txt, s, d, style):
    el(f'<div id="{id_}" § style="position:absolute;left:240px;width:600px;top:{top}px;padding:20px 0 16px;border-radius:50px;text-align:center;font-family:Anton;font-size:80px;line-height:1;opacity:0;{style}">{txt}</div>', s, d)
def stamp(id_, top, s, d):
    el(f'<div id="{id_}" § style="position:absolute;left:220px;width:640px;top:{top}px;padding:18px 0 12px;border:10px solid {OR};border-radius:20px;text-align:center;font-family:Anton;font-size:120px;line-height:1;color:{OR};opacity:0">FECHADO</div>', s, d)
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover"></video>', 0, DUR)
# S0 — título palavra a palavra
s, e = S[0], S[1]
for k, (w, t, c) in enumerate([("HORÁRIO", 0.45, WH), ("DE FIM", 1.2, WH), ("DE ANO", 1.9, OR)]):
    el(f'<div id="h{k}" § style="{BIG};top:{380 + k * 200}px;font-size:200px;color:{c}">{w}</div>', s, e - s); slam(f"#h{k}", t); shake(f"#h{k}", t + 0.24, 10)
el(f'<img id="lg0" § src="assets/logo.png" alt="" style="position:absolute;left:470px;top:150px;width:140px;height:auto;opacity:0"/>', s, e - s); up("#lg0", 0.2, 20)
for x in ("#h0", "#h1", "#h2", "#lg0"): out(x, e)
# S1 — 24/12
s, e = S[1], S[2]
el(f'<div id="a1" § style="{TX};top:300px;font-family:Montserrat;font-weight:800;font-size:42px;letter-spacing:7px;color:{OR}">QUINTA · VÉSPERA DE NATAL</div>', s, e - s); up("#a1", s + 0.05, 20)
el(f'<div id="a2" § style="{BIG};top:400px;font-size:340px">24/12</div>', s, e - s); slam("#a2", s + 0.15); shake("#a2", s + 0.39)
pill("a3", 820, "6H ÀS 12H", s, e - s, f"background:{OR};color:{WH};box-shadow:0 0 50px rgba(255,90,0,.6)"); up("#a3", 5.3)
for x in ("#a1", "#a2", "#a3"): out(x, e)
# S2 — 25/12 fechado
s, e = S[2], S[3]
el(f'<div id="b1" § style="{TX};top:300px;font-family:Montserrat;font-weight:800;font-size:50px;letter-spacing:14px;color:#BDBDBD">SEXTA · NATAL</div>', s, e - s); up("#b1", s + 0.05, 20)
el(f'<div id="b2" § style="{BIG};top:400px;font-size:340px;color:#8a8a8a">25/12</div>', s, e - s); slam("#b2", s + 0.15)
stamp("b3", 800, s, e - s); A(f'tl.fromTo("#b3",{{opacity:0,scale:3,rotation:-25}},{{opacity:1,scale:1,rotation:-8,duration:0.25,ease:"power4.in"}},{7.75:.3f});'); shake("#plate", 8.0, 14)
for x in ("#b1", "#b2", "#b3"): out(x, e)
# S3 — 26/12
s, e = S[3], S[4]
el(f'<div id="c1" § style="{TX};top:300px;font-family:Montserrat;font-weight:800;font-size:50px;letter-spacing:14px;color:{OR}">SÁBADO</div>', s, e - s); up("#c1", s + 0.05, 20)
el(f'<div id="c2" § style="{BIG};top:400px;font-size:340px">26/12</div>', s, e - s); slam("#c2", s + 0.15); shake("#c2", s + 0.39)
pill("c3", 820, "8H ÀS 14H", s, e - s, f"background:{OR};color:{WH};box-shadow:0 0 50px rgba(255,90,0,.6)"); up("#c3", 10.9)
for x in ("#c1", "#c2", "#c3"): out(x, e)
# S4 — 28, 29 e 30 abertos
s, e = S[4], S[5]
el(f'<div id="d0" § style="{TX};top:250px;font-family:Montserrat;font-weight:800;font-size:54px;letter-spacing:14px;color:{OR}">ABERTO</div>', s, e - s); up("#d0", s + 0.05, 20)
for k, (n, t) in enumerate([("28", 13.2), ("29", 13.95), ("30", 14.65)]):
    el(f'<div id="d{k+1}" § style="position:absolute;left:{90 + k * 310}px;top:420px;width:280px;text-align:center;font-family:Anton;font-size:250px;line-height:1;color:{WH if k != 2 else OR};opacity:0;padding:.2em 0 .12em;margin-top:-.2em">{n}</div>', s, e - s)
    slam(f"#d{k+1}", t); shake(f"#d{k+1}", t + 0.24, 10)
el(f'<div id="d4" § style="{BIG};top:780px;font-size:110px">DE DEZEMBRO</div>', s, e - s); up("#d4", 15.1)
for x in ("#d0", "#d1", "#d2", "#d3", "#d4"): out(x, e)
# S5 — 31, 01 e 02 fechados
s, e = S[5], S[6]
el(f'<div id="f0" § style="{TX};top:200px;font-family:Montserrat;font-weight:800;font-size:54px;letter-spacing:14px;color:#BDBDBD">ANO NOVO</div>', s, e - s); up("#f0", s + 0.05, 20)
for k, (n, t) in enumerate([("31/12", 16.9), ("01/01", 17.9), ("02/01", 18.5)]):
    el(f'<div id="f{k+1}" § style="{BIG};top:{300 + k * 200}px;font-size:190px;color:#9a9a9a">{n}</div>', s, e - s)
    A(f'tl.fromTo("#f{k+1}",{{opacity:0,rotationX:-90}},{{opacity:1,rotationX:0,duration:0.35,ease:"back.out(1.8)"}},{t:.3f});')
stamp("f4", 950, s, e - s); A(f'tl.fromTo("#f4",{{opacity:0,scale:3,rotation:-25}},{{opacity:1,scale:1,rotation:-8,duration:0.25,ease:"power4.in"}},{18.9:.3f});'); shake("#plate", 19.15, 14)
for x in ("#f0", "#f1", "#f2", "#f3", "#f4"): out(x, e)
# S6 — 04/01 voltamos
s, e = S[6], S[7]
el(f'<div id="g0" § style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;background:{OR};opacity:0"></div>', s, e - s)
A(f'tl.fromTo("#g0",{{opacity:1,clipPath:"inset(100% 0% 0% 0%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:0.35,ease:"expo.out"}},{s:.3f});')
el(f'<div id="g1" § style="{TX};top:300px;font-family:Montserrat;font-weight:800;font-size:54px;letter-spacing:14px;color:{BK}">SEGUNDA</div>', s, e - s); up("#g1", s + 0.3, 20)
el(f'<div id="g2" § style="{BIG};top:390px;font-size:360px;color:{WH}">04/01</div>', s, e - s); slam("#g2", s + 0.4); shake("#g2", s + 0.64, 18)
el(f'<div id="g3" § style="{BIG};top:820px;font-size:120px;color:{BK}">VOLTAMOS!</div>', s, e - s); up("#g3", 21.0)
for x in ("#g1", "#g2", "#g3"): out(x, e)
A(f'tl.to("#g0",{{opacity:0,duration:0.2}},{e - 0.2:.3f});')
# S7 — boas festas
s, e = S[7], S[8]
el(f'<div id="k1" § style="{BIG};top:380px;font-size:150px;line-height:1.05">BOAS FESTAS,<br><span style="color:{OR}">FAMÍLIA CT FIRE!</span></div>', s, e - s)
A(f'tl.fromTo("#k1",{{opacity:0,scale:1.4,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.35,ease:"power4.out"}},{s + 0.05:.3f});')
el('<img id="lg9" § src="assets/logo.png" alt="" style="position:absolute;left:440px;top:820px;width:200px;height:auto;opacity:0"/>', s, e - s); up("#lg9", s + 0.5, 20)
# flashes nas trocas
el(f'<div id="fl" data-layout-ignore § style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;background:#fff;opacity:0"></div>', 0, DUR)
for k, t in enumerate(S[1:-1]):
    A(f'tl.fromTo("#fl",{{opacity:0}},{{opacity:0.7,duration:0.03,ease:"none",immediateRender:{"true" if k == 0 else "false"}}},{t - 0.03:.3f});')
    A(f'tl.fromTo("#fl",{{opacity:0.7}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t:.3f});')
page = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<title>CT FIRE · horário de fim de ano (dinâmico)</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:{BK}}}#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{BK};perspective:1200px}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}" data-fps="30">
{chr(10).join("  " + e for e in els)}
</div><script>const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;</script></body></html>'''
open(f"{D}/index.html", "w").write(page); print("ok")
