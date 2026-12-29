import json, re, sys
D = sys.argv[1]; P = json.load(open(f"{D}/plan.json")); DUR = P["dur"]; SE = P["speech_end"]; caps = P["caps"]
OR = "#FF5A00"
def wt(word, after=0.0):
    for c in caps:
        if c[0] >= after and c[2].lower().strip(",.?!") == word.lower(): return c[0]
    raise KeyError(word)
t_ct = wt("CT"); t_2027 = wt("2027"); t_com = wt("com", t_2027); t_ganha = wt("ganha"); t_pres = wt("presente")
t_mel = wt("Melhorar"); t_cond = wt("condicionamento"); t_transf = wt("transformar"); t_ag = wt("agende")
C1 = (t_ct - 0.05, P["tags"]["C"][0]); C2 = (t_ganha - 0.05, P["tags"]["D"][0]); C3 = (t_mel - 0.05, P["tags"]["E"][0]); C4 = (t_ag - 0.05, DUR)
CARDS = [C1, C2, C3, C4]
def in_card(t): return any(a - 0.02 <= t < b for a, b in CARDS)
els = []; js = []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
A = js.append
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
# legendas (só nas partes com rosto)
KEY = {"6", "12", "2027", "ct", "fire", "seis", "meses", "inteiro?"}
ws = [c for c in caps if not in_card(c[0])]
groups = []; cur = []
for w in ws:
    if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.3): groups.append(cur); cur = []
    cur.append(w)
    if re.search(r"[.!?,]$", w[2]): groups.append(cur); cur = []
if cur: groups.append(cur)
for k, g in enumerate(groups):
    s = g[0][0] - 0.03; e = groups[k + 1][0][0] - 0.03 if k + 1 < len(groups) else g[-1][1] + 0.4
    e = min(e, g[-1][1] + 0.5)
    for a, b in CARDS:
        if s < a < e: e = a
    html = " ".join(f'<span style="color:{OR}">{w[2].lower().strip(".,")}</span>' if w[2].lower().strip(".,") in KEY else w[2].lower().strip(".,") for w in g)
    el(f'<div id="c{k}" data-cap § style="position:absolute;left:80px;width:920px;top:1390px;text-align:center;font-family:Montserrat;font-weight:800;font-size:66px;line-height:1.12;color:#fff;-webkit-text-stroke:8px rgba(0,0,0,.6);paint-order:stroke fill;text-shadow:0 3px 14px rgba(0,0,0,.5);opacity:0">{html}</div>', s, e - s)
    A(f'tl.fromTo("#c{k}",{{opacity:0,y:16,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.14,ease:"back.out(2)"}},{s:.3f});')
# ---------- cartelas de motion ----------
BG = 'background:radial-gradient(ellipse 900px 1100px at 50% 45%,#2a1203 0%,#0b0b0b 62%)'
def card(cid, a, b, inner):
    el(f'<div id="{cid}" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;{BG};overflow:hidden">{inner}</div>', a, b - a)
    A(f'tl.fromTo("#{cid}",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 0% 0)",duration:0.22,ease:"power3.out"}},{a:.3f});')
    if b < DUR - 0.01: A(f'tl.to("#{cid}",{{clipPath:"inset(100% 0 0 0)",duration:0.16,ease:"power2.in"}},{b - 0.16:.3f});')
STRIPE = lambda i, y: f'<div style="position:absolute;left:-200px;top:{y}px;width:1500px;height:26px;transform:rotate(-8deg)"><div id="st{i}" style="width:1500px;height:26px;background:{OR};opacity:.9"></div></div>'
# C1: CT FIRE preparou ... 2027 com tudo
a, b = C1
card("k1", a, b, STRIPE(1, 360) +
     '<img id="k1l" src="assets/logo.png" alt="" style="position:absolute;left:390px;top:520px;width:300px;height:auto"/>'
     f'<div id="k1a" style="position:absolute;left:0;width:1080px;top:880px;text-align:center;font-family:Montserrat;font-weight:800;font-size:52px;letter-spacing:6px;color:#fff">PREPAROU PRA VOCÊ</div>'
     f'<div id="k1b" style="position:absolute;left:0;width:1080px;top:950px;text-align:center;font-family:Anton;font-size:330px;line-height:1;color:{OR}">2027</div>'
     f'<div id="k1c" style="position:absolute;left:0;width:1080px;top:1300px;text-align:center;font-family:Anton;font-size:150px;line-height:1;color:#fff">COM TUDO</div>')
A(f'tl.fromTo("#st1",{{x:-1300}},{{x:0,duration:0.35,ease:"power3.out"}},{a + 0.05:.3f});')
A(f'tl.fromTo("#k1l",{{opacity:0,scale:0.6,rotation:-12}},{{opacity:1,scale:1,rotation:0,duration:0.4,ease:"back.out(2)"}},{a + 0.1:.3f});')
A(f'tl.fromTo("#k1a",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.25,ease:"power2.out"}},{a + 0.35:.3f});')
A(f'tl.fromTo("#k1b",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out"}},{t_2027 - 0.05:.3f});')
A(f'tl.fromTo("#k1c",{{opacity:0,y:80}},{{opacity:1,y:0,duration:0.25,ease:"back.out(2)"}},{t_com - 0.05:.3f});')
# C2: +6 meses de presente = 12
a, b = C2
card("k2", a, b, STRIPE(2, 300) +
     f'<div id="k2a" style="position:absolute;left:0;width:1080px;top:560px;text-align:center;font-family:Anton;font-size:120px;line-height:1;color:#fff">6 MESES</div>'
     f'<div id="k2b" style="position:absolute;left:0;width:1080px;top:720px;text-align:center;font-family:Anton;font-size:300px;line-height:1;color:{OR}">+6</div>'
     f'<div id="k2c" style="position:absolute;left:190px;width:700px;top:1060px;text-align:center;font-family:Montserrat;font-weight:900;font-size:62px;color:#0b0b0b;background:#fff;padding:14px 0;border-radius:14px">DE PRESENTE 🎁</div>'
     f'<div id="k2d" style="position:absolute;left:0;width:1080px;top:1230px;text-align:center;font-family:Anton;font-size:110px;line-height:1;color:#fff">= 12 MESES</div>')
