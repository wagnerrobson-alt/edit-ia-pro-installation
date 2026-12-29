import subprocess, json, os
D = "/tmp/claude-0/-home-user/4a04ac25-9c5a-53a3-81fb-b5b5b855f51a/scratchpad/loc"; FPS = 30
SRC = f"{D}/orig.mp4"
# (início, fim, (zoom0, cx0, cy0), (zoom1, cx1, cy1))  — tempos do vídeo original
SEG = [
    (0.0, 7.7,   (1.00, .5, .5), (1.06, .5, .5)),    # abertura / logo
    (7.7, 11.8,  (1.00, .5, .5), (1.12, .45, .45)),  # uma operação, uma plataforma
    (11.8, 14.0, (1.05, .5, .5), (1.18, .5, .45)),
    (14.0, 18.0, (1.00, .5, .42), (1.35, .5, .40)),  # vitrine: grade de produtos
    (18.0, 23.0, (1.40, .42, .38), (1.55, .58, .45)),
    (23.0, 27.0, (1.45, .30, .45), (1.65, .55, .42)),  # tênis + tamanhos
    (31.9, 34.0, (1.00, .5, .5), (1.08, .5, .5)),    # cartela ENTRADA E SAÍDA
    (34.0, 39.0, (1.55, .42, .30), (1.75, .45, .38)), # formulário / código de barras
    (39.0, 44.0, (1.50, .45, .35), (1.30, .5, .40)),
    (51.9, 54.0, (1.00, .5, .5), (1.08, .5, .5)),    # cartela EMPRÉSTIMOS
    (54.0, 59.5, (1.55, .32, .30), (1.70, .42, .34)), # lista de empréstimos
    (61.7, 64.0, (1.00, .5, .5), (1.08, .5, .5)),    # cartela STYLIST
    (64.0, 68.5, (1.30, .45, .45), (1.50, .52, .40)),
    (68.5, 72.6, (1.50, .45, .50), (1.30, .50, .45)),
    (77.9, 80.0, (1.00, .5, .5), (1.08, .5, .5)),    # cartela RELATÓRIOS
    (80.0, 84.2, (1.65, .30, .45), (1.50, .50, .45)), # gráficos
    (85.9, 90.0, (1.00, .5, .5), (1.04, .5, .5)),    # act3
]
os.makedirs(f"{D}/vp", exist_ok=True); lst = []; t = 0.0; MAP = []
for k, (a, b, (z0, x0, y0), (z1, x1, y1)) in enumerate(SEG):
    n = round(b * FPS) - round(a * FPS); o = f"{D}/vp/s{k:02d}.mp4"
    e = f"(0.5-0.5*cos(PI*on/{n}))"  # suave
    z = f"({z0}+({z1}-{z0})*{e})"; cx = f"({x0}+({x1}-{x0})*{e})"; cy = f"({y0}+({y1}-{y0})*{e})"
    vf = (f"trim={a}:{b + 0.2},setpts=PTS-STARTPTS,fps={FPS},scale=3840:2160:flags=lanczos,"
          f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))':d=1:s=1920x1080:fps={FPS},"
          f"setsar=1,unsharp=5:5:0.6")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", SRC, "-vf", vf, "-an", "-frames:v", str(n), "-c:v", "libx264", "-crf", "16",
                    "-pix_fmt", "yuv420p", "-r", str(FPS), o], check=True)
    lst.append(o); MAP.append([a, b, round(t, 3)]); t += n / FPS; print(k, f"{a}-{b} -> {MAP[-1][2]}", flush=True)
open(f"{D}/vp/list.txt", "w").write("".join(f"file '{x}'\n" for x in lst))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/vp/list.txt", "-c", "copy", f"{D}/video_dyn.mp4"], check=True)
json.dump({"dur": round(t, 3), "map": MAP}, open(f"{D}/dyn_plan.json", "w"))
print("total", round(t, 2))
