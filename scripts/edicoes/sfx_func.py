import numpy as np, subprocess, sys, wave, os
S = "/root/.claude/skills/editor-video/assets/sfx/woven"; OUT = sys.argv[1]; SR = 48000; DUR = 20.0
def load(n):
    raw = subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f"{S}/{n}.wav","-ac","2","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32).reshape(-1,2)/32768
mix = np.zeros((int(SR*DUR),2),np.float32)
def put(n, at, db):
    a = load(n); i = int(round(at*SR)); 
    if i < 0: a = a[-i:]; i = 0
    j = min(len(mix), i+len(a)); mix[i:j] += a[:j-i]*(10**(db/20))
def peak(n):
    a = np.abs(load(n)).max(1); return int(np.argmax(a))/SR
pw, pf = peak("swish-whoosh-large"), peak("fast-whoosh")
for t in (2.967, 5.867, 9.067, 15.1):
    put("swish-whoosh-large", t-pw, -16)
for t in (0.733, 1.367, 2.333):
    put("fast-whoosh", t-pf, -16)
put("bass-impact", 11.9, -9); put("deep-whoosh", 11.9-peak("deep-whoosh"), -16)
put("bass-impact", 17.967, -12)
mix = np.clip(mix, -1, 1)
with wave.open(OUT,"wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print("sfx ok", round(pw,3), round(pf,3))
