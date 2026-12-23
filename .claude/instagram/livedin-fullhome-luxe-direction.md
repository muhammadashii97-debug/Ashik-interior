# LIVED IN · Full Home · LUXE minimal direction (Dec 23)

Owner (Dec 23): shared a reference reel ("Perspectives" watermark) and asked for a "more luxury looking minimal reel" without a reshoot.

## What the reference does
- Saved file is a 16:9 landscape film stored sideways (720x1280, content rotated). Shot on a gimbal with a wide lens.
- No text at all, no hands, no people. Music only.
- High-key, airy grade: mean brightness 131 of 255, soft contrast, creamy whites, muted colour, warm wood.
- 34.8 s, about 40 cuts: shots of 0.7 to 1.5 s, the camera always moving (glides, push-ins, tilts, a few roll/whip transitions), with close-up details (lamp, chairs, art) between the wide shots.

## What we can match without a reshoot
1. **Grade "LUXE"** (`tools/grade_lux.py`): high-key, lifted milky blacks, gentle contrast, colour at 80%, cream highlights, the navy wall calmed to slate, soft highlight bloom, no vignette. Built from the clean ungraded files. Sample mean brightness 136.
2. **Gimbal feel**: stronger stabilisation (vidstab smoothing 30), slow motion 0.5x (iPhone clips frame-interpolated to 60 fps), and a constant slow camera move on every shot (push in/out, drift left/right/up/down).
3. **Edit**: only hand-free moments, 1.0 to 1.5 s shots, soft 5-frame dissolves inside a room, whip transitions between rooms, no text except a spaced "LIVED IN" and the end card.
4. Hand-free material: K12, K11, K5, K9, K7, K8, L4, L3, L2, L1, B1, B3, T1b + photos H04, H05, H07.

## What we cannot match without a reshoot
- Wide-lens spacious walkthroughs and ceiling-light shots; close-up decor details; the rooms styled empty.
- Clips with hands (K1, K2, K3, K4, K6, K10) show the storage mechanisms; in the luxe cut they are left out.

## Files
- Sample: `Forma-LivedIn-LUXE-sample.mp4` (20.2 s, 1080x1920), compare sheet `livedin-fullhome-luxe-vs-v2.jpg`.
- Tools: `grade_lux.py`, `render_lux.sh`, `lux_photo.py`, `luxcut.sh` in `livedin-fullhome-tools/`.

## Beat-synced cut (Dec 23)
- Reference track: about 83.4 BPM, first beat 0.10 s, quiet intro, drop at 10.9 s (beat 15).
- `Forma-LivedIn-LUXE-beat.mp4` (26.0 s, silent): every cut on a beat; kitchen and living in the quiet intro, bedroom reveal on the drop, 4 one-beat hero cuts, end card. Tool: `luxcut_beat.py`.
- Music is added in Instagram with "Use audio" on the reference reel, starting at 0:00 (licensed in-app). Not baked into the file.
