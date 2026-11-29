"""Vlog 5 (Parallel: Ben im LFDY Store / Mustafa beim Symposia Pop-up, 28.11.2026). Sprach-Bereiche werden automatisch von Pausen > 0,45 s befreit."""
import os, numpy as np, scipy.io.wavfile as _w
JOB = os.environ.get("JOB", "/tmp/claude-0/-home-user-Claude-get-know-me/019e819c-46ae-555e-8d8d-6adb89d74114/scratchpad/vlog5")
CLIPS = JOB + "/clips"
OUTNAME = "vlog5_v1.mp4"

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
    """Einblendung Ort/Uhrzeit auf das erste Segment"""
    segs = list(segs); segs[0] = (*segs[0][:4], label); return segs
B, M = "11281", "11290"   # Dateinamen: Monat/Tag + Uhrzeit (Ben = iPhone 17 Pro, Mustafa = WhatsApp-Videos)
SEGMENTS = [
    # BEN morgens
    *L("BEN · FR 10:12", V("11281012180", 0.0, 23.0)),       # Guten Morgen ... Mustafa und Andi noch nicht wach ... vertreten Lavish
    "SWITCH",
    *L("MUSTAFA · FR", V("11290110441", 0.0, 10.5)),            # war schon im Gym ... ich weiß nicht, was der labert
    "SWITCH",
    *L("BEN · LFDY STORE · FR 14:43", V("11281443470", 0.0, 11.6)),   # Ich kann nicht mehr. Es ist zu viel los.
    "SWITCH",
    *L("MUSTAFA · DM · FR 16:13", V("11281613390", 0.0, 6.8)),         # ich bin hier am Arbeiten
    *V("11281613500", 0.0, 4.6),                           # Plakate drucken, QR-Code
    *V("11281613560", 0.0, 4.8),                           # so sehen die Plakate aus ... treffen uns mit Andi
    *V("11290110440", 0.0, 2.0),                           # Auf dem Weg zu Andi
    *V("11290110442", 0.0, 7.0),                           # Andi, Andi, Andi (Auto)
    "SWITCH",
    ("11281618050", 11.0, 14.5, "music", "SYMPOSIA POP-UP · FR 16:18"),
    *V("11290110443", 0.0, 12.5),                          # Wir bauen jetzt alles auf ... Ben, du musst mehr investieren
    *V("11281618160", 0.0, 5.0),                           # Das Ding haben wir aufgestellt ... for the culture
    *V("11281620330", 0.0, 13.5),                          # Endergebnis, Pieces, QR-Codes ... haben wir gekocht?
    *V("11281621000", 0.0, 2.6),                           # Wir haben gekocht, jetzt müssen wir sie nur noch loswerden
    ("11281621390", 3.5, 6.5, "music"),                    # Leute beim Pop-up
    ("11290110445", 3.0, 5.0, "music"),
    "SWITCH",
    *L("BEN · LFDY STORE · FR 16:51", V("11281651140", 7.5, 13.7)),   # ist jetzt nicht mehr so viel los
    "SWITCH",
    *L("BEN · FR NACHT", V("11290102380", 0.0, 32.4)),       # Fazit: hat sich nicht gelohnt ... etwas anderer Vlog
]
SWITCH_LEN = 0.4
ROTATE = {}
PORTRAIT = set()
NOISE = {}
SUBS = None
PROMPT = "Vlog. Lavish Pop-up, Symposia, Mustafa, Andi, Ben, LFDY, dm, QR-Code, Flanell."
FIX = {"lelich": "Lavish", "levish": "Lavish", "undi": "Andi"}
DROP = []
REPLACE = [
    ("MORGEN", "GUTEN MORGEN"),
    ("10 12 UHR", "10:12 UHR"),
    ("UHR ZÄHLT", "UHRZEIT"),
    ("JETZT WO DIE ANDEREN", "BIS JETZT WO DIE ANDEREN"),
    ("IHR HABT DAS SCHON MAL AUFGEBAUT", "HIER IST DAS SCHON MAL AUFGEBAUT"),
    ("JETZT BESTELLT", "JETZT AUFGESTELLT"),
    ("YEAH YEAH YEAH YEAH YEAH YEAH YEAH", "YEAH YEAH YEAH"),
    ("WER ANDI ABFACKEN WILL", "WENN DER ANDI ABFACKEN WILL"),
    ("NA GEKOCHT", "NA KLAR"),
    ("UND KOMM ALSO", "ALSO"),
    ("WANN ANDERS", "WOANDERS"),
]

# Owner 29.11.: Füllwörter raus + 1,5x Tempo (shorten.py)
SPEED = 1.5
FILLER_CUTS = [   # feste Spannen, an der Lautstärke-Kurve der Stimme gesetzt (Whisper-Zeiten lagen bis 0,4 s daneben)
    (14.70, 15.45),    # Ja,
    (28.41, 28.70),    # ne
    (91.14, 91.44),    # ne?
    (92.10, 92.46),    # ja, ja,
    (107.80, 109.45),  # ne? (Oh) komm, also
    (127.00, 127.75),  # Ja, Mann.
]
