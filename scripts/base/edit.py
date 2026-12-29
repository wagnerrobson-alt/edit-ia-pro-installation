import json, sys, os, re, subprocess, wave, numpy as np
from PIL import Image, ImageFilter, ImageDraw
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(S, "src2"); BR = os.path.join(S, "brand")
chunks = json.load(open(os.path.join(S, "out/chunks.json")))
SPEED = 1.08; W, H = 1080, 1920
NAVY = "&H003F1A0A"; CYAN = "&H00F1A800"; LCYAN = "&H00FDE273"; WHITE = "&H00FFFFFF"

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(1)

def fix_words(ws):
    out = []
    for w in ws:
        t = w[2]
        if out and (t.startswith("$") or re.match(r"^,\d", t) or (out[-1][2] in ("R", "R$") and re.match(r"^[\$\d]", t))):
            out[-1] = [out[-1][0], w[1], out[-1][2] + t]; continue
        out.append(list(w))
    for w in out:
        t = w[2]
        t = re.sub(r"^R\$?\s*\$?(\d+)(,00)?", r"R$ \1", t)
        t = t.replace("5KMs", "5 KM").replace("5km", "5 KM")
        w[2] = t
    return out

def build(name, edl, callouts, images, hook, endcard):
    wd = os.path.join(S, "work_" + name); os.makedirs(wd, exist_ok=True)
    pieces = []
    for item in edl:
        clip, idx = item[0], item[1]
        c = chunks[clip][idx]
        ws = fix_words(c["words"])
        if len(item) > 2:  # word range
            a, b = item[2]
            ws = ws[a:b]
            s = max(c["s"], ws[0][0] - 0.06); e = min(c["e"], ws[-1][1] + 0.1)
        else:
            s, e = c["s"], c["e"]
        s = max(0, s - 0.04); e = e + 0.08
        ws = [[max(s, w[0]), min(e, w[1]), w[2]] for w in ws if w[1] > s and w[0] < e]
        pieces.append(dict(clip=clip, s=s, e=e, words=ws))
    # render pieces
    t = 0.0; files = []
    for i, p in enumerate(pieces):
        z = 1.0 if i % 2 == 0 else 1.14
        xr = 0.95 if p["clip"] in ("IMG_7927","IMG_7928","IMG_7931") else 0.5
        n = round((p["e"] - p["s"]) / SPEED * 30); d = n / 30
        vf = f"trim=start={p['s']:.3f}:end={p['e']:.3f},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
        if z > 1: vf += f",scale={int(W*z)//2*2}:{int(H*z)//2*2},crop={W}:{H}:(iw-{W})*{xr}:(ih-{H})*0.35"
        vf += f",setsar=1,setpts=PTS/{SPEED},fps=30,eq=contrast=1.06:saturation=1.12"
        af = f"atrim=start={p['s']:.3f}:end={p['e']:.3f},asetpts=PTS-STARTPTS,aresample=48000,atempo={SPEED},apad,atrim=0:{d:.4f}"
        f = os.path.join(wd, f"p{i:02d}.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(SRC, p["clip"] + ".MOV"),
             "-filter_complex", f"[0:v]{vf}[v];[0:a]{af},aformat=channel_layouts=stereo[a]", "-map", "[v]", "-map", "[a]",
             "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f + ".mov"])
        p["t0"] = t; p["dur"] = d; t += d; files.append(f + ".mov")
    voice_end = t
    # end card
    if endcard:
        ec = os.path.join(wd, "endcard.mov"); make_still(endcard["img"], ec, endcard["dur"], wd, kb=True)
        files.append(ec); total = t + endcard["dur"]
    else:
        total = t
    lst = os.path.join(wd, "list.txt"); open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    base = os.path.join(wd, "base.mov")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", base])

    def nt(p, x): return p["t0"] + (x - p["s"]) / SPEED
    def find(pi, sub, occ=0):
        p = pieces[pi]; k = 0
        for w in p["words"]:
            if sub.lower() in w[2].lower():
                if k == occ: return nt(p, w[0])
                k += 1
        raise ValueError(f"{sub} not in piece {pi}: {[w[2] for w in p['words']]}")
    def tsf(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"

    # ASS
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter ExtraBold,68,{WHITE},{WHITE},&H80000000,&H70000000,0,0,0,0,100,100,0,0,1,1.5,2.5,2,70,70,430,1
Style: Box,Inter Black,74,&H003F1A0A,&H003F1A0A,{LCYAN},{LCYAN},0,1,0,0,100,100,0,0,3,24,0,8,80,80,250,1
Style: Hook,Inter Black,72,{WHITE},{WHITE},{CYAN},{CYAN},0,0,0,0,100,100,0,0,3,24,0,8,80,80,230,1
Style: Big,Inter Black,140,{WHITE},{WHITE},{CYAN},&HA0000000,0,1,0,0,100,100,0,0,1,14,8,5,40,40,0,1
Style: End,Inter Black,78,&H003F1A0A,&H003F1A0A,{LCYAN},{LCYAN},0,1,0,0,100,100,0,0,3,26,0,2,70,70,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []; pop = r"{\fscx60\fscy60\t(0,110,\fscx112\fscy112)\t(110,220,\fscx100\fscy100)}"
    big_times = []
    if hook: ev.append(f"Dialogue: 3,{tsf(0.05)},{tsf(hook[1])},Hook,,0,0,0,,{pop}{hook[0]}")
    pops = [0.05] if hook else []; impacts = []
    for co in callouts:
        st = find(co["piece"], co["word"], co.get("occ", 0)) + co.get("off", 0)
        en = st + co["dur"]
        style = co.get("style", "Box")
        if style == "Big":
            ev.append(f"Dialogue: 4,{tsf(st)},{tsf(en)},Big,,0,0,0,,{{\\fscx30\\fscy30\\t(0,150,\\fscx120\\fscy120)\\t(150,300,\\fscx100\\fscy100)}}{co['text']}")
            impacts.append(st); big_times.append((st, en))
        else:
            ev.append(f"Dialogue: 3,{tsf(st)},{tsf(en)},{style},,0,0,0,,{pop}{co['text']}"); pops.append(st)
    if endcard:
        ev.append(f"Dialogue: 4,{tsf(voice_end+0.2)},{tsf(total)},End,,0,0,0,,{pop}{endcard['text']}"); pops.append(voice_end + 0.2)
    # captions: chunk words into groups
    for p in pieces:
        ws = [[nt(p, w[0]), nt(p, w[1]), re.sub(r"[.,;:]+$", "", w[2])] for w in p["words"]]
        ws = [w for w in ws if w[2]]
        groups = []; cur = []
        for w in ws:
            cur.append(w)
            txt = " ".join(x[2] for x in cur)
            if len(cur) >= 4 or len(txt) >= 20 or w[2].endswith(("?", "!")):
                groups.append(cur); cur = []
        if cur: groups.append(cur)
        pend = p["t0"] + p["dur"]
        for gi, g in enumerate(groups):
            gend = groups[gi + 1][0][0] if gi + 1 < len(groups) else min(pend, g[-1][1] + 0.3)
            for i, w in enumerate(g):
                ws_ = w[0] if i else g[0][0]
                we = g[i + 1][0] if i + 1 < len(g) else gend
                if any(a - 0.05 <= ws_ < b for a, b in big_times): continue
                parts = [("{\\c" + LCYAN + "}" + x[2] + "{\\c" + WHITE + "}") if j == i else x[2] for j, x in enumerate(g)]
                lead = ""
                ev.append(f"Dialogue: 1,{tsf(ws_)},{tsf(we)},Cap,,0,0,0,,{lead}" + " ".join(parts))
    ass = os.path.join(wd, "subs.ass"); open(ass, "w").write(hdr + "\n".join(ev) + "\n")

    # image overlays
    ov_inputs = []; ov_filters = []; last = "[v0]"
    for k, im in enumerate(images):
        st = find(im["piece"], im["word"], im.get("occ", 0)) + im.get("off", 0); d = im["dur"]
        f = os.path.join(wd, f"img{k}.mov")
        if im.get("card"):
            make_card(im["img"], f, d, wd)
        else:
            make_still(im["img"], f, d, wd, kb=True, crop=im.get("crop"))
        ov_inputs.append(f)
        idx = 2 + k
        ov_filters.append(f"[{idx}:v]setpts=PTS-STARTPTS+{st:.3f}/TB[o{k}];{last}[o{k}]overlay=0:0:eof_action=pass:enable='between(t,{st:.3f},{st+d:.3f})'[v{k+1}]")
        last = f"[v{k+1}]"; pops.append(st)

    # SFX track
    cuts_hard = []; cuts_soft = []
    for i in range(1, len(pieces)):
        (cuts_hard if pieces[i]["clip"] != pieces[i - 1]["clip"] else cuts_soft).append(pieces[i]["t0"])
    if endcard: cuts_hard.append(voice_end)
    sfx = np.zeros((int((total + 1) * 48000), 2), np.float32)
    def load(n):
        w_ = wave.open(os.path.join(S, "out", n)); a = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768; return a
    WH, PO, IM = load("whoosh.wav"), load("pop.wav"), load("impact.wav")
    def put(a, at, vol):
        i = int(max(0, at) * 48000); j = min(len(sfx), i + len(a)); sfx[i:j] += a[: j - i] * vol
    for c in cuts_hard: put(WH, c - 0.38, 0.55)
    for c in cuts_soft: put(WH[int(0.25*48000):], c - 0.12, 0.3)
    for x in pops: put(PO, x, 0.45)
    for x in impacts: put(IM, x, 0.9)
    sw = os.path.join(wd, "sfx.wav")
    with wave.open(sw, "wb") as w_:
        w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(48000); w_.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes())

    outp = os.path.join(S, f"{name}.mp4")
    fc = "[0:v]null[v0];" + ";".join(ov_filters) + (";" if ov_filters else "") + f"{last}ass={ass}:fontsdir=/usr/share/fonts/opentype/inter[vout];"
    fc += f"[0:a]loudnorm=I=-15:TP=-1.5:LRA=11[va];[va]alimiter=limit=0.95[a]"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", base, "-i", sw] + sum([["-i", f] for f in ov_inputs], []) + \
          ["-filter_complex", fc, "-map", "[vout]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{total:.3f}", outp]
    run(cmd)
    print(name, "done", round(total, 2), "s; pieces", len(pieces))
    json.dump([dict(clip=p["clip"], s=p["s"], e=p["e"], t0=round(p["t0"], 2), text=" ".join(w[2] for w in p["words"])) for p in pieces], open(os.path.join(wd, "edl.json"), "w"), ensure_ascii=False, indent=1)

def make_still(img, out, dur, wd, kb=True, crop=None):
    im = Image.open(os.path.join(BR, img)).convert("RGB")
    if crop: im = im.crop((int(crop[0]*im.width), int(crop[1]*im.height), int(crop[2]*im.width), int(crop[3]*im.height)))
    W2, H2 = W * 2, H * 2
    bg = im.copy(); r = max(W2 / bg.width, H2 / bg.height); bg = bg.resize((int(bg.width * r) + 2, int(bg.height * r) + 2))
    bg = bg.crop(((bg.width - W2) // 2, (bg.height - H2) // 2, (bg.width - W2) // 2 + W2, (bg.height - H2) // 2 + H2)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v * 0.55))
    r = W2 / im.width; fg = im.resize((W2, int(im.height * r)))
    if fg.height > H2: r = H2 / im.height; fg = im.resize((int(im.width * r), H2))
    if crop:
        r = max(W2 / im.width, H2 / im.height); fg = im.resize((int(im.width * r) + 1, int(im.height * r) + 1)); fg = fg.crop(((fg.width - W2) // 2, (fg.height - H2) // 2, (fg.width - W2) // 2 + W2, (fg.height - H2) // 2 + H2))
    bg.paste(fg, ((W2 - fg.width) // 2, (H2 - fg.height) // 2))
    pth = out + ".png"; bg.save(pth)
    n = int(dur * 30)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", pth, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-vf",
         f"zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,setsar=1,format=yuv420p",
         "-frames:v", str(n), "-af", f"atrim=0:{n/30:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "pcm_s16le", out])

def make_card(img, out, dur, wd):
    im = Image.open(os.path.join(BR, img)).convert("RGBA")
    cw = 860; r = cw / im.width; im = im.resize((cw, int(im.height * r)))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (cw + 60, im.height + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 30, cw + 30, im.height + 30), 30, fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    x, y = (W - cw) // 2, 330
    canvas.alpha_composite(sh, (x - 30, y - 10))
    mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width, im.height), 28, fill=255)
    im.putalpha(mask); canvas.alpha_composite(im, (x, y))
    pth = out + ".png"; canvas.save(pth)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", pth, "-vf",
         f"format=rgba,fade=in:st=0:d=0.18:alpha=1,fade=out:st={dur-0.2}:d=0.2:alpha=1,fps=30", "-t", f"{dur}", "-c:v", "qtrle", out])

if __name__ == "__main__":
    which = sys.argv[1]
    if which in ("v1", "all"):
        edl = [("IMG_7911", 0), ("IMG_7911", 1), ("IMG_7911", 2),
               ("IMG_7913", 1), ("IMG_7913", 2, (0, 5)), ("IMG_7914", 1), ("IMG_7914", 2),
               ("IMG_7915", 0), ("IMG_7915", 1), ("IMG_7915", 3),
               ("IMG_7916", 1), ("IMG_7916", 2), ("IMG_7916", 3),
               ("IMG_7919", 0), ("IMG_7920", 0), ("IMG_7920", 1),
               ("IMG_7922", 0), ("IMG_7922", 2), ("IMG_7923", 0), ("IMG_7924", 0), ("IMG_7924", 1)]
        callouts = [
            dict(piece=1, word="ano", text="O ÚLTIMO CORRE DO ANO!", dur=2.6),
            dict(piece=3, word="20", text="20/12 • ÀS 8H", dur=3.4),
            dict(piece=5, word="Maruoka", text="MARUOKA RUN 5K", dur=3.0),
            dict(piece=9, word="camiseta", text="CAMISETA + MEDALHA\\N+ BRINDES", dur=3.6),
            dict(piece=10, word="FitDance", text="FITDANCE + FUTEVÔLEI", dur=3.6),
            dict(piece=13, word="Apenas", text="APENAS\\NR$ 50,00", dur=2.4, style="Big"),
            dict(piece=14, word="ritmo", text="VEM NO SEU RITMO", dur=2.2, off=-0.3),
            dict(piece=17, word="link", text="GARANTA SUA INSCRIÇÃO", dur=3.0),
            dict(piece=18, word="Arena", text="ARENA ZN • INSCREVA-SE", dur=4.0),
        ]
        images = []
        build("maruoka_v1_pov", edl, callouts, images,
              None,
              dict(img="poster.png", dur=2.6, text="GARANTA SUA INSCRIÇÃO!\\N20/12 • 8H • ARENA ZN"))
    if which in ("v2", "all"):
        edl = [("IMG_7926", 2), ("IMG_7926", 3),
               ("IMG_7928", 0), ("IMG_7928", 1),
               ("IMG_7930", 0),
               ("IMG_7931", 4, (10, 99)), ("IMG_7931", 5), ("IMG_7931", 6), ("IMG_7931", 7), ("IMG_7931", 8),
               ("IMG_7931", 14), ("IMG_7931", 15), ("IMG_7931", 16), ("IMG_7931", 17),
               ("IMG_7931", 20), ("IMG_7931", 21), ("IMG_7931", 22)]
        callouts = [
            dict(piece=1, word="sofá", text="TROCA O SOFÁ PELO TÊNIS!", dur=2.4),
            dict(piece=4, word="Maruoka", text="MARUOKA RUN 5K", dur=2.6),
            dict(piece=10, word="apenas", text="APENAS\\NR$ 50,00", dur=2.2, style="Big"),
            dict(piece=10, word="camiseta", text="CAMISETA + MEDALHA", dur=2.6),
            dict(piece=12, word="kit", text="+ KIT DE SUPLEMENTOS", dur=2.4),
            dict(piece=14, word="Arena", text="20/12 • 8H • ARENA ZN", dur=4.5, off=-1.0),
        ]
        images = [dict(piece=2, word="importa", img="banner.png", crop=(0.05, 0, 0.55, 1), dur=2.4, off=-0.3),
                  dict(piece=2, word="começando", img="poster.png", crop=(0.0, 0.28, 1.0, 0.62), dur=2.4),
                  dict(piece=3, word="galera", img="poster.png", crop=(0.1, 0.0, 0.9, 0.6), dur=3.0),
                  dict(piece=4, word="corrida", img="run.jpg", dur=2.8),
                  dict(piece=5, word="linha", img="programacao.jpg", crop=(0.3, 0.0, 0.95, 0.56), dur=3.0),
                  dict(piece=7, word="Degustação", img="programacao.jpg", dur=3.2),
                  dict(piece=9, word="futevôlei", img="banner.png", crop=(0.08, 0.0, 0.5, 1), dur=2.2),
                  dict(piece=14, word="manda", img="poster.png", crop=(0.0, 0.25, 1.0, 0.6), dur=2.6),
                  dict(piece=15, word="corre", img="banner.png", crop=(0.05, 0, 0.55, 1), dur=2.0, off=-0.6)]
        build("maruoka_v2_reels", edl, callouts, images,
              None,
              dict(img="banner.png", dur=2.6, text="MANDA PRA QUEM VAI\\NCORRER COM VOCÊ!"))
