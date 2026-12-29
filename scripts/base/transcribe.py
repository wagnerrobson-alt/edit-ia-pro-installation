import sys, json, glob, os, wave, numpy as np
from faster_whisper import WhisperModel
wavdir, out = sys.argv[1], sys.argv[2]
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
res = {}
prompt = "Maruoka Suplementos, Maruoka Run 5K, Arena ZN, FitDance, futevôlei, Zona Norte, Avenida Engenheiro Caetano Álvares."
for f in sorted(glob.glob(os.path.join(wavdir, "*.wav"))):
    w_=wave.open(f); a=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(a, language="pt", word_timestamps=True, initial_prompt=prompt, vad_filter=False)
    words = []; text = []
    for s in segs:
        text.append(s.text.strip())
        for w in s.words: words.append([round(w.start,2), round(w.end,2), w.word.strip()])
    name = os.path.basename(f)[:-4]
    res[name] = {"text": " ".join(text), "words": words}
    print(name, "|", res[name]["text"], flush=True)
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