A(f'tl.fromTo("#st2",{{x:1300}},{{x:0,duration:0.35,ease:"power3.out"}},{a + 0.05:.3f});')
A(f'tl.fromTo("#k2a",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{a + 0.08:.3f});')
A(f'tl.fromTo("#k2b",{{opacity:0,scale:0.3}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2.5)"}},{a + 0.25:.3f});')
A(f'tl.fromTo("#k2c",{{opacity:0,scale:0.7,rotation:-4}},{{opacity:1,scale:1,rotation:-2,duration:0.3,ease:"back.out(3)"}},{t_pres - 0.1:.3f});')
A(f'tl.fromTo("#k2d",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.25,ease:"power3.out"}},{t_pres + 0.35:.3f});')
# C3: checklist
a, b = C3
items = [("SAÚDE", a + 0.15), ("CONDICIONAMENTO", t_cond - 0.05), ("TRANSFORMAÇÃO", t_transf - 0.05)]
inner = STRIPE(3, 280) + f'<div id="k3h" style="position:absolute;left:110px;top:520px;font-family:Anton;font-size:140px;line-height:1;color:#fff"><span style="color:{OR}">12 MESES</span> PRA</div>'
for i, (txt, tt) in enumerate(items):
    inner += (f'<div id="k3i{i}" style="position:absolute;left:110px;top:{760 + i * 200}px;height:150px;display:flex;align-items:center;gap:36px">'
              f'<div style="width:120px;height:120px;border-radius:24px;background:{OR};display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:900;font-size:84px;color:#fff">✓</div>'
              f'<div style="font-family:Anton;font-size:{104 if len(txt) > 10 else 120}px;color:#fff;line-height:1">{txt}</div></div>')
card("k3", a, b, inner)
A(f'tl.fromTo("#st3",{{x:-1300}},{{x:0,duration:0.35,ease:"power3.out"}},{a + 0.05:.3f});')
A(f'tl.fromTo("#k3h",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.25,ease:"power3.out"}},{a + 0.05:.3f});')
for i, (txt, tt) in enumerate(items):
    A(f'tl.fromTo("#k3i{i}",{{opacity:0,x:-120}},{{opacity:1,x:0,duration:0.25,ease:"back.out(2)"}},{tt:.3f});')
# C4: CTA final
a, b = C4
card("k4", a, b, STRIPE(4, 330) +
     f'<div id="k4a" style="position:absolute;left:0;width:1080px;top:560px;text-align:center;font-family:Montserrat;font-weight:800;font-size:64px;letter-spacing:4px;color:#fff">AGENDE SUA</div>'
     f'<div id="k4b" style="position:absolute;left:0;width:1080px;top:650px;text-align:center;font-family:Anton;font-size:190px;line-height:.95;color:{OR}">AULA<br/>EXPERIMENTAL</div>'
     f'<div id="k4c" style="position:absolute;left:290px;width:500px;top:1060px;text-align:center;font-family:Montserrat;font-weight:900;font-size:50px;color:#0b0b0b;background:#fff;padding:16px 0;border-radius:60px">CLIQUE AQUI</div>'
     f'<div id="k4d" style="position:absolute;left:0;width:1080px;top:1170px;text-align:center;font-family:Anton;font-size:140px;color:{OR}">↓</div>'
     '<img id="k4l" src="assets/logo.png" alt="" style="position:absolute;left:440px;top:1400px;width:200px;height:auto"/>'
     '<div id="k4e" style="position:absolute;left:0;width:1080px;top:1620px;text-align:center;font-family:Montserrat;font-weight:700;font-size:36px;letter-spacing:3px;color:#fff;opacity:.85">IMIRIM · ZONA NORTE · SP</div>')
A(f'tl.fromTo("#st4",{{x:1300}},{{x:0,duration:0.35,ease:"power3.out"}},{a + 0.05:.3f});')
A(f'tl.fromTo("#k4a",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:0.22}},{a + 0.08:.3f});')
A(f'tl.fromTo("#k4b",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.35,ease:"power4.out"}},{a + 0.2:.3f});')
A(f'tl.fromTo("#k4c",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(3)"}},{a + 0.7:.3f});')
A(f'tl.fromTo("#k4d",{{y:0}},{{y:40,duration:0.4,ease:"sine.inOut",yoyo:true,repeat:{int((b - a - 1.0) / 0.4)}}},{a + 1.0:.3f});')
A(f'tl.fromTo("#k4l",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2)"}},{a + 1.0:.3f});')
A(f'tl.fromTo("#k4e",{{opacity:0}},{{opacity:0.85,duration:0.4}},{a + 1.3:.3f});')
page = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Criativo 1 · 6 + 6 meses · CT FIRE</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:Emoji;src:url("assets/NotoColorEmoji.ttf")}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
[data-cap],#k2c{{font-family:Montserrat,Emoji}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join("  " + e for e in els)}
</div><script>const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;</script></body></html>'''
open(f"{D}/proj/index.html", "w").write(page); print("ok groups", len(groups), "cards", CARDS)
