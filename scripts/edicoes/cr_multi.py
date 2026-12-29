import json, subprocess, os, re, sys, shutil
B = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad"; R = f"{B}/cr2"; FPS = 30; SP = 1.05; OR = "#FF5A00"
GR = "eq=contrast=1.06:saturation=1.08:brightness=0.01,unsharp=5:5:0.6"
FIX = {"Ibirim": "Imirim", "Firing.": "Fire.", "Firing": "Fire", "R": None, "$": None}
# cartela: (palavra_inicio, palavra_fim, [linhas]) ; linha = (estilo, texto, palavra_gatilho ou None)
SPECS = {
 "criativo2_atencao_imirim": dict(src="IMG_9115", ranges=[(1.0, 4.2), (12.1, 18.8), (21.6, 29.4), (31.4, 36.9)],
   cards=[("Imirim", "O", [("pin", "📍", None), ("big", "IMIRIM", None), ("small", "E REGIÃO", None)]),
          ("presentear", "É", [("small", "O CT FIRE VAI TE DAR", None), ("huge", "6", "seis"), ("big", "MESES", "meses"), ("pill", "DE PRESENTE 🎁", "Fechar")]),
          ("Ganha", "Que", [("big", "6 MESES", None), ("huge", "+6", "6"), ("big", "= 12 MESES", "treina")]),
          ("Clique", "END", [("small", "QUER APROVEITAR?", None), ("big2", "CHAMA NO<br/>WHATSAPP", None), ("pill", "CLIQUE NO LINK", None), ("arrow", "↓", None), ("logo", "", None)])]),
 "criativo3_vou_pagar_6_meses": dict(src="IMG_9116", ranges=[(2.8, 6.3), (8.9, 15.35), (17.5, 19.6), (26.0, 33.2)],
   cards=[("por", "E", [("huge", "6", None), ("big", "MESES", None), ("pill", "POR NOSSA CONTA", None)]),
          ("treina", "Agora", [("small", "VOCÊ TREINA", None), ("huge", "12", "12"), ("big", "MESES", "meses")]),
          ("2027.", "Clique", [("small", "FICOU FÁCIL COMEÇAR", None), ("huge2", "2027", None)]),
          ("cuidando", "END", [("small", "COMECE 2027", None), ("big2", "CUIDANDO<br/>DE VOCÊ", None), ("pill", "CLIQUE NO LINK", None), ("arrow", "↓", None), ("logo", "", None)])]),
 "criativo4_promessas_do_papel": dict(src="IMG_9117", ranges=[(1.5, 9.6), (23.9, 34.3), (42.8, 48.6)],
   cards=[("tirasse", "Para", [("small", "E SE DESSA VEZ", None), ("big2", "AS PROMESSAS<br/>SAÍSSEM DO PAPEL?", None)]),
          ("presentear", "É", [("small", "O CT FIRE VAI TE DAR", None), ("huge", "6", "6"), ("pill", "MESES DE PRESENTE 🎁", "6")]),
          ("Ganha", "Agora", [("big", "6 + 6", None), ("small", "TREINE", "treina"), ("big2", "O ANO<br/>INTEIRO", "ano")]),
          ("Clique", "END", [("small", "AGORA É COM VOCÊ", None), ("big2", "CHAMA NO<br/>WHATSAPP", None), ("pill", "CLIQUE NO LINK", None), ("arrow", "↓", None), ("logo", "", None)])]),
 "criativo5_quanto_e_6_mais_6": dict(src="IMG_9118", ranges=[(0.8, 3.9), (6.9, 10.9), (12.7, 15.9), (32.8, 37.3)],
   cards=[("12,", "Mas", [("huge2", "6+6", None), ("big", "= 12", None)]),
          ("só", "você", [("small", "NO CT FIRE VOCÊ", None), ("big", "SÓ PAGA", None), ("huge", "6", "6")]),
          ("ganha", "Clica", [("big", "6 MESES", None), ("huge", "+6", "6"), ("pill", "DE PRESENTE 🎁", "6")]),
          ("fala", "END", [("small", "FAÇA PARTE DO", None), ("big2", "CT FIRE", None), ("pill", "CLIQUE NO LINK", None), ("arrow", "↓", None), ("logo", "", None)])]),
}
def cut(name, sp):
    D = f"{R}/{name}"; os.makedirs(f"{D}/pieces", exist_ok=True)
    C = json.load(open(f"{R}/c.json"))[sp["src"]]; W = [w for ch in C for w in ch["words"]]
    segs = []
    for a0, b0 in sp["ranges"]:
        ws = [w for w in W if a0 <= w[0] < b0]; cur = None
        for w in ws:
            if cur and w[0] - cur[1] < 0.35: cur[1] = w[1]; cur[2].append(w)
            else:
                if cur: segs.append(tuple(cur))
                cur = [w[0], w[1], [w]]
        segs.append(tuple(cur))
    lst = []; caps = []; t = 0.0; zoom = False
    for k, (a, b, ws) in enumerate(segs):
        a = max(0, a - 0.08); b = b + 0.14; n = round((b - a) / SP * FPS); d = n / FPS; o = f"{D}/pieces/p{k:02d}.mp4"
        z = 1.12 if zoom else 1.0; zoom = not zoom
        vf = f"trim={a}:{b + 0.3},setpts=(PTS-STARTPTS)/{SP},fps={FPS},scale={round(1080 * z)}:{round(1920 * z)},crop=1080:1920:(iw-1080)/2:(ih-1920)*0.3,{GR}"
        af = f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={SP},apad,atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.04):.3f}:d=0.04"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{R}/src/{sp['src']}.mp4", "-filter_complex", f"[0:v]{vf}[v];[0:a]{af}[a]", "-map", "[v]", "-map", "[a]", "-frames:v", str(n),
                        "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", o], check=True)
        for w in ws:
            tx = FIX.get(w[2], w[2])
            if tx is None: continue
            caps.append([round(t + (w[0] - a) / SP, 3), round(t + (w[1] - a) / SP, 3), tx])
        lst.append(f"file '{o}'"); t += d
    SE = t; DUR = round(t + 2.8, 3)
    open(f"{D}/pieces/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/pieces/list.txt", "-vf", "setpts=N/30/TB,tpad=stop_mode=clone:stop_duration=2.8",
                    "-af", f"apad,atrim=0:{DUR},highpass=f=80,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=7", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "pcm_s16le", "-ar", "48000", f"{D}/plate_raw.mov"], check=True)
    json.dump({"dur": DUR, "speech_end": round(SE, 3), "caps": caps}, open(f"{D}/plan.json", "w"))
    return D
