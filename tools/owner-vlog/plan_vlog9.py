"""Vlog 9 (Day in the Life: Orders, Express, Shooting mit Luis, Weihnachtsfeier Bowling, 11.12.2026). Sprach-Bereiche werden automatisch von Pausen > 0,45 s befreit."""
import os, numpy as np, scipy.io.wavfile as _w
JOB = os.environ.get("JOB", "/tmp/claude-0/-home-user-Claude-get-know-me/019e819c-46ae-555e-8d8d-6adb89d74114/scratchpad/vlog9")
CLIPS = JOB + "/clips"
OUTNAME = "vlog9_v1.mp4"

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
def L(label, segs):
    segs = list(segs); segs[0] = (*segs[0][:4], label); return segs
def F(c, t): return (c, t, t + 0.1, "music")      # Hook-Blitz: 3 Frames
HOOK = [F("5541", 2.0), F("5611", 3.0), F("5612", 5.0), F("5607", 3.0), F("5543", 2.5), F("5610", 6.5), F("5519", 1.3),
        F("5620", 4.0), F("5598", 2.0), F("5611", 6.0), F("5615", 4.0), F("5544", 1.0), F("5613", 2.0), F("5525", 2.0),
        F("5608", 1.0), F("5520", 5.0), F("5544", 3.5), F("5614", 2.5)]
SEGMENTS = [
    *HOOK,
    *L("14:57|ORDERS VERPACKEN", V("5516", 0.0, 11.0)),       # wir verpacken jetzt Orders ... ich nehm euch mit durch den Tag
    *L("16:06|EXPRESS-LIEFERUNG", V("5519", 0.0, 10.4)),      # Express-Lieferung ... geben wir jetzt auf
    *L("SAMU", V("5520", 0.0, 6.8)),                                     # Kunde der 1. Express-Lieferung redet (Owner: muss rein)
    "SWITCH",
    *L("17:38|SHOOTING MIT LUIS", V("5525", 0.0, 4.4)),       # kleines Content mit Luis
    ("5541", 1.2, 2.3, "music"), ("5543", 1.7, 2.8, "music"), ("5544", 0.8, 1.9, "music"),  # Shooting: drei Beanies (Owner-Upload, ersetzt X001)
    *V("5526", 0.0, 3.4),
    "SWITCH",
    *L("19:00|ORDERS WEGBRINGEN", V("5598", 0.0, 13.5)),      # fertig geshootet ... Orders wegbringen ... bowlen mit der Arbeit
    ("5600", 0.0, 0.5, "music"),
    *L("MAURUS", V("5602b", 0.0, 3.35)),                                   # 2. Express-Lieferung: Kunde mit der Beanie auf (Owner-Upload)
    "SWITCH",
    *L("19:48|TREFFEN MIT DER ARBEIT", V("5607", 0.0, 6.2)),         # Store-Managerin hat den ganzen Tag LFDY getragen
    ("5608", 0.5, 2.0, "music"),
    "SWITCH",
    ("5610", 0.0, 1.6, "music", "20:37|BOWLING MIT DER ARBEIT"),
    ("5611", 2.0, 4.0, "music"), ("5612", 4.0, 5.8, "music"), ("5613", 1.0, 2.6, "music"),
    ("5614", 1.5, 3.0, "music"), ("5615", 3.0, 4.8, "music"),
    *V("5620", 1.9, 11.7),                                    # Genieß diese Runde ... ich gewinne gegen alle ... wir sehen uns
]
TITLE = ("DAY IN THE LIFE", "LFDY STORE + BUILDING LAVISH")
SWITCH_LEN = 0.4
ROTATE = {}
PORTRAIT = set()
NOISE = {}
SUBS = None
PROMPT = "Vlog. Lavish, LFDY, Beanies, Orders, Express-Lieferung, Luis, Weihnachtsfeier, Bowling."
FIX = {"samen": "Samu", "levish": "Lavish", "bienen": "Beanies", "beans": "Beanies", "espresslieferung": "Expresslieferung"}
DROP = ["linksmutsch", "weihnachtsfeier", "weihnachten"]   # Owner: "Weihnachtsfeier" nicht schreiben
REPLACE = [
    ("EXPRESS -LIEFERUNG", "EXPRESS-LIEFERUNG"), ("EXPRESS -LIEFERUNG", "EXPRESS-LIEFERUNG"),
    ("STORE -MANAGERIN", "STORE-MANAGERIN"),
    ("JETZT VOR WEIHNACHTEN", "HEUTE VOR"),
    ("ARBEIT BALLEN", "ARBEIT BOWLEN"),
    ("DIE FRISCHE DÜRRWAHL", "DIE FRISCHEN TYPEN"),
    ("DER KONNTE ES EXTRA ABHOLEN", "DER KOMMT ES EXTRA ABHOLEN"),
    ("EXPRESS EH", "EXPRESS"),
    ("ICH GENIESSE DIESE RUNDE", "GENIESS DIESE RUNDE"),
    ("DANACH GEWINNT ES", "DANACH GEWINNST DU"),
]
VOCALS_ONLY = True      # Musik unter der Stimme raus (TikTok)
SPEED = 1.0
SPEED_VOICE = 1.0
FILLER_CUTS = []
