---
name: owner-vlog
description: Stil für den zweiten Account des Owners (Owner-Vlogs, Tagesvlog durch die Stadt) – Selfie-Vlog im Gehen, Street-B-Roll mit Musik, Leute treffen, gelbe Wort-für-Wort-Untertitel, GTA-Switch bei Ortswechsel. Verwenden, wenn ein Vlog für den neuen Owner-Account geschnitten wird. Nicht für Lavish-Talking-Head-Videos (dafür owner-content / lavish-setup).
---

# Owner-Vlog (zweiter Account, ab 18.11.2026)

**Eigenes Format, nicht mit Lavish mischen.** Das Lavish Setup (Balken, Hook hinter dem Owner,
Lavish-Logo am Ende) gilt hier **nicht automatisch**. Technik aus `video-schnitt` gilt weiter
(HDR umrechnen, Dubletten prüfen, nie im Wort schneiden, Stimm-Kette aus `lavish-setup`, Export ohne Korn).
Selbstkontrolle vor dem Senden bleibt Pflicht.

## Referenz 1 (vom Owner, 18.11.2026, TikTok, 69 s, München-Tag)
Analysiert aus dem TikTok-Download (1024×576, 16:9 quer, 30 fps).

**Aufbau**
- 0–8 s: Selfie im Gehen (Treppenhaus/Hauseingang), direkt reden, Pfandflaschen abgeben → witziger, echter Einstieg
- 8–23 s: **Stadt-B-Roll ohne Reden** (Ludwigstraße, Café-Terrassen, Odeonsplatz, Radfahrer, BUS-Spur),
  Schnitt alle ca. 1,5–4 s, hier läuft Musik → **das sind die Stellen, wo der Owner Musik drunterlegt**
- 23–40 s: Café: Leute bestellen, Freunde am Tisch, jeder bekommt **seinen Namen als Untertitel** (KARINA, MURAT, ANGELO)
- 40–56 s: Straße, Leute treffen, Outfits zeigen („ZEIG ZEIG“), Close-ups auf Schuhe/Jorts, Lavish getragen („T LAVISH“)
- 56–60 s: Sonnenuntergang, Freund versteckt sich hinter Laterne → kleine Pointe
- 60–69 s: Abschluss als Selfie (Hoodie, anderer Tag/Ort): Ausblick, „gebt euer Bestes, Leute“. Kein Logo, kein CTA.

**Schnitt**
- Nur **harte Schnitte**, ca. 22 Schnitte in 69 s (Ø alle 3 s). Keine Zooms, keine Grafiken, keine Balken.
- Selfie-Teile laufen länger, B-Roll ist schnell geschnitten.
- Kein Grading-Look: natürliche, sonnige iPhone-Farben.

