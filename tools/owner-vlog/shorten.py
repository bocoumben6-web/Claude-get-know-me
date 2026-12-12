"""Nachbearbeitung eines fertigen Builds: Füllwörter rausschneiden + Tempo (z. B. 1,5x).
Aufruf: JOB=<ordner> PLAN=plan_<name> python3 shorten.py
Liest build/video.mp4 (ohne Untertitel), build/mix.wav, build/auto_words.json, build/timeline.json.
Im Plan: FILLER_CUTS = [Zeit, ...] (Ausgabe-Zeit des Builds, ±0,15 s; das Wort an dieser Stelle fliegt raus)
         SPEED = 1.5
Schreibt export/<OUTNAME ohne .mp4>_kurz.mp4"""
import os, sys, json, importlib, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
P = importlib.import_module(os.environ.get("PLAN", "plan"))
JOB = P.JOB; T = JOB + "/build"; OUT = JOB + "/export"
SPEED = getattr(P, "SPEED", 1.5); CUTS = getattr(P, "FILLER_CUTS", [])
SPEED_VOICE = getattr(P, "SPEED_VOICE", SPEED)       # Tempo nur für Sprech-Stellen (z. B. 1.2), Rest SPEED
VOCALS_ONLY = getattr(P, "VOCALS_ONLY", False)       # Musik unter der Stimme entfernen (TikTok-Urheberrecht), per demucs
W, H = 1920, 1080
FONTDIR = os.path.abspath(os.path.dirname(__file__) + "/../../assets/fonts")
words = json.load(open(f"{T}/auto_words.json"))          # [start, end, WORT, satzende]
tl = json.load(open(f"{T}/timeline.json")); TOTAL = tl["total"]

# 1) Schnittstellen. Wortgrenzen pro Füllwort neu und genau bestimmen: kurzes Fenster um die Stelle
#    nochmal transkribieren (die Zeiten aus dem langen Durchlauf sind oft zu früh).
import numpy as np, scipy.io.wavfile as _wf, re
from faster_whisper import WhisperModel
_sr, _a = _wf.read(f"{T}/voice16.wav"); _a = _a.astype(np.float32) / 32768
_m = WhisperModel("large-v3", device="cpu", compute_type="int8") if any(not isinstance(t, (list, tuple)) for t in CUTS) else None
norm = lambda x: re.sub(r"[^a-zäöüß]", "", x.lower())
cuts, drop = [], set()
for t in CUTS:
    if isinstance(t, (list, tuple)):                       # feste Spanne (a, b)
        cuts.append(tuple(t)); drop |= {k for k, w in enumerate(words) if t[0] - 0.05 <= w[0] <= t[1]}; continue
    i = min(range(len(words)), key=lambda k: abs(words[k][0] - t))
    if abs(words[i][0] - t) > 0.15: print("Füllwort nicht gefunden bei", t); continue
    x = _a[int((t - 2) * _sr):int((t + 2) * _sr)]; x = np.concatenate([np.zeros(8000, np.float32), x, np.zeros(8000, np.float32)])
    segs, _ = _m.transcribe(x, language="de", word_timestamps=True, condition_on_previous_text=False)
    loc = [(y.start - 0.5 + t - 2, y.end - 0.5 + t - 2, norm(y.word)) for sg in segs for y in sg.words]
    cand = [k for k, y in enumerate(loc) if y[2] == norm(words[i][2]) or (norm(words[i][2]) == "man" and y[2] == "mann")]
    if cand:
        k = min(cand, key=lambda k: abs(loc[k][0] - t)); st, en = loc[k][0], loc[k][1]
        prev_end = loc[k - 1][1] if k > 0 else st - 0.3; next_st = loc[k + 1][0] if k + 1 < len(loc) else en + 0.3
    else:
        st, en = words[i][0], words[i][1]
        prev_end = words[i - 1][1] if i > 0 else 0; next_st = words[i + 1][0] if i + 1 < len(words) else TOTAL
    a = max(prev_end + 0.03, st - 0.06); b = min(next_st - 0.03, en + 0.06)
    if b - a > 0.08: cuts.append((a, b)); drop.add(i); print(f"raus: {words[i][2]:10s} {a:6.2f}-{b:6.2f}")
cuts.sort()
keep, cur = [], 0.0
for a, b in cuts:
    if a > cur: keep.append((cur, a))
    cur = max(cur, b)
keep.append((cur, TOTAL))

# Stücke an Segmentgrenzen teilen und jedem Stück sein Tempo geben (Sprech-Stellen SPEED_VOICE, Rest SPEED)
bounds = []
for t0, kind, dur, seg in tl["timeline"]:
    bounds.append((t0, t0 + dur, SPEED_VOICE if (kind == "seg" and seg and seg[3] == "voice") else SPEED))
pieces = []
for a, b in keep:
    for s0, s1, sp in bounds:
        lo, hi = max(a, s0), min(b, s1)
        if hi - lo > 0.02: pieces.append((lo, hi, sp))
def remap(t):
    """Zeit im Build -> Zeit im gekürzten Video; in einem Schnitt -> Anfang des nächsten Stücks"""
    acc = 0.0
    for a, b, sp in pieces:
        if t < a: return acc
        if t <= b: return acc + (t - a) / sp
        acc += (b - a) / sp
    return acc

