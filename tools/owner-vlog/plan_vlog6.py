"""Vlog 6 (Sonntag: Verpackungen, dm, Frust-Essen, 29.11.2026). Sprach-Bereiche werden automatisch von Pausen > 0,45 s befreit."""
import os, numpy as np, scipy.io.wavfile as _w
JOB = os.environ.get("JOB", "/tmp/claude-0/-home-user-Claude-get-know-me/019e819c-46ae-555e-8d8d-6adb89d74114/scratchpad/vlog6")
CLIPS = JOB + "/clips"
OUTNAME = "vlog6_v1.mp4"

def _autocut(c, a, b, min_sil=0.45, keep=0.15):
    """Pausen im Bereich a..b rausnehmen (Schwelle relativ zum Clip), Wortenden bleiben (keep)."""
    sr, x = _w.read(f"{CLIPS}/IMG_{c}.wav"); x = x.astype(np.float32) / 32768
    n = int(sr * 0.02); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x) - n, n)])
    d = np.convolve(20 * np.log10(e + 1e-9), np.ones(5) / 5, "same")
    lo, hi = np.percentile(d, 10), np.percentile(d, 90); q = d < lo + 0.3 * (hi - lo)
    segs, cur, i = [], a, int(a / 0.02)
    while i < min(len(q), int(b / 0.02)):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            s0, s1 = i * 0.02, min(j * 0.02, b)
            if s1 - s0 >= min_sil and s0 > a + 0.1 and s1 < b - 0.1:
                segs.append((c, round(cur, 2), round(s0 + keep, 2), "voice")); cur = s1 - keep
            i = j
        else: i += 1
    segs.append((c, round(cur, 2), b, "voice"))
    return segs

V = _autocut
SEGMENTS = [
    *V("201036", 0.0, 19.3),          # Sonntag, minus 1 Grad, keine Verpackungen mehr ... deswegen nehme ich euch mit
    "SWITCH",
    ("210837", 1.0, 3.0, "music"),    # unterwegs
    ("213954", 0.0, 1.76, "music"),   # dm Kassen
    *V("213958", 0.5, 15.0),          # Wir sind jetzt im dm angekommen ... I will try my best
    *V("214111", 1.0, 17.8),          # Frust. Die haben das einfach nicht ... jetzt wird Frust gegessen (quer gedreht)
    "SWITCH",
    *V("215958", 0.0, 7.9),           # Burger King, Hot Brownie mit Eis und Pommes
    *V("220400", 1.5, 23.2),          # Eigentlich esse ich keine Burger ... ich habe Frust
    "SWITCH",
    *V("230614", 0.5, 10.1),          # Ich muss morgen früh aufstehen, Orders ... bis morgen
]
SWITCH_LEN = 0.4
ROTATE = {"214111": "transpose=2"}
PORTRAIT = set()
NOISE = {}
SUBS = None
PROMPT = "Vlog. dm, Verpackungen, Orders, Beanies, Burger King, Hot Brownie, Lavish."
FIX = {"levish": "Lavish", "beans": "Beanies", "hauptbroni": "Hot Brownie", "haubbräune": "Hot Brownie"}
DROP = []
REPLACE = [("MÖLLER", "MÜLLER"), ("HABE FRUCHT", "HABE FRUST"), ("IN DM HABEN DIE", "DM HABEN DIE")]
SPEED = 1.0          # Owner 30.11.: nur Füllwörter raus, normales Tempo
FILLER_CUTS = [(74.62, 75.25)]   # "Ja," vor "Leute" (weitere Füllwörter kleben am Nachbarwort -> drin gelassen)
