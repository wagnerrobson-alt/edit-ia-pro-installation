import json, os, re, sys
PROJ = os.path.abspath(sys.argv[1]); P = json.load(open(sys.argv[2]))
DUR = P["dur"]; S = P["segs"]; OR = "#FF5A00"; WH = "#FFFFFF"; BK = "#0B0B0B"
els, js = [], []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
def A(x): js.append(x)
def W(i, word, n=0): return [w for w in S[i]["words"] if w[2].startswith(word)][n][0]
def st(i): return S[i]["start"]
def en(i): return S[i]["start"] + S[i]["dur"]
def pop(sel, t, dy=40, ease="back.out(2.4)", d=0.32): A(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},scale:0.6}},{{opacity:1,y:0,scale:1,duration:{d},ease:"{ease}"}},{t:.3f});')
def slam(sel, t): A(f'tl.fromTo("{sel}",{{opacity:0,scale:2.4,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.26,ease:"power4.in"}},{t:.3f});')
def out(sel, t, d=0.18): A(f'tl.fromTo("{sel}",{{opacity:1}},{{opacity:0,duration:{d},ease:"power2.in",immediateRender:false}},{t-d:.3f});')
def shake(sel, t, a=12):
    for k, (x, y) in enumerate([(a, -a*.6), (-a*.8, a*.5), (a*.5, a*.3), (0, 0)]): A(f'tl.set("{sel}",{{x:{x:.0f},y:{y:.0f}}},{t+k*0.035:.3f});')
def punch(t, s=1.07): A(f'tl.fromTo("#plate",{{scale:{s}}},{{scale:1,duration:0.4,ease:"power3.out",immediateRender:false}},{t:.3f});')
TXT = "position:absolute;left:0;width:1080px;text-align:center;line-height:1;opacity:0;white-space:nowrap"
STK = "-webkit-text-stroke:8px #0b0b0b;paint-order:stroke fill"
EMO = "font-family:'Noto Color Emoji';position:absolute;opacity:0;line-height:1"
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;transform-origin:50% 28%"></video>', 0, DUR)
# entrada em cada corte
for i in range(1, len(S) - 1): punch(st(i), 1.06)
el('<div id="vg" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(0,0,0,.45) 75%,rgba(0,0,0,.55));pointer-events:none"></div>', 0, en(6))

# ===== 1) 6 + 6 = ?  (pergunta + Arnaldo pensando) =====
a0 = W(0, "6"); a1 = W(0, "mais"); a2 = W(0, "6?"); doze = W(1, "Doze")
eq = [("q6a", "6", WH, a0), ("qpl", "+", OR, a1), ("q6b", "6", WH, a2), ("qeq", "=", OR, a2 + 0.2)]
xs = [250, 395, 540, 685]
for (id_, ch, c, t), x in zip(eq, xs):
    el(f'<div id="{id_}" § style="position:absolute;left:{x-70}px;top:1080px;width:140px;text-align:center;font-family:Anton;font-size:190px;line-height:1;color:{c};{STK};opacity:0">{ch}</div>', t, en(1) - t)
    pop(f"#{id_}", t, 60)