STY = {"small": ("Montserrat", 800, 54, "#fff", 70), "big": ("Anton", 400, 150, "#fff", 165), "big2": ("Anton", 400, 160, OR, 340),
       "huge": ("Anton", 400, 340, OR, 350), "huge2": ("Anton", 400, 300, OR, 320)}
def page(name, sp, D):
    P = json.load(open(f"{D}/plan.json")); DUR = P["dur"]; SE = P["speech_end"]; caps = P["caps"]
    def wt(word, after=0.0):
        for c in caps:
            if c[0] >= after - 1e-6 and c[2].lower().strip(",.?!") == word.lower().strip(",.?!"): return c[0]
        raise KeyError((name, word))
    cards = []; after = 0.0
    for sw, ew, lines in sp["cards"]:
        a = wt(sw, after) - 0.05; b = DUR if ew == "END" else wt(ew, a + 0.1) - 0.05
        trig = []; ta = a
        for st, tx, tw in lines:
            tt = a + 0.1 + 0.18 * len(trig) if tw is None else max(a + 0.1, wt(tw, a) - 0.05)
            trig.append(tt)
        cards.append((a, b, lines, trig)); after = b
    def in_card(t): return any(a - 0.02 <= t < b for a, b, _, _ in cards)
    els = []; js = []; tr = [0]
    def el(h, s, d):
        tr[0] += 1; els.append(h.replace("§", f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"', 1))
    A = js.append
    el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>', 0, DUR)
    KEY = {"6", "12", "2027", "seis", "meses", "imirim", "ct", "fire", "presente", "12?", "6?"}
    ws = [c for c in caps if not in_card(c[0])]; groups = []; cur = []
    for w in ws:
        if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.3): groups.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.!?,]$", w[2]): groups.append(cur); cur = []
    if cur: groups.append(cur)
    for k, g in enumerate(groups):
        s = g[0][0] - 0.03; e = groups[k + 1][0][0] - 0.03 if k + 1 < len(groups) else g[-1][1] + 0.4
        e = min(e, g[-1][1] + 0.5)
        for a, b, _, _ in cards:
            if s < a < e: e = a
        if e - s < 0.15: continue
        html = " ".join(f'<span style="color:{OR}">{w[2].lower().strip(".,")}</span>' if w[2].lower().strip(".,?") in KEY else w[2].lower().strip(".,") for w in g)
        el(f'<div id="c{k}" data-cap § style="position:absolute;left:80px;width:920px;top:1390px;text-align:center;font-family:Montserrat;font-weight:800;font-size:66px;line-height:1.12;color:#fff;-webkit-text-stroke:8px rgba(0,0,0,.6);paint-order:stroke fill;text-shadow:0 3px 14px rgba(0,0,0,.5);opacity:0">{html}</div>', s, e - s)
        A(f'tl.fromTo("#c{k}",{{opacity:0,y:16,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.14,ease:"back.out(2)"}},{s:.3f});')
    BG = 'background:radial-gradient(ellipse 900px 1100px at 50% 45%,#2a1203 0%,#0b0b0b 62%)'
    for ci, (a, b, lines, trig) in enumerate(cards):
        hs = []
        for st, tx, tw in lines:
            hs.append({"small": 70, "big": 165, "big2": 340 if "<br/>" in tx else 180, "huge": 350, "huge2": 320, "pill": 110, "arrow": 150, "logo": 230, "pin": 160}[st])
        y = max(380, 960 - sum(hs) // 2); inner = f'<div style="position:absolute;left:-200px;top:{y - 150}px;width:1500px;height:26px;transform:rotate(-8deg)"><div id="st{ci}" style="width:1500px;height:26px;background:{OR};opacity:.9"></div></div>'
        for li, ((st, tx, tw), h) in enumerate(zip(lines, hs)):
            iid = f"k{ci}_{li}"
            if st == "pill":
                inner += f'<div id="{iid}" style="position:absolute;left:140px;width:800px;top:{y + 10}px;text-align:center;font-family:Montserrat,Emoji;font-weight:900;font-size:56px;color:#0b0b0b;background:#fff;padding:14px 0;border-radius:60px">{tx}</div>'
            elif st == "arrow":
                inner += f'<div id="{iid}" style="position:absolute;left:0;width:1080px;top:{y}px;text-align:center;font-family:Anton;font-size:140px;line-height:1;color:{OR}">↓</div>'
            elif st == "logo":
                inner += f'<img id="{iid}" src="assets/logo.png" alt="" style="position:absolute;left:430px;top:{y + 10}px;width:220px;height:auto"/>'
            elif st == "pin":
                inner += f'<div id="{iid}" style="position:absolute;left:0;width:1080px;top:{y}px;text-align:center;font-family:Emoji;font-size:130px;line-height:1">📍</div>'
            else:
                ff, fw, fs, col, _ = STY[st]
                inner += f'<div id="{iid}" style="position:absolute;left:0;width:1080px;top:{y}px;text-align:center;font-family:{ff};font-weight:{fw};font-size:{fs}px;line-height:1.02;color:{col};letter-spacing:{4 if st == "small" else 0}px">{tx}</div>'
            y += h
        el(f'<div id="k{ci}" § style="position:absolute;left:0;top:0;width:1080px;height:1920px;{BG};overflow:hidden">{inner}</div>', a, b - a)
        A(f'tl.fromTo("#k{ci}",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 0% 0)",duration:0.22,ease:"power3.out"}},{a:.3f});')
        if b < DUR - 0.01: A(f'tl.to("#k{ci}",{{clipPath:"inset(100% 0 0 0)",duration:0.16,ease:"power2.in"}},{b - 0.16:.3f});')
        A(f'tl.fromTo("#st{ci}",{{x:{-1300 if ci % 2 == 0 else 1300}}},{{x:0,duration:0.35,ease:"power3.out"}},{a + 0.05:.3f});')
        for li, ((st, tx, tw), tt) in enumerate(zip(lines, trig)):
            iid = f"k{ci}_{li}"
            if st in ("huge", "huge2"): A(f'tl.fromTo("#{iid}",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out"}},{tt:.3f});')
            elif st == "pill": A(f'tl.fromTo("#{iid}",{{opacity:0,scale:0.6,rotation:-4}},{{opacity:1,scale:1,rotation:-2,duration:0.3,ease:"back.out(3)"}},{tt:.3f});')
            elif st == "arrow":
                A(f'tl.fromTo("#{iid}",{{opacity:0}},{{opacity:1,duration:0.2}},{tt:.3f});')
                A(f'tl.fromTo("#{iid}",{{y:0}},{{y:40,duration:0.4,ease:"sine.inOut",yoyo:true,repeat:{max(1, int((b - tt - 0.3) / 0.4))}}},{tt + 0.2:.3f});')
            elif st in ("logo", "pin"): A(f'tl.fromTo("#{iid}",{{opacity:0,scale:0.6,rotation:-10}},{{opacity:1,scale:1,rotation:0,duration:0.4,ease:"back.out(2)"}},{tt:.3f});')
            else: A(f'tl.fromTo("#{iid}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:0.25,ease:"back.out(2)"}},{tt:.3f});')
    html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>{name} · CT FIRE</title><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Anton;src:url("assets/Anton-Regular.ttf") format("truetype");font-display:block}}
