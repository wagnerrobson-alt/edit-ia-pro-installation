import json, re, sys
D = sys.argv[1]; P = json.load(open(f"{D}/plan.json")); C = json.load(open(f"{D}/c.json"))
DUR = P["dur"]; SE = P["speech_end"]; WH = "#FFFFFF"; OR = "#FF5A00"
DROP = {"coaches!", "Ah,", "tô", "mais", "indo,", "é", "aqui!"}
FIX = {"Próspera,": "próspero,", "tivemos.": "teve.", "CTV.": "CT Fire."}
phr = []
for cl, a, b, t0 in P["map"]:
    ws = [w for ch in C[cl] for w in ch["words"] if a - 0.05 <= w[0] < b - 0.1]
    if cl == "IMG_8960" and a > 118:  # último trecho da chegada: frase limpa
        pass
    out = []
    for w in ws:
        txt = FIX.get(w[2], w[2])
        if cl == "IMG_8960" and 110.5 <= a < 118.9 and w[0] > 116.2: continue  # corta o "Ah, tô mais indo"
        if txt == "coaches!": continue
        out.append([w[0] - a + t0, w[1] - a + t0, txt])
    cur = []
    for w in out:
        cur.append(w)
        if re.search(r"[.!?,]$", w[2]) and len(cur) >= 3 or len(cur) >= 8 or re.search(r"[.!?]$", w[2]):
            phr.append(cur); cur = []
    if cur: phr.append(cur)
els = []; js = []; tr = [0]
def el(h, s, d):
    tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
A = js.append
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
# título de abertura
el(f'<div id="t1" § style="position:absolute;left:0;width:1080px;top:1180px;text-align:center;font-family:Montserrat;font-weight:300;font-size:38px;letter-spacing:20px;color:{WH};opacity:0">CT FIRE APRESENTA</div>', 0, 6.5)
el(f'<div id="t2" § style="position:absolute;left:0;width:1080px;top:1240px;text-align:center;font-family:\'Liberation Serif\';font-style:italic;font-size:96px;line-height:1.1;color:{WH};opacity:0;text-shadow:0 4px 30px rgba(0,0,0,.6)">mais um ano se passou</div>', 0, 6.5)
A('tl.fromTo("#t1",{opacity:0,y:10},{opacity:0.9,y:0,duration:1.4,ease:"power2.out"},0.4);')
A('tl.fromTo("#t2",{opacity:0,y:20,filter:"blur(8px)"},{opacity:1,y:0,filter:"blur(0px)",duration:1.6,ease:"power2.out"},0.9);')
A('tl.to(["#t1","#t2"],{opacity:0,duration:0.8,ease:"power1.in"},5.6);')
# legendas de cinema
for k, g in enumerate(phr):
    s = max(g[0][0] - 0.05, 0); e = (phr[k + 1][0][0] - 0.05) if k + 1 < len(phr) else SE
    e = min(e, g[-1][1] + 1.0, SE); e = max(e, s + 0.6)
    if s < 6.4: continue  # não cobrir o título
    txt = " ".join(w[2] for w in g)
    el(f'<div id="s{k}" § style="position:absolute;left:100px;width:880px;top:1570px;text-align:center;font-family:\'Liberation Serif\';font-style:italic;font-size:50px;line-height:1.25;color:{WH};opacity:0;text-shadow:0 2px 12px rgba(0,0,0,.9)">{txt}</div>', s, e - s)
    A(f'tl.fromTo("#s{k}",{{opacity:0}},{{opacity:1,duration:0.25,ease:"power1.out"}},{s:.3f});')
    A(f'tl.to("#s{k}",{{opacity:0,duration:0.25,ease:"power1.in"}},{e - 0.25:.3f});')
# cartela final
a = SE
el(f'<div id="e1" § style="position:absolute;left:0;width:1080px;top:760px;text-align:center;font-family:\'Liberation Serif\';font-style:italic;font-size:110px;line-height:1.1;color:{WH};opacity:0">Feliz Natal</div>', a, DUR - a)
el(f'<div id="e2" § style="position:absolute;left:0;width:1080px;top:900px;text-align:center;font-family:Montserrat;font-weight:300;font-size:40px;letter-spacing:16px;color:{WH};opacity:0">E UM 2027 DE VITÓRIAS</div>', a, DUR - a)
el('<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:450px;top:1020px;width:180px;height:auto;opacity:0"/>', a, DUR - a)
A(f'tl.fromTo("#e1",{{opacity:0,y:20}},{{opacity:1,y:0,duration:1.0,ease:"power2.out"}},{a + 0.2:.2f});')
A(f'tl.fromTo("#e2",{{opacity:0}},{{opacity:0.9,duration:1.0}},{a + 0.7:.2f});')
A(f'tl.fromTo("#lg",{{opacity:0}},{{opacity:1,duration:1.0}},{a + 1.1:.2f});')
el('<div id="barT" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:170px;background:#000"></div>', 0, DUR)
el('<div id="barB" data-layout-ignore § style="position:absolute;left:0;top:1750px;width:1080px;height:170px;background:#000"></div>', 0, DUR)
el('<div id="fd" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000;opacity:1"></div>', 0, DUR)
A('tl.fromTo("#fd",{opacity:1},{opacity:0,duration:1.2,ease:"power1.out"},0);')
A(f'tl.fromTo("#fd",{{opacity:0}},{{opacity:1,duration:0.8,ease:"power1.in",immediateRender:false}},{DUR - 0.8:.2f});')
page = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Mais um ano se passou · CT FIRE</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:"Liberation Serif";src:url("assets/LiberationSerif-Italic.ttf") format("truetype");font-style:italic;font-display:block}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join("  " + e for e in els)}
</div><script>const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;</script></body></html>'''
open(f"{D}/proj/index.html", "w").write(page); print("ok", len(phr))