el(f'<div id="qq" § style="position:absolute;left:760px;top:1080px;width:160px;text-align:center;font-family:Anton;font-size:190px;line-height:1;color:{OR};{STK};opacity:0">?</div>', a2 + 0.35, doze - a2 - 0.35)
pop("#qq", a2 + 0.35, 60)
A(f'tl.to("#qq",{{rotation:14,duration:0.35,yoyo:true,repeat:{int((doze-a2-0.8)/0.35)},ease:"sine.inOut"}},{a2+0.7:.3f});')
el(f'<div id="q12" § style="position:absolute;left:740px;top:1080px;width:220px;text-align:center;font-family:Anton;font-size:190px;line-height:1;color:{OR};{STK};opacity:0;text-shadow:0 0 50px rgba(255,90,0,.8)">12</div>', doze, en(1) - doze)
slam("#q12", doze); shake("#q12", doze + 0.26); punch(doze + 0.26, 1.09)
# barra "calculando..."
b0 = st(1) + 0.1
el(f'<div id="bar" § style="position:absolute;left:240px;top:1300px;width:600px;height:26px;border-radius:13px;background:rgba(255,255,255,.18);overflow:hidden;opacity:0"><div id="barf" style="width:100%;height:100%;background:{OR};transform-origin:0 50%"></div></div>', b0, doze - b0 + 0.6)
el(f'<div id="barl" § style="position:absolute;left:240px;top:1250px;width:600px;font-family:Montserrat;font-weight:800;font-size:34px;letter-spacing:6px;color:#fff;opacity:0">CALCULANDO…</div>', b0, doze - b0)
pop("#bar", b0, 20); pop("#barl", b0, 20)
A(f'tl.fromTo("#barf",{{scaleX:0}},{{scaleX:0.35,duration:2.2,ease:"power1.out"}},{b0+0.2:.3f});')
A(f'tl.to("#barf",{{scaleX:0.62,duration:2.5,ease:"none"}},{b0+2.4:.3f});')
A(f'tl.to("#barf",{{scaleX:0.9,duration:{doze-b0-5.0:.2f},ease:"power2.in"}},{b0+4.9:.3f});')
A(f'tl.to("#barf",{{scaleX:1,background:"#2BD46B",duration:0.15,ease:"none"}},{doze:.3f});')
out("#bar", doze + 0.6); out("#barl", doze)
el(f'<div id="ok" § style="position:absolute;left:240px;top:1250px;width:600px;font-family:Montserrat;font-weight:800;font-size:34px;letter-spacing:6px;color:#2BD46B;opacity:0">RESPOSTA: DOZE ✓</div>', doze, 1.0)
pop("#ok", doze + 0.05, 20); out("#ok", doze + 1.0)
# emoji pensando + símbolos de conta flutuando
el(f'<div id="think" § style="{EMO};left:890px;top:640px;font-size:120px">🤔</div>', st(1) + 0.3, doze - st(1) - 0.3)
pop("#think", st(1) + 0.3, 30)
A(f'tl.to("#think",{{y:-24,rotation:-8,duration:0.7,yoyo:true,repeat:{int((doze-st(1)-1.2)/0.7)},ease:"sine.inOut"}},{st(1)+0.7:.3f});')
for k, (ch, x, y) in enumerate([("+", 70, 760), ("×", 120, 930), ("÷", 960, 900), ("=", 60, 1010)]):
    t = st(1) + 0.5 + k * 0.35
    el(f'<div id="ms{k}" data-layout-ignore § style="position:absolute;left:{x}px;top:{y}px;font-family:Anton;font-size:86px;color:rgba(255,255,255,.75);{STK};opacity:0">{ch}</div>', t, doze - t)
    pop(f"#ms{k}", t, 20)
    A(f'tl.to("#ms{k}",{{y:-60,rotation:{(-1)**k*25},duration:{doze-t-0.4:.2f},ease:"sine.inOut"}},{t+0.36:.3f});')
    out(f"#ms{k}", doze)
for s_ in ("#q6a", "#qpl", "#q6b", "#qeq", "#q12"): out(s_, en(1))