@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:Emoji;src:url("assets/NotoColorEmoji.ttf")}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
[data-cap]{{font-family:Montserrat,Emoji}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join("  " + e for e in els)}
</div><script>const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;</script></body></html>'''
    os.makedirs(f"{D}/proj/assets", exist_ok=True); os.makedirs(f"{D}/proj/renders", exist_ok=True)
    for f in ("gsap.min.js", "Anton-Regular.ttf", "Montserrat-Variable.ttf", "logo.png"): shutil.copy(f"{B}/ano/assets/{f}", f"{D}/proj/assets/{f}")
    shutil.copy(f"{B}/cc10/proj/assets/NotoColorEmoji.ttf", f"{D}/proj/assets/")
    open(f"{D}/proj/index.html", "w").write(html)
    return [(round(a, 2), round(b, 2)) for a, b, _, _ in cards]
if __name__ == "__main__":
    step = sys.argv[1]; names = sys.argv[2:] or list(SPECS)
    for nm in names:
        sp = SPECS[nm]; D = f"{R}/{nm}"
        if step == "cut": cut(nm, sp); print("cut", nm, json.load(open(f"{D}/plan.json"))["dur"], flush=True)
        elif step == "page": print("page", nm, page(nm, sp, D), flush=True)
        elif step == "words": print(nm, " ".join(f"{c[0]}:{c[2]}" for c in json.load(open(f"{D}/plan.json"))["caps"]))
