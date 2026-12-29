import sys, json, glob, os, wave, subprocess, re, numpy as np
from faster_whisper import WhisperModel
wavdir, out = sys.argv[1], sys.argv[2]
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
prompt = "Maruoka Suplementos, Maruoka Run 5K, Arena ZN, FitDance, futevôlei, Zona Norte, Engenheiro Caetano Álvares, R$ 50."
res = {}
for f in sorted(glob.glob(os.path.join(wavdir, "*.wav"))):
    name = os.path.basename(f)[:-4]
    w_ = wave.open(f); sr = w_.getframerate(); a = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32)/32768
    dur = len(a)/sr
    log = subprocess.run(["ffmpeg","-i",f,"-af","silencedetect=noise=-33dB:d=0.28","-f","null","-"],capture_output=True,text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    if len(en) < len(st): en.append(dur)
    speech = []; cur = 0.0
    for s, e in zip(st, en):
        if s - cur > 0.15: speech.append([cur, s])
        cur = e
    if dur - cur > 0.15: speech.append([cur, dur])
    chunks = []
    for s, e in speech:
        s2, e2 = max(0, s-0.05), min(dur, e+0.05)
        seg = a[int(s2*sr):int(e2*sr)]
        segs, _ = m.transcribe(seg, language="pt", word_timestamps=True, initial_prompt=prompt, vad_filter=False, condition_on_previous_text=False)
        words = []
        for sg in segs:
            for w in sg.words: words.append([round(s2+w.start,2), round(s2+w.end,2), w.word.strip()])
        chunks.append({"s": round(s,3), "e": round(e,3), "text": " ".join(w[2] for w in words), "words": words})
    res[name] = chunks
    print("==", name, flush=True)
    for i, c in enumerate(chunks): print(f"  {i}: {c['s']:.2f}-{c['e']:.2f} | {c['text']}", flush=True)
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
