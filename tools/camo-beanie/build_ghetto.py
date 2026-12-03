#!/usr/bin/env python3
"""Camo-Beanie-Video, Schnitt auf Ghetto Symphony (Owner, 03.12.2026): Fokus auf die Camo-Beanie, Gym als Bühne.
Aufbau wie Gym-Highlight (tools/gym-highlight): Hook auf der Beanie, Burst, schnelle Trainings-Montage,
Beanie-Finale, Logo. Rotes Gym-Licht wird gedämpft, damit das Camo-Muster lesbar bleibt.
Musik legt der Owner in TikTok drunter; hier nur Umgebungston.

Aufruf: build.py RAW_DIR WORK_DIR OUT.mp4
"""
import subprocess, sys, os

RAW, WORK, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOGO = os.path.join(ROOT, "assets", "logo.png")
os.makedirs(WORK, exist_ok=True)

SRC = {  # id -> (Datei, Typ)  sdr = iPhone ohne HDR, red = Gym mit rotem Licht
    "n01": ("IMG_5185.MOV", "red"),     # Spiegel-Selfie
    "n02": ("IMG_5186.MOV", "red"),     # Schrägbank Kurzhantel, 120 fps
    "n03": ("IMG_5187.MOV", "red"),     # Gesicht nah, 1 s
    "n04": ("IMG_5188.MOV", "red"),     # Frontkamera, Kopf kommt in die Kamera, 120 fps
    "n05": ("IMG_5190.MOV", "sdr"),     # von oben
    "n06": ("IMG_5191.MOV", "sdr"),     # Liegestütze vom Boden, 120 fps
    "n08": ("vhs 2026-12-03 042938D6771BAAA746.MOV", "vhs"),  # Gesicht nah
    "n09": ("vhs 2026-12-03 045333BE185E17742D.MOV", "vhs"),  # Bank sitzend
    "n10": ("vhs 2026-12-03 045410A64EE3B320DD.MOV", "vhs"),  # Liegestütze/Rudern
}

H = {"hit": 1}
# Auf den Beat geschnitten: A$AP Rocky – Ghetto Symphony, 128 BPM (songbpm.com)
# Einträge: (clip, start, Länge in BEATS, Tempo, Optionen); Schnitte liegen exakt auf dem Beat-Raster
BPM = 128
BEAT = 60 / BPM
PLAN = [
    # Takt 1–2: Hook (2 Beats), Burst auf Achteln (6 × ½), Beanie richten (3)
    ("n04", 21.10, 2, 0.6, {}),
    ("n08", 1.00, 0.5, 1.0, {}),
    ("n02", 18.50, 0.5, 1.0, {}),
    ("n06", 0.30, 0.5, 1.0, {}),
    ("n01", 2.60, 0.5, 1.0, {}),
    ("n09", 4.50, 0.5, 1.0, {}),
    ("n05", 48.80, 0.5, 1.0, {}),
    ("n05", 47.50, 3, 1.0, {}),
    # Takt 3–6: Trainings-Montage, jeder Schnitt auf einem Beat, Ruck auf dem Schlag
    ("n06", 3.00, 2, 1.0, H),
    ("n10", 4.80, 1, 1.0, H),
    ("n02", 14.00, 1, 1.0, H),
    ("n06", 6.00, 2, 1.0, H),
    ("n10", 6.00, 1, 1.0, H),
    ("n02", 16.00, 1, 1.0, H),
    ("n06", 12.00, 2, 1.0, H),
    ("n10", 8.00, 1, 1.0, H),
    ("n09", 10.00, 1, 1.0, H),
    ("n02", 20.00, 2, 1.0, H),
    ("n06", 9.00, 2, 1.0, H),
    # Takt 7–9: Beanie-Finale
    ("n06", 0.00, 4, 0.25, {}),
    ("n01", 2.00, 3, 1.0, {}),
    # Owner 03.12.: letzte zwei Clips mit Training statt Posen
    ("n02", 22.40, 2, 0.5, H),   # Kurzhanteln am Satzende fallen lassen, Slow-Mo
    ("n04", 11.80, 3, 1.0, H),   # Curls frontal; gleiche Einstellung wie der Hook -> Loop
]
MONTAGE_START = 8
TEXT = ("04\\:23 AM", "DEC 03")  # echte Uhrzeit der VHS-Kamera

# Beats -> exakte Bildanzahl (kumulativ gerundet, damit nichts vom Raster wegdriftet)
_FPS = 30
_cum, _frames = 0.0, []
for _p in PLAN:
    _a = round(_cum * BEAT * _FPS); _cum += _p[2]; _b = round(_cum * BEAT * _FPS)
    _frames.append(_b - _a)
PLAN = [(c, ss, n / _FPS * sp, sp, o) for (c, ss, _, sp, o), n in zip(PLAN, _frames)]

HDR = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
       "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,")
# Clean: dunkler, Lichter gedrückt, entsättigt, kühl (wie Referenz)
G_CLEAN = ("eq=contrast=1.10:saturation=0.70:gamma=0.90,"
           "curves=all='0/0.02 0.25/0.17 0.6/0.52 1/0.86',"
           "colorbalance=rs=-0.05:gs=0.0:bs=0.05:rm=-0.04:bm=0.04:rh=-0.03:bh=0.02,"
           "vignette=PI/4.5")
