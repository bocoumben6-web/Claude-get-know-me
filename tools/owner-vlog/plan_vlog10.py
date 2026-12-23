"""Vlog 10 (Day in the Life: Orders packen, Packstation, Gym mit explosivem Training, 22.12.2026). Sprach-Bereiche werden automatisch von Pausen > 0,45 s befreit."""
import os, numpy as np, scipy.io.wavfile as _w
JOB = os.environ.get("JOB", "/tmp/claude-0/s/565868883541/scratchpad/vlog10")
CLIPS = JOB + "/clips"
OUTNAME = "vlog10_v1.mp4"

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
def X(c, t, d=0.8): return (c, t, t + d, "hype")  # Trainings-Schnitt: 1,6x, Punch-in, Blitz, Schlag
HOOK = [F("5858", 6.0), F("5845", 2.0), F("5857", 4.0), F("5842", 1.0), F("5856", 3.0), F("5841", 5.0), F("5858", 11.0),
        F("5846", 0.3), F("5848", 1.0), F("5844", 41.0), F("5857", 9.0), F("5849", 4.0), F("5856", 8.0), F("5845", 0.5),
        F("5858", 15.0), F("5847", 5.0)]
SEGMENTS = [
    *HOOK,
    ("5840", 3.0, 4.6, "music"),                                   # Pakete packen
    *L("13:41|ORDERS PACKEN", V("5841", 2.0, 7.5)),              # ich kann nicht mehr ... keine Kraft mehr (Gespräch + "4 Bestellungen" raus, Owner)
    ("5839", 1.0, 2.6, "music"),                                   # Versandlabel
    "SWITCH",
    ("5843", 2.0, 3.5, "music", "14:10|PACKSTATION"),
    ("5844", 12.0, 13.6, "music"), ("5842", 0.3, 1.8, "music"), ("5846", 0.0, 1.2, "music"),
    *V("5845", 0.0, 7.2),                                          # Yoshi, komm mal her
    "SWITCH",
    *L("20:53|GYM", V("5847", 0.7, 8.9)),                          # eigentlich geh ich gar nicht so früh ... run it up
    *V("5849", 0.0, 13.8),                                         # Gameplan: aufwärmen auf dem Fahrrad, dann fangen wir richtig an
    # Training explosiv (Owner 22.12.): kurze Schnitte im Wechsel, 1,6x, Punch-in, Blitz
    X("5848", 0.2, 0.9) + ("20:56|TRAINING",),
    X("5857", 1.5), X("5856", 2.0), X("5858", 1.0), X("5857", 4.5), X("5848", 1.1, 0.8), X("5856", 6.0),
    X("5858", 4.0), X("5857", 8.0), X("5856", 9.5), X("5858", 7.5), X("5857", 12.0), X("5858", 11.0),
    X("5856", 11.0), X("5857", 14.5), X("5858", 14.0, 1.0),
    # Form zeigen (Owner-Upload IMG_5860): Ansage, Posen mit Cuts (hype), Satz zur Form als Schluss
    *V("5860", 0.0, 4.1),                                          # Also wir sind fertig, ich zeig euch jetzt meine Form
    X("5860", 5.0), X("5860", 8.4), X("5860", 10.2), X("5860", 12.0), X("5860", 13.6), X("5860", 15.4),
    X("5860", 17.2), X("5860", 19.0), X("5860", 20.2), X("5860", 21.8), X("5860", 23.0), X("5860", 25.0),
    *V("5860", 26.8, 33.4),                                        # Wir müssen noch in einen Cut reingehen ... und dann geht's weg
]
TITLE = ("DAY IN THE LIFE", "BUILDING LAVISH")   # Owner 23.12.: es geht um LAVISH, nicht LFDY
SWITCH_LEN = 0.4
ROTATE = {}
PORTRAIT = set()
NOISE = {}
SUBS = None
PROMPT = "Vlog. Lavish, Orders, Bestellungen, Packstation, Yoshi, Gym, Gameplan, Fahrrad, run it up."
FIX = {"levish": "Lavish", "vorhaben": "Form"}
DROP = []
REPLACE = [
    ("2 -MINUTEN -BESTELLUNG", "2-MINUTEN-BESTELLUNG"),
    ("FAHRRAD ZU DIENSTPUNKTEN", "FAHRRAD"),
    ("EIN BISSCHEN LERNT", "EIN BISSCHEN LEERER WIRD"),
    ("DAS ZEIGE ICH JETZT MAL VOR", "ICH ZEIGE EUCH JETZT MEINE FORM"),
    ("NOCH EINEN CUT REINGEHEN", "NOCH IN EINEN CUT REINGEHEN"),
    ("ODER JA LEISE OKAY SONST MANCHMAL WO NEIN", "NEIN"),
]
VOCALS_ONLY = True
SPEED = 1.0
SPEED_VOICE = 1.0
FILLER_CUTS = []
HYPE_SPEED = 1.6