# ===== 2) 12 meses pagando 6 — calendário =====
HOLD = st(3) + 1.5; t12 = W(2, "12"); t6 = W(2, "6,"); tp = W(2, "pagando")
MES = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]
for k, m in enumerate(MES):
    x = 150 + (k % 6) * 132; y = 1090 + (k // 6) * 104; t = t12 + k * 0.04
    el(f'<div id="mo{k}" § style="position:absolute;left:{x}px;top:{y}px;width:118px;height:90px;border-radius:14px;background:#fff;color:{BK};font-family:Anton;font-size:40px;line-height:90px;text-align:center;opacity:0;box-shadow:0 8px 24px rgba(0,0,0,.4)">{m}</div>', t, HOLD - t)
    A(f'tl.fromTo("#mo{k}",{{opacity:0,y:50,rotationX:-90}},{{opacity:1,y:0,rotationX:0,duration:0.3,ease:"back.out(2)"}},{t:.3f});')
    if k >= 6:
        A(f'tl.to("#mo{k}",{{background:"{OR}",color:"#fff",scale:1.08,duration:0.18,ease:"power2.out"}},{t6+(k-6)*0.05:.3f});')
        A(f'tl.to("#mo{k}",{{scale:1,duration:0.2,ease:"power2.out"}},{t6+(k-6)*0.05+0.18:.3f});')
    out(f"#mo{k}", HOLD)
el(f'<div id="m12" § style="position:absolute;left:150px;top:1000px;width:780px;text-align:center;font-family:Anton;font-size:72px;line-height:1;color:#fff;{STK};opacity:0">12 MESES</div>', t12 + 0.1, HOLD - t12 - 0.1)
pop("#m12", t12 + 0.1, 30); punch(t12, 1.06)
A(f'tl.to("#m12",{{opacity:0,duration:0.12}},{t6-0.05:.3f});')
el(f'<div id="m6" § style="position:absolute;left:150px;top:1000px;width:780px;text-align:center;font-family:Anton;font-size:72px;line-height:1;color:#fff;{STK};opacity:0">PAGA 6 · <span style="color:{OR}">LEVA 12</span></div>', t6, HOLD - t6)
pop("#m6", t6, 30); punch(t6 + 0.1, 1.06); out("#m12", HOLD); out("#m6", HOLD)

# ===== 3) desconfiado =====
tm = W(3, "matemática"); td = W(3, "desconfiar")
A(f'tl.fromTo("#plate",{{scale:1}},{{scale:1.1,duration:{S[3]["dur"]-0.4:.2f},ease:"none",immediateRender:false}},{st(3)+0.4:.3f});')
el(f'<div id="sus" § style="{EMO};left:880px;top:620px;font-size:130px">🤨</div>', td, en(3) - td)
pop("#sus", td, 30); A(f'tl.to("#sus",{{rotation:-12,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{td+0.35:.3f});')
el(f'<div id="mat" § style="position:absolute;left:140px;top:1100px;width:800px;text-align:center;font-family:\'Permanent Marker\';font-size:110px;line-height:1.1;color:{OR};{STK};opacity:0">MATEMÁTICA?!</div>', tm, en(3) - tm)
A(f'tl.fromTo("#mat",{{opacity:0,scale:2.2,rotation:-18}},{{opacity:1,scale:1,rotation:-7,duration:0.25,ease:"power4.in"}},{tm:.3f});')
shake("#mat", tm + 0.25, 14)
out("#sus", en(3)); out("#mat", en(3))

# ===== 4) oferta: 6 + 6 = 12 · preço =====
tc = W(4, "compra"); tg = W(4, "ganha"); tpg = W(4, "pagando"); r1 = W(4, "R$138"); t5 = W(4, "5"); tcart = W(4, "cartão")
el(f'<div id="ct" § style="{TXT};top:1000px;font-family:Montserrat;font-weight:800;font-size:40px;letter-spacing:10px;color:#fff">NOVA PROMOÇÃO <span style="color:{OR}">CT FIRE</span></div>', W(4, "nova"), tc - W(4, "nova"))
pop("#ct", W(4, "nova"), 20); out("#ct", tc)
BL = "position:absolute;top:1080px;width:360px;height:150px;border-radius:24px;font-family:Anton;font-size:76px;line-height:150px;text-align:center;opacity:0;box-shadow:0 10px 36px rgba(0,0,0,.45)"
el(f'<div id="ob1" § style="{BL};left:130px;background:#fff;color:{BK}">6 MESES</div>', tc, tpg + 0.3 - tc)
el(f'<div id="ob2" § style="{BL};left:590px;background:{OR};color:#fff">+6 GRÁTIS</div>', tg, tpg + 0.3 - tg)
el(f'<div id="obp" § style="position:absolute;left:490px;top:1110px;width:100px;text-align:center;font-family:Anton;font-size:90px;color:#fff;{STK};opacity:0">+</div>', tg, tpg + 0.3 - tg)
A(f'tl.fromTo("#ob1",{{opacity:0,x:-300}},{{opacity:1,x:0,duration:0.35,ease:"expo.out"}},{tc+0.2:.3f});')
A(f'tl.fromTo("#ob2",{{opacity:0,x:300}},{{opacity:1,x:0,duration:0.35,ease:"expo.out"}},{tg:.3f});')
pop("#obp", tg + 0.1, 0); punch(tg + 0.1, 1.07)
A(f'tl.to("#ob1",{{x:230,scale:0.5,opacity:0,duration:0.28,ease:"power3.in"}},{tpg:.3f});')
A(f'tl.to("#ob2",{{x:-230,scale:0.5,opacity:0,duration:0.28,ease:"power3.in"}},{tpg:.3f});')
A(f'tl.to("#obp",{{scale:0,opacity:0,duration:0.2}},{tpg:.3f});')
el(f'<div id="o12" § style="{TXT};top:1000px;font-family:Anton;font-size:120px;color:#fff;{STK};text-shadow:0 0 50px rgba(255,90,0,.75)">= <span style="color:{OR}">12 MESES</span></div>', tpg + 0.25, en(4) - tpg - 0.25)
slam("#o12", tpg + 0.25); shake("#o12", tpg + 0.51)
A(f'tl.to("#o12",{{y:-40,scale:0.7,duration:0.3,ease:"power3.inOut"}},{r1-0.25:.3f});')
PC = f"position:absolute;top:1160px;width:330px;height:170px;border-radius:24px;background:{BK};border:5px solid {OR};text-align:center;opacity:0;box-shadow:0 10px 36px rgba(0,0,0,.5)"
el(f'<div id="pr1" § style="{PC};left:170px"><div style="font-family:Montserrat;font-weight:800;font-size:32px;color:#ddd;margin-top:18px">ENTRADA</div><div style="font-family:Anton;font-size:76px;color:#fff;line-height:1.1">R$138</div></div>', r1, en(4) - r1)
A(f'tl.fromTo("#pr1",{{opacity:0,rotationY:90}},{{opacity:1,rotationY:0,duration:0.35,ease:"back.out(2)"}},{r1:.3f});')
el(f'<div id="pr2" § style="{PC};left:580px"><div style="font-family:Montserrat;font-weight:800;font-size:32px;color:#ddd;margin-top:18px">+ 5x DE</div><div style="font-family:Anton;font-size:76px;color:{OR};line-height:1.1">R$138</div></div>', t5, en(4) - t5)
A(f'tl.fromTo("#pr2",{{opacity:0,rotationY:-90}},{{opacity:1,rotationY:0,duration:0.35,ease:"back.out(2)"}},{t5:.3f});')
el(f'<div id="card" § style="{TXT};top:1345px;font-family:Montserrat;font-weight:800;font-size:36px;color:#fff"><span style="font-family:\'Noto Color Emoji\'">💳</span> no cartão de crédito</div>', tcart, en(4) - tcart)
pop("#card", tcart, 16)
for s_ in ("#o12", "#pr1", "#pr2", "#card"): out(s_, en(4))

# ===== 5) preguiça x bolso =====
tah = W(5, "sim"); tpj = W(5, "prejuízo"); tvg = W(5, "vantagem")
el(f'<div id="aisim" § style="{TXT};top:1060px;font-family:Anton;font-size:150px;color:{OR};{STK};text-shadow:0 0 50px rgba(255,90,0,.7)">AÍ SIM!</div>', tah, W(5, "Algo") - tah)
slam("#aisim", tah); shake("#aisim", tah + 0.26); punch(tah + 0.26, 1.07); out("#aisim", W(5, "Algo"))
ROW = "position:absolute;left:130px;width:820px;height:110px;opacity:0"
def meter(id_, y, label, emo, color, t, frm, to, tt):
    el(f'<div id="{id_}" § style="{ROW};top:{y}px"><div style="position:absolute;left:0;top:0;width:250px;font-family:Anton;font-size:56px;line-height:110px;color:#fff;{STK}">{label}</div>'
       f'<div style="position:absolute;left:260px;top:30px;width:460px;height:50px;border-radius:25px;background:rgba(255,255,255,.2);overflow:hidden"><div id="{id_}f" style="width:100%;height:100%;border-radius:25px;background:{color};transform-origin:0 50%"></div></div>'
       f'<div style="position:absolute;left:740px;top:10px;font-family:\'Noto Color Emoji\';font-size:76px;line-height:1">{emo}</div></div>', t, en(5) - t)
    pop(f"#{id_}", t, 30)
    A(f'tl.fromTo("#{id_}f",{{scaleX:{frm}}},{{scaleX:{to},duration:0.9,ease:"power2.inOut"}},{tt:.3f});')
meter("mp", 1080, "PREGUIÇA", "📉", "#E5484D", tpj - 0.3, 1, 0.05, tpj + 0.3)
meter("mb", 1210, "BOLSO", "💰", OR, tvg - 0.5, 0.15, 1, tvg + 0.1)
A(f'tl.to("#mbf",{{boxShadow:"0 0 30px rgba(255,90,0,.9)",duration:0.3,yoyo:true,repeat:1}},{tvg+1.0:.3f});')
out("#mp", en(5)); out("#mb", en(5))

# ===== 6) CTA =====
tpl = W(6, "plano"); trc = W(6, "recepção"); tvem = W(6, "Vem")
el(f'<div id="pa" § style="position:absolute;left:190px;top:1080px;width:700px;height:130px;border-radius:30px;background:{OR};color:#fff;font-family:Anton;font-size:84px;line-height:130px;text-align:center;opacity:0;box-shadow:0 0 40px rgba(255,90,0,.6)">PLANO ANUAL</div>', tpl, en(6) - tpl)
pop("#pa", tpl, 40)
el(f'<div id="rc" § style="{TXT};top:1235px;font-family:Montserrat;font-weight:800;font-size:44px;color:#fff;{STK.replace("8px","6px")}">garanta na recepção <span style="font-family:\'Noto Color Emoji\'">👉</span></div>', trc, en(6) - trc)
pop("#rc", trc, 20)
A(f'tl.to("#pa",{{scale:1.06,duration:0.25,yoyo:true,repeat:5,ease:"sine.inOut"}},{tvem:.3f});')
punch(tvem, 1.05)
out("#pa", en(6)); out("#rc", en(6))

# ===== legendas =====
cid = 0
for si, sg in enumerate(S):
    ws = sg["words"]
    if not ws: continue
    groups, cur = [], []
    for w in ws:
        if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.5): groups.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.,?!…]$", w[2]): groups.append(cur); cur = []
    if cur: groups.append(cur)
    segend = en(si)
    for gi, g in enumerate(groups):
        s = g[0][0]; nxt = groups[gi+1][0][0] if gi + 1 < len(groups) else segend
        e = max(min(nxt, g[-1][1] + 0.6, segend), s + 0.3); e = min(e, segend)
        cid += 1
        spans = " ".join(f'<span id="w{cid}_{j}">{w[2].rstrip(",.")}</span>' for j, w in enumerate(g))
        el(f'<div id="c{cid}" data-cap="1" §>{spans}</div>', s, e - s)
        A(f'tl.fromTo("#c{cid}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.14,ease:"power3.out"}},{s:.3f});')
        for j, w in enumerate(g):
            A(f'tl.set("#w{cid}_{j}",{{color:"{OR}"}},{w[0]:.3f});')
            if j < len(g) - 1: A(f'tl.set("#w{cid}_{j}",{{color:"{WH}"}},{g[j+1][0]:.3f});')

