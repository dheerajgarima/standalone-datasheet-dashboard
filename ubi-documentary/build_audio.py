"""Assemble narration clips + a generated lo-fi music bed into one track and write timeline.json."""
import json, subprocess, numpy as np
SR = 44100
def load(path):
    raw = subprocess.check_output(["ffmpeg","-v","error","-i",path,"-f","f32le","-ac","1","-ar",str(SR),"-"])
    return np.frombuffer(raw, dtype=np.float32).copy()

script = json.load(open("script.json"))
LEAD, GAP, TAIL = 0.7, 0.4, 1.1
voice, timeline, t = [], [], 0.0
for s in script:
    start = t; lines = []; t += LEAD
    for i, (who, txt) in enumerate(s["lines"]):
        if i: t += GAP
        clip = load(f"audio/{s['id']}_{i}.mp3")
        lines.append({"who": who, "text": txt, "start": round(t - start, 3), "dur": round(len(clip)/SR, 3)})
        voice.append((t, clip)); t += len(clip)/SR
    t += TAIL
    timeline.append({"id": s["id"], "start": round(start, 3), "dur": round(t - start, 3), "lines": lines})
total = t + 1.5
N = int(total*SR)
vo = np.zeros(N, np.float32)
for st, c in voice:
    i = int(st*SR); vo[i:i+len(c)] += c

# ---- music bed: 84 bpm lo-fi pad + soft kick + hat ----
bpm = 84; beat = 60/bpm; bar = beat*4
chords = [[57,60,64,67],[53,57,60,64],[50,53,57,60],[55,59,62,65]]  # Am7 Fmaj7 Dm7 G7
mus = np.zeros(N, np.float32); tt = np.arange(N)/SR
f = lambda m: 440*2**((m-69)/12)
rng = np.random.default_rng(7)
nbars = int(total/bar)+1
for b in range(nbars):
    s0 = int(b*bar*SR); L = int(bar*SR); seg = np.arange(L)/SR
    env = np.minimum(1, seg/0.6)*np.minimum(1, (bar-seg)/0.5)
    for m in chords[b % 4]:
        w = np.sin(2*np.pi*f(m)*seg) + 0.3*np.sin(2*np.pi*2*f(m)*seg+0.3)
        w *= 1+0.004*np.sin(2*np.pi*0.7*seg)
        mus[s0:s0+L] += (0.05*w*env)[:max(0, min(L, N-s0))]
    bass = np.sin(2*np.pi*f(chords[b%4][0]-12)*seg)*np.exp(-seg*1.2)*0.12
    mus[s0:s0+L] += bass[:max(0, min(L, N-s0))]
    for k in range(4):
        ks = s0+int(k*beat*SR); kl = int(0.25*SR); kt = np.arange(kl)/SR
        if k in (0, 2):
            kick = np.sin(2*np.pi*(50+90*np.exp(-kt*30))*kt)*np.exp(-kt*12)*0.35
            mus[ks:ks+kl] += kick[:max(0, min(kl, N-ks))]
        for h in (0, 0.5):
            hs = ks+int(h*beat*SR); hl = int(0.05*SR)
            hat = rng.standard_normal(hl)*np.exp(-np.arange(hl)/SR*90)*0.03
            mus[hs:hs+hl] += hat[:max(0, min(hl, N-hs))]
# lowpass-ish smoothing for a warm lo-fi feel
k = np.ones(6)/6; mus = np.convolve(mus, k, mode="same").astype(np.float32)
# duck music under voice
act = np.convolve((np.abs(vo) > 0.01).astype(np.float32), np.ones(int(0.3*SR))/(0.3*SR), mode="same")
duck = 1 - 0.6*np.clip(act*4, 0, 1)
fade = np.minimum(1, tt/2)*np.minimum(1, (total-tt)/3)
mix = vo*1.0 + mus*duck*fade*0.55
mix /= max(1e-6, np.abs(mix).max()/0.95)
(mix*32767).astype(np.int16).tofile("audio/_mix.raw")
subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar",str(SR),"-ac","1","-i","audio/_mix.raw","-c:a","libmp3lame","-b:a","160k","soundtrack.mp3"], check=True)
json.dump({"total": round(total, 3), "scenes": timeline}, open("timeline.json","w"), indent=1)
print("total", round(total, 1), "s")
