"""Vlog 7 (Versandtaschen, Lavish-Orders packen, 01./02.12.2026). Sprach-Bereiche werden automatisch von Pausen > 0,45 s befreit."""
import os, numpy as np, scipy.io.wavfile as _w
JOB = os.environ.get("JOB", "/tmp/claude-0/-home-user-Claude-get-know-me/019e819c-46ae-555e-8d8d-6adb89d74114/scratchpad/vlog7")
CLIPS = JOB + "/clips"
OUTNAME = "vlog7_v1.mp4"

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
    *V("01103646", 0.0, 17.2),        # Guten Morgen ... Versandtaschen holen ... dann LFDY ... Lavish-Pakete wegschicken
    "SWITCH",
    *V("01104035", 0.7, 14.4),        # Versandtaschen von Müller, provisorisch
    "SWITCH",
    *V("01214455", 0.4, 9.3),         # Ich weiß, ich hab gesagt, ich schick das heute ab ... nicht geschafft
    *V("01214455", 9.75, 11.6),       # Aber dafür machen wir das jetzt.
    ("01214528", 0.4, 2.2, "music"),  # Tablet mit Bestellungen
    *V("01214549", 0.0, 7.0),         # meine provisorischen Verpackungen ... trust me, die sehen toll aus
    *V("01224020", 0.3, 22.3),        # erste Bestellung ... Base und Camo ... let me breathe, Bro
    *V("01224256", 0.7, 8.9),         # sieht doch ordentlich aus ... wir achten auf die Umwelt
    *V("01224449", 0.0, 3.8),         # Katze im Karton
    *V("01224542", 0.2, 17.4),        # nächste Bestellung ... Multicolor-Beanie in Weiß ... danke für deine Bestellung
    *V("01224746", 0.0, 28.4),        # hat sich alle Beanies geholt ... Weiß Multicolor ... Camo ... Basic in Schwarz, auch jetzt
    "SWITCH",
    *V("02131621", 0.3, 19.6),        # nächster Tag: es ist soweit, wir bringen die Pakete weg
]
SWITCH_LEN = 0.4
ROTATE = {}
PORTRAIT = set()
NOISE = {}
SUBS = None
PROMPT = "Vlog. Lavish, LFDY, Versandtaschen, Müller, Beanies, Camo, Multicolor, Bestellung."
FIX = {"levish": "Lavish", "fdy": "LFDY", "beans": "Beanies"}
DROP = []
REPLACE = [
    ("DIE TOLL AUSSEHEN", "DIE SEHEN TOLL AUS"),
    ("EINE MIT BASIC", "EINMAL DIE BASIC"),
    ("AUCH GEWÖHNLICH GEMACHT", "AUCH GEMÜTLICH GEMACHT"),
    ("MULTICOLOR -BINI IM REIS", "MULTICOLOR-BEANIE IN WEISS"),
    ("ALLE BINIS GEKOPPT", "ALLE BEANIES GEHOLT"),
    ("ABER DAFÜR", "ABER DAFÜR MACHEN WIR DAS JETZT"),
]