# ===== final =====
a = st(7); d = S[7]["dur"]
el(f'<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:340px;top:520px;width:400px;height:auto;opacity:0"/>', a, d)
A(f'tl.fromTo("#lg",{{opacity:0,scale:0.6,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.45,ease:"back.out(2)"}},{a+0.05:.3f});')
for k, (ch, c) in enumerate([("6", WH), ("+", OR), ("6", WH), ("=", OR), ("12", OR)]):
    x = [250, 380, 510, 640, 790][k]
    el(f'<div id="fe{k}" § style="position:absolute;left:{x-75}px;top:980px;width:150px;text-align:center;font-family:Anton;font-size:140px;line-height:1;color:{c};opacity:0">{ch}</div>', a, d)
    pop(f"#fe{k}", a + 0.25 + k * 0.1, 40)
el(f'<div id="f1" § style="{TXT};top:1160px;font-family:Anton;font-size:84px;color:#fff">COMPRE 6 <span style="color:{OR}">GANHE +6</span></div>', a, d)
pop("#f1", a + 0.85, 20)
el(f'<div id="f2" § style="{TXT};top:1270px;font-family:Montserrat;font-weight:700;font-size:42px;color:#ddd">plano anual na recepção · <span style="color:{OR}">@ctfire_</span></div>', a, d)
pop("#f2", a + 1.0, 16)

page = f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>CT FIRE · 6 mais 6 · motion</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:"Permanent Marker";src:url("assets/PermanentMarker-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:"Noto Color Emoji";src:url("assets/NotoColorEmoji.ttf") format("truetype");font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{BK}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{BK};perspective:1200px}}
[data-cap]{{position:absolute;left:110px;width:860px;top:1440px;text-align:center;font-family:Montserrat;font-weight:800;font-size:60px;line-height:1.12;color:{WH};opacity:0;
 -webkit-text-stroke:10px #0b0b0b;paint-order:stroke fill;text-shadow:0 6px 22px rgba(0,0,0,.55)}}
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
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(page); print("ok", cid, len(js))