# VHS: Grünstich etwas Richtung Petrol, Schwarz tiefer
G_VHS = ("eq=contrast=1.08:saturation=0.85:gamma=0.95,"
         "colorbalance=gs=-0.04:bs=0.03:gm=-0.04:bm=0.02,"
         "curves=all='0/0 0.2/0.15 1/0.95',vignette=PI/5")

FPS = 30
parts = []
for i, (cid, ss, dur, speed, opt) in enumerate(PLAN):
    f, kind = SRC[cid]
    src = os.path.join(RAW, f)
    out = os.path.join(WORK, f"seg{i:02d}.mp4")
    if kind == "clean":
        vf = HDR + "scale=1080:1920:flags=lanczos," + G_CLEAN
    elif kind in ("sdr", "red"):
        vf = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920," + G_CLEAN
        if kind == "red":  # rotes Licht dämpfen, Camo-Muster lesbar halten
            vf += ",colorbalance=rs=-0.06:rm=-0.10:rh=-0.06:gm=0.02:bm=0.03,hue=s=0.85"
    else:
        x = opt.get("vhs_x", 120)
        vf = f"crop=360:640:{x}:0,scale=1080:1920:flags=lanczos," + G_VHS
        vf += ",eq=gamma=1.25:brightness=0.02"  # neue VHS-Clips sind sehr dunkel
    vf += f",setpts=(PTS-STARTPTS)/{speed},fps={FPS}"
    if opt.get("hit"):
        # kurzer Ruck: 3 % Reserve, Versatz klingt in ~0,2 s ab
        vf += (",crop=1048:1863:x='16+14*sin(t*70)*exp(-t*14)':y='28+18*cos(t*60)*exp(-t*14)'"
               ",scale=1080:1920:flags=lanczos")
    out_dur = dur / speed
    if "freeze" in opt:
        vf += f",tpad=stop_mode=clone:stop_duration={opt['freeze']}"
        out_dur += opt["freeze"]
    vf += ",format=yuv420p"
    af = "aresample=48000,asetpts=PTS-STARTPTS"
    sp = speed
    while sp < 0.5:
        af += ",atempo=0.5"; sp /= 0.5
    if sp != 1.0:
        af += f",atempo={sp}"
    af += f",apad,atrim=0:{out_dur:.3f}"
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{dur}", "-i", src,
           "-vf", vf, "-af", af, "-frames:v", str(round(out_dur * FPS)), "-t", f"{out_dur:.3f}",
           "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-c:a", "pcm_s16le", "-ac", "2",
           out.replace(".mp4", ".mov")]
    subprocess.run(cmd, check=True)
    parts.append(out.replace(".mp4", ".mov"))

LOGO_D = round(1.5 * BEAT * FPS) / FPS  # 1,5 Beats
# Logo-Schlussbild: schwarz, L in Beige-Weiß, 0,7 s
logo_seg = os.path.join(WORK, "logo.mov")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y",
                "-f", "lavfi", "-i", f"color=black:s=1080x1920:r={FPS}:d={LOGO_D:.4f}",
                "-i", LOGO, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                "-filter_complex", "[1]scale=360:-1[l];[0][l]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]",
                "-map", "[v]", "-map", "2", "-t", f"{LOGO_D:.4f}",
                "-c:v", "libx264", "-crf", "14", "-c:a", "pcm_s16le", logo_seg], check=True)
parts.append(logo_seg)

lst = os.path.join(WORK, "list.txt")
with open(lst, "w") as fh:
    for p in parts:
        fh.write(f"file '{p}'\n")
cat = os.path.join(WORK, "cat.mov")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                "-c", "copy", cat], check=True)

# Endexport: Umgebungston leise (Musik kommt in TikTok drüber), tiefer Schlag aufs Logo
total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                       "-of", "csv=p=0", cat]).decode())
t_logo = total - LOGO_D
boom = (f"aevalsrc='0.9*sin(2*PI*(55-25*t)*t)*exp(-6*t)':s=48000:d=0.7,"
        f"adelay={int(t_logo*1000)}|{int(t_logo*1000)},aformat=channel_layouts=stereo")
FONT = os.path.join(ROOT, "assets", "fonts", "BebasNeue-Regular.ttf")
t_txt = sum(d / sp + o.get("freeze", 0) for (_, _, d, sp, o) in PLAN[:MONTAGE_START])  # Start der Montage
txt = (f"[0:v]drawtext=fontfile='{FONT}':text='{TEXT[0]}':fontsize=110:fontcolor=0xF0CC38:"
       f"shadowcolor=black@0.6:shadowx=4:shadowy=4:x=64:y=300:enable='between(t,{t_txt:.3f},{t_txt+1.8:.3f})',"
       f"drawtext=fontfile='{FONT}':text='{TEXT[1]}':fontsize=64:fontcolor=0xFCF0E4:"
       f"shadowcolor=black@0.6:shadowx=3:shadowy=3:x=68:y=412:enable='between(t,{t_txt+0.25:.3f},{t_txt+1.8:.3f})'[v];")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", cat,
                "-filter_complex", txt +
                f"[0:a]highpass=f=60,loudnorm=I=-22:TP=-3:LRA=11[amb];{boom},volume=0.35[b];"
                f"[amb][b]amix=inputs=2:normalize=0,alimiter=limit=0.9[a]",
                "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "slow", "-b:v", "18M", "-maxrate", "22M", "-bufsize", "36M",
                "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT], check=True)
print("fertig:", OUT, f"{total:.2f}s")