# Musik unter der Stimme entfernen: Stimme per demucs trennen, nur die reine Stimme + eigene Sounds verwenden
MIX = f"{T}/mix.wav"
if VOCALS_ONLY:
    voc = f"{T}/sep/htdemucs/voice_only/vocals.wav"
    if not os.path.exists(voc):
        subprocess.run(["python3", "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", f"{T}/sep", f"{T}/voice_only.wav"], check=True)
    rd = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", "48000", "-"],
                                                capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    raw, vo, vc = rd(f"{T}/mix_raw.wav"), rd(f"{T}/voice_only.wav"), rd(voc)
    n = min(len(raw), len(vo), len(vc)); sfx = raw[:n] - vo[:n]
    g = np.sqrt((vo[:n] ** 2).mean()) / (np.sqrt((vc[:n] ** 2).mean()) + 1e-9)
    mixv = np.clip(vc[:n] * g + sfx, -1, 1)
    _wf.write(f"{T}/mix_vocals_raw.wav", 48000, (mixv * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{T}/mix_vocals_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", f"{T}/mix_vocals.wav"], check=True)
    MIX = f"{T}/mix_vocals.wav"; print("Musik unter der Stimme entfernt (demucs)")

# 2) Bild + Ton schneiden und beschleunigen (Tonhöhe bleibt: atempo). Stück für Stück -> wenig Speicher
del _m; import gc; gc.collect()
parts = []
for k, (a, b, sp) in enumerate(pieces):
    pth = f"{T}/short_{k:03d}.mkv"; parts.append(pth)
    at = f",atempo={sp}" if sp != 1 else ""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{T}/video.mp4",
                    "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", MIX, "-map", "0:v", "-map", "1:a",
                    "-vf", f"setpts=(PTS-STARTPTS)/{sp},fps=30",
                    "-af", f"afade=t=in:d=0.008,afade=t=out:st={max(0, b - a - 0.008):.3f}:d=0.008{at}",
                    "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", pth], check=True)
open(f"{T}/short_list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{T}/short_list.txt", "-c", "copy", f"{T}/short.mkv"], check=True)
for p in parts: os.remove(p)

# 3) Untertitel neu (gleiche Gruppierung wie build.py) + Einblendungen
ws = [w for k, w in enumerate(words) if k not in drop]
ws = [[remap(w[0]), remap(w[1]), w[2], w[3]] for w in ws]
groups, cur = [], []
for i, w in enumerate(ws):
    cur.append(w); gap = ws[i + 1][0] - w[1] if i + 1 < len(ws) else 9
    if w[3] or len(cur) >= 4 or gap > 0.25: groups.append(cur); cur = []
if cur: groups.append(cur)
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
ass = open(f"{T}/subs.ass").read().split("[Events]")[0] + "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
for gi, g in enumerate(groups):
    nxt = groups[gi + 1][0][0] if gi + 1 < len(groups) else 1e9
    for k, w in enumerate(g):
        a = w[0]; b = g[k + 1][0] if k + 1 < len(g) else min(w[1] + 0.25, nxt)
        if b - a >= 0.03:
            ass += f"Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{{\\pos({W // 2},{int(H * 0.86)})}}{' '.join(x[2] for x in g[:k + 1])}\n"
TITLE = getattr(P, "TITLE", None)
if TITLE:
    first = next(remap(t0) for t0, kind, dur, seg in tl["timeline"] if kind == "seg" and seg and seg[3] == "voice")
    a, b = first + 0.1, first + 2.6
    ass += f"Dialogue: 2,{ts(a)},{ts(b)},Title,,0,0,0,,{{\\pos({W // 2},{int(H * 0.40)})\\fad(120,200)}}{TITLE[0]}\n"
    sub = TITLE[1]; step = 0.8 / max(len(sub), 1)
    for k in range(1, len(sub) + 1):
        a2 = a + 0.3 + (k - 1) * step; b2 = a + 0.3 + k * step if k < len(sub) else b
        ass += f"Dialogue: 2,{ts(a2)},{ts(b2)},ChapA,,0,0,0,,{{\\pos({W // 2},{int(H * 0.40) + 160})}}{sub[:k]}\n"
for t0, kind, dur, seg in tl["timeline"]:
    if kind == "seg" and seg and len(seg) > 4 and seg[4]:
        a = remap(t0) + 0.03
        if TITLE and abs(a - (first + 0.1)) < 0.5: a = first + 2.7      # nicht gleichzeitig mit dem Titel
        if "|" in seg[4]:
            tm, act = seg[4].split("|", 1)
            ass += f"Dialogue: 2,{ts(a)},{ts(a + 2.4)},ChapT,,0,0,0,,{{\\pos({W // 2},{int(H * 0.52)})\\fad(150,250)}}{tm}\n"
            ass += f"Dialogue: 2,{ts(a + 0.15)},{ts(a + 2.4)},ChapA,,0,0,0,,{{\\pos({W // 2},{int(H * 0.52) + 105})\\fad(150,250)}}{act}\n"
        else:
            ass += f"Dialogue: 1,{ts(a)},{ts(a + 1.6)},Label,,0,0,0,,{{\\move(-600,78,78,78,0,160)\\fad(0,140)}}{seg[4]}\n"
open(f"{T}/subs_short.ass", "w").write(ass)

name = getattr(P, "OUTNAME", "vlog.mp4").replace(".mp4", "_kurz.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{T}/short.mkv", "-vf", f"subtitles={T}/subs_short.ass:fontsdir={FONTDIR}",
                "-c:v", "libx264", "-crf", "14", "-maxrate", "25M", "-bufsize", "50M", "-preset", "slow", "-profile:v", "high", "-level", "4.2",
                "-r", "30", "-g", "60", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-color_range", "tv", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "256k",
                "-movflags", "+faststart", f"{OUT}/{name}"], check=True)
mus = [[remap(a), remap(b)] for a, b in tl["music"]]
print("Länge %.1f s -> %.1f s" % (TOTAL, remap(TOTAL)))
for a, b in mus: print("Musik %5.2f – %5.2f" % (a, b))
