"""Vlog 8 (Restock, Rasur fürs Shooting, Packstation, Geburtstag, Tollwood, 09.12.2026). Sprach-Bereiche werden automatisch von Pausen > 0,45 s befreit."""
import os, numpy as np, scipy.io.wavfile as _w
JOB = os.environ.get("JOB", "/tmp/claude-0/-home-user-Claude-get-know-me/019e819c-46ae-555e-8d8d-6adb89d74114/scratchpad/vlog8")
CLIPS = JOB + "/clips"
OUTNAME = "vlog8_v1.mp4"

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
    *V("5299", 5.8, 27.6),            # Beanies/Restock angekommen ... Bestellungen ... Fotos, Geburtstag, Sachen wegbringen
    "SWITCH",
    *V("5300", 0.3, 16.2),            # Fotos, ich bin heute das Model ... frisch machen
    ("5301", 3.0, 4.8, "music"),      # Rasierer
    ("5302", 30.0, 31.8, "music"),    # Rasiermesser
    ("5303", 12.0, 13.8, "music"),
    ("5304", 30.0, 32.0, "music"),    # fertig
    "SWITCH",
    *V("5421", 3.5, 11.6),            # Packstation, Orders wegschicken
    ("5422", 2.2, 4.0, "music"),      # Packstation (Erklärung mit dem Handy raus, Owner: egal)
    ("5423", 0.5, 2.5, "music"),      # Paket einscannen (quer gedreht)
    "SWITCH",
    *V("5424", 0.7, 6.0),             # Kette fürs Fit
    *V("5425", 0.0, 5.4),             # Danke für die Beanies
    "SWITCH",
    *V("5427", 0.0, 6.3),             # Happy Birthday ... Essen geht auf dich (quer gedreht)
    "SWITCH",
    *V("5458", 0.0, 4.0),             # Beim Tollwood mit den Jungs, Geburtstag ausklingen lassen
    ("5459", 0.3, 2.3, "music"),
    ("5460", 0.0, 2.1, "music"),      # Schluss
]
SWITCH_LEN = 0.4
ROTATE = {"5423": "transpose=2", "5427": "transpose=1"}
PORTRAIT = set()
NOISE = {}
SUBS = None
PROMPT = "Vlog. Lavish, Beanies, Restock, Packstation, Orders, Tollwood, Geburtstag."
FIX = {"levish": "Lavish", "bienen": "Beanies", "beans": "Beanies", "resort": "Restock", "tollwut": "Tollwood"}
DROP = ["nigga"]
REPLACE = [
    ("DAS MAL", "DAS MODEL"),
    ("MEIN DANKE", "DANKE"),
    ("TOLLWOOD MIT DEM GEBURTSTAG", "TOLLWOOD MIT DEN JUNGS GEBURTSTAG"),
    ("ZEIT ZU HEUTE ESSEN", "HEUTE ESSEN"),
]

# Owner 09.12.: TikTok meldet urheberrechtliche Sounds -> Musik unter der Stimme raus; Sprech-Stellen 1,2x
VOCALS_ONLY = True
SPEED = 1.0
SPEED_VOICE = 1.2
FILLER_CUTS = []