**Untertitel**
- **Bebas Neue, Gelb (wie #F0CC38)**, ohne sichtbare Kontur, ganz leichter Schatten
- **Wort für Wort aufbauend:** „SPANNEND“ → „SPANNEND OKAY“ → „SPANNEND OKAY FALSCHE“, dann neue Zeile von vorn
  (je ca. 1–4 Wörter, eine Zeile)
- Position: **genau mittig** (horizontal und vertikal, ca. 48–50 % von oben), Größe ca. 6 % der Bildhöhe
- Laufen überall, wo gesprochen wird, auch bei Leuten im Hintergrund; Namen der Leute groß als Untertitel

**Ton**
- Musik läuft unter dem ganzen Video, Stimme darüber. In B-Roll-Strecken nur Musik.
- Für unseren Export: Musik-Stellen **stumm** lassen (Owner legt Musik in der App drauf) + Zeitliste mitschicken.

## Referenz 2: „Day in the Life“ (josueschmdt, TikTok, 12.12.2026, 60k Views, 6,4k Likes ≈ 10,6 %)
Footballer + Brandowner (@boazclothing), 29 s, hochkant, nur Musik (kein Reden). Vom Owner zum Lernen geschickt.
**Unsere Grundidee bleibt:** quer 16:9, und wenn der Owner redet, hört man ihn. Übernommen wird nur, was dazu passt:

1. **Vorschau-Hook (0–1,3 s):** ca. 20 Blitz-Schnitte à 2–3 Frames (0,07–0,1 s) mit den stärksten Bildern des ganzen Tages
   (Gym, Spiel, Produkt-Flatlay, Mirror-Selfie, Essen), erst danach startet der Tag. Bei uns: 1–1,5 s Blitz-Montage aus dem
   eigenen Material, ohne Ton bzw. mit Whoosh, dann der erste Sprech-Clip.
2. **Titel mit doppelter Identität:** „DAY IN THE LIFE“ groß, darunter tippt eine Zeile ein („PRO FOOTBALLER“, dann
   „+ BUILDING A BRAND“). Bei uns „DAY IN THE LIFE“ + „BUILDING LAVISH“ (nicht LFDY).
3. **Uhrzeit-Kapitel:** bei jedem neuen Abschnitt zweizeilig mittig im oberen Drittel: Uhrzeit (z. B. „6:00“) + Tätigkeit
   („Wake up + get ready“, „Practise 1+2“, „Link up + Shooting“, „Socialize“, „Last Work Session + Sleep“). Steht 1–3 s,
   Fett, Weiß mit weichem Schatten. Bei uns im Lavish-Look (Bebas Neue, Beige/Gelb), Uhrzeit aus den Aufnahmedaten der Clips.
   Werkzeug: die Einblendung aus `build.py` (5. Feld eines Segments) dafür nutzen.
4. **Rhythmus:** B-Roll-Strecken im Takt geschnitten, ca. 1 Schnitt pro Sekunde, jede Einstellung ein Motiv.
5. **Bildsprache:** Produkt-Flatlays von oben (Pieces + Accessoires auf grauem Boden), Mirror-Selfies im Aufzug,
   POV-Shots (Füße/Hände), Establishing-Shots (Stadion, See, Wald), Laptop mit Design auf dem Bildschirm („Building a brand“),
   ruhiger Schluss nachts. Owner kann solche Shots gezielt mitfilmen.
6. **Brand-Placement:** die eigene Marke kommt im Alltag vor (Shooting, Design am Laptop, Flatlay), ohne Verkaufs-CTA.

**Owner 12.12.2026: ab dem nächsten Vlog Standard.** Umsetzung im Werkzeug:
- Hook: im Plan als erste Segmente 15–20 Blitze `("CLIP", t, t + 0.1, "music")` (3 Frames, stärkste Bilder des Tages, nicht chronologisch).
- Titel: `TITLE = ("DAY IN THE LIFE", "<Zeile>")` erscheint beim ersten Sprech-Clip, Zeile tippt sich ein. Standard-Zeile: **„BUILDING LAVISH“**
  (Owner 23.12.2026: es geht um LAVISH, nicht um LFDY; LFDY nicht in den Titel).
- Kapitel: 5. Feld eines Segments als `"10:12|VERSANDTASCHEN HOLEN"` (Uhrzeit beige groß, Tätigkeit gelb), Uhrzeit aus der Aufnahmezeit.
  Titel und Kapitel sitzen auf Brusthöhe (Titel 40 %, Kapitel 52 % der Bildhöhe), nie über dem Gesicht; Kapitel des ersten Clips kommt erst nach dem Titel.
- Stumme Strecken: ca. 1 Schnitt pro Sekunde.

## Übergang bei Ortswechsel (Stand 19.11.2026)
**Owner-Entscheidung beim ersten Vlog: GTA-Switch raus, stattdessen eine „coole Transition“.** Umgesetzt als
**Whip-Pan** (`whip_frames`): 12 Frames (0,4 s), altes Bild reißt nach links weg, neues zieht von rechts rein,
horizontale Bewegungsunschärfe folgt dem Tempo (Mitte am schnellsten), ein Whoosh in der Mitte.
Ob der GTA-Switch später zurückkommt: offen. Der Owner wollte einen echten GTA-Clip als Vorlage schicken; dann danach bauen.

### Alter Versuch: GTA-Switch (18.11.2026, „wie beim Charakterwechsel in GTA 5“), aktuell nicht verwenden
- Bei **jedem Ortswechsel**. In Referenz 1 nicht zu sehen (dort nur harte Schnitte).
- Umsetzung (`tools/owner-vlog/build.py`, `switch_frames`), 1,0 s bei 30 fps:
  1. **3 Sprünge nach oben** (je 4 Frames, schnell anfahren, weich abbremsen): Kamera fährt aus dem letzten Bild
     hoch in einen Himmel, vertikale Bewegungsunschärfe, bei jedem Sprung ein kurzer heller Ruck
  2. Mit jedem Sprung **entsättigter, kühler, flacher** (GTA-Look), oben fast grau
  3. **Schwenk** über den Himmel (6 Frames, horizontale Unschärfe)
  4. **3 Sprünge runter** ins erste Bild des neuen Orts, Farbe kommt zurück
  5. Ton: pro Sprung ein dumpfer Schlag, Luftzug beim Schwenk (selbst erzeugt, keine Spiel-Sounds)
- **Nicht** mit gespiegelter/verkleinerter Umgebung arbeiten: sieht aus wie ein Kaleidoskop (getestet, verworfen).
- Himmel wird selbst erzeugt (blass, Wolken). Keine Grafiken, Sounds oder Karten aus dem Spiel verwenden.

## Festgelegt (Owner, 18.11.2026)
- **Format quer 16:9** (1920×1080), wie der alte Vlog. **Hochkant-Clips kommen raus** (Owner, 19.11.2026), nicht auf unscharfen Hintergrund setzen.
  Clips mit falscher Drehung (Metadaten) im Bild prüfen: Ist der Inhalt eigentlich quer, richtig drehen und behalten.
- **Kein Logo am Ende**, harter Schluss wie im alten Vlog.
- Stumme Stellen (B-Roll ohne Reden) bekommen Musik vom Owner; Zeitliste mitschicken.
- Untertitel nur, wo die Spracherkennung sicher ist (mit zweitem Durchlauf prüfen); unsichere Stellen dem Owner nennen.

## Werkzeug (Stand Vlog 2, 24.11.2026)
- `tools/owner-vlog/build.py` mit `PLAN=plan_<name> JOB=<ordner> python3 build.py`. Plan pro Vlog als eigene Datei.
- `SUBS = None` -> Untertitel automatisch aus der fertig geschnittenen Stimme (Wortzeiten passen exakt).
  Danach den Wortlaut **immer selbst lesen** und Fehler über `REPLACE`/`FIX` im Plan korrigieren
  (Beispiele: „die haben gekackt“ statt „gar keinen Bock“, „Levelstand/Levish“ statt „Lavish“).
- Clips mit Musik im Original (Tanz/Flex) als stumme B-Roll behandeln, nicht untertiteln.
- Immer zusätzlich eine **Handy-Fassung** (~6 Mbit/s, unter 100 MB) schicken: große Dateien lassen sich in der App nicht laden.

## Einmaliges Format: Parallel-Vlog (29.11.2026, nur dieses Mal, NICHT Standard)
- Zwei Erzähler: Owner (Arbeit im **LFDY Store**) und **Mustafa** (dm, Treffen mit Andi in **Giesing**, dann **Symposia Pop-up**).
- Start mit dem Owner, dann nach Aufnahmezeit und Inhalt hin- und herschneiden, damit man sieht, was beide zur selben Zeit machen.
- Wechsel per Whip-Pan + kurze Einblendung Ort · Uhrzeit (Bebas Neue, gelb), z. B. „LFDY STORE · 14:10“ / „SYMPOSIA POP-UP · 14:12“.
- Wer welchen Clip gefilmt hat: an Gerätedaten (QuickTime-Modell) und Inhalt erkennen.

## Namen & Orte (vom Owner bestätigt)
- Freunde: **Harouna**, Andi, Luis, Mustafa (filmt oft), Joel, Tidi (Kollege im Laden).
- Kunden (Express-Lieferungen, Vlog 9): **Samu**, **Maurus**. Kunden im Bild mit Namen einblenden (Balken oben links).
- Arbeit des Owners: **LFDY Store** (Spracherkennung: „Elfdreit“, „LF2“, „F2I“). Spracherkennung macht aus Harouna „Ronald/Haruna“.
- **Motorworld** (München, Autohalle). Spracherkennung hört „Motorhaut/Motoruhr“.

## Gelernte Regeln (wird laufend durch Feedback ergänzt)
- Hochkant-Clips nicht verwenden (19.11.2026). **Ausnahme (Owner):** Ist ein „Hochkant“-Clip eigentlich quer gefilmt und nur seitlich
  gespeichert (Köpfe liegen im Bild auf der Seite), wird er quer gedreht und verwendet. Jeden Hochkant-Clip daraufhin ansehen.
- **Untertitel unten und kleiner** (Owner, 19.11.2026): Bebas Neue Gelb, Größe 62 bei 1080p, Mitte bei 86 % der Bildhöhe
  (statt groß in der Bildmitte wie in Referenz 1).
- Doppelt hochgeladene Dateien („IMG_xxxx (1).MOV“) prüfen: unterscheiden sich oft nur im Datei-Kopf -> nur einmal verwenden.
- **Stumme B-Roll-Clips kurz halten** (Owner, 19.11.2026): je ca. 1,2–2 s, nur der beste Moment (Umarmung, Pommes füttern …).
  Clips, in denen geredet wird, behalten ihre Länge.
- Clip-Enden prüfen: Kippt/schwenkt die Kamera am Ende weg, vorher schneiden (an einer Wortgrenze).
- **Vlog 5 (29.11.2026):** Owner wollte **1,5x Tempo** und **Füllwörter raus** („so“, „ja“, „ne“, „also“, „ja, Mann“), damit es kürzer wird.
  Werkzeug: `shorten.py` (SPEED, FILLER_CUTS im Plan). Füllwort-Spannen an der Lautstärke-Kurve setzen, Whisper-Wortzeiten liegen bis 0,4 s daneben.
  Bei künftigen Vlogs anbieten bzw. nachfragen, ob das Standard werden soll.
- **TikTok-Urheberrecht (09.12.2026):** TikTok hat Vlog 8 wegen Musik geblockt: unter der Stimme lief Hintergrundmusik
  (Zimmer, Bad, Einkaufszentrum). Ab jetzt in jedem Vlog `VOCALS_ONLY = True` (shorten.py trennt per demucs die Stimme ab,
  nur reine Stimme + eigene Whooshes). Danach prüfen: Rest-Anteil nur noch an den Whoosh-Stellen.
- **Vlog 8:** Sprech-Stellen 1,2x (`SPEED_VOICE = 1.2`), stumme Stellen normal. Ob das Standard wird: Owner fragen.
- **Kunden/Express-Lieferungen (12.12.2026):** Wenn ein Kunde im Clip redet, kommt das rein. Clips, in denen man den Kunden mit dem
  Piece sieht (z. B. Beanie auf), unbedingt verwenden (Social Proof). „Weihnachtsfeier“ nicht als Text einblenden (Owner).
- **Training explosiv (22.12.2026):** Trainings-Clips als Segmente vom Typ `"hype"`: 1,6x Tempo, Punch-in (setzt sich in 0,3 s),
  kurzer weißer Blitz, dumpfer Schlag auf jeden Schnitt; 12–16 Schnitte à 0,8 s Quellmaterial im Wechsel der Übungen, am Ende eine
  Einstellung in normalem Tempo auslaufen lassen.
- Flexen/Form zeigen (23.12.2026): Posen wie das Training mit schnellen Hype-Cuts, Ansage davor und Satz zur Form als Schluss.
- Private Gespräche mit Kumpels und interne Zahlen (z. B. „heute nur 4 Bestellungen“) nicht in den Vlog (Owner 23.12.2026).
- Kein GTA-Switch, solange der Owner ihn nicht wieder freigibt; Whip-Pan als Übergang (19.11.2026).
