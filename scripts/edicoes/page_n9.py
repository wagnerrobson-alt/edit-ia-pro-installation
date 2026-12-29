import json, re, sys
D=sys.argv[1]; P=json.load(open(f"{D}/plan.json")); DUR=P["dur"]; SE=P["speech_end"]; caps=P["caps"]
BND=P.get("bounds",[])
ws=[]
for w in caps:
    if ws and w[2].lower().strip(",.")==ws[-1][2].lower().strip(",.") : continue
    if w[2].lower().strip(",.") in ("né","tá?"): continue
    ws.append(w)
groups=[]; cur=[]
for w in ws:
    if cur and any(cur[-1][1]<=x<=w[0]+0.01 for x in BND): groups.append(cur); cur=[]
    if cur and (len(cur)>=3 or w[0]-cur[-1][1]>0.25 or sum(len(x[2]) for x in cur)+len(w[2])>18): groups.append(cur); cur=[]
    cur.append(w)
    if re.search(r"[.!?,]$",w[2]): groups.append(cur); cur=[]
if cur: groups.append(cur)
els=[]; js=[]; tr=[0]
def el(h,s,d):
    tr[0]+=1; els.append(h.replace("§",f'class="clip" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr[0]}"',1))
el('<video id="plate" § src="assets/plate.mp4" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>',0,DUR)
for k,g in enumerate(groups):
    s=g[0][0]; e=groups[k+1][0][0] if k+1<len(groups) else SE; e=min(e,g[-1][1]+0.6); e=max(e,s+0.3)
    txt=" ".join(w[2] for w in g).strip(" ,").rstrip(",")
    txt=txt[0].upper()+txt[1:] if txt else txt
    txt=txt.lower().rstrip(".,")
    for a,b in [("natal","Natal"),("janeiro","janeiro")]: txt=re.sub(r"\b"+a,b,txt)
    el(f'<div id="c{k}" data-cap § style="position:absolute;left:90px;width:900px;top:1400px;text-align:center;font-family:Montserrat;font-weight:700;font-size:62px;line-height:1.15;color:#fff;-webkit-text-stroke:7px rgba(0,0,0,.55);paint-order:stroke fill;text-shadow:0 2px 12px rgba(0,0,0,.7);opacity:0">{txt}</div>',s,e-s)
    js.append(f'tl.fromTo("#c{k}",{{opacity:0,y:14,scale:0.96}},{{opacity:1,y:0,scale:1,duration:0.16,ease:"power2.out"}},{s:.3f});')
el('<div id="fn" § style="position:absolute;left:0;width:1080px;top:1360px;text-align:center;font-family:Montserrat;font-weight:800;font-size:80px;color:#fff;-webkit-text-stroke:7px rgba(0,0,0,.55);paint-order:stroke fill;text-shadow:0 3px 18px rgba(0,0,0,.6);opacity:0">conta comigo</div>',SE,DUR-SE)
el('<img id="lg" § src="assets/logo.png" alt="" style="position:absolute;left:440px;top:1480px;width:200px;height:auto;opacity:0"/>',SE,DUR-SE)
js.append(f'tl.fromTo("#fn",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.6,ease:"power2.out"}},{SE+0.1:.2f});')
js.append(f'tl.fromTo("#lg",{{opacity:0,scale:0.9}},{{opacity:1,scale:1,duration:0.6,ease:"power2.out"}},{SE+0.4:.2f});')
el('<div id="fd" data-layout-ignore § style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000;opacity:0"></div>',0,DUR)
js.append(f'tl.fromTo("#fd",{{opacity:0}},{{opacity:1,duration:0.9,ease:"power1.in"}},{DUR-0.9:.2f});')
page=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>Pra que esperar 2027</title>
<script src="assets/gsap.min.js"></script><style>@font-face{{font-family:Montserrat;src:url("assets/Montserrat-Variable.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:Emoji;src:url("assets/NotoColorEmoji.ttf")}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}[data-cap],#fn{{font-family:Montserrat,Emoji}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join("  "+e for e in els)}
</div><script>const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
window.__timelines["main"]=tl;</script></body></html>'''
open(f"{D}/proj/index.html","w").write(page); print("groups",len(groups))
