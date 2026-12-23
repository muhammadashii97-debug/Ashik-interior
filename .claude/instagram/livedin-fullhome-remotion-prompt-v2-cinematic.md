# LIVED IN · Full Home · CINEMATIC build prompt v2 (Remotion) · post Mon Jan 4, 7:30 pm

Replaces v1 (`livedin-fullhome-remotion-prompt.md`). Owner feedback on cut 1 (Dec 23): "like a teaching video, I need a cinematic view experience, 2 frames are landscape, overall I didn't like it."

What was wrong in cut 1, and the fix:
| Cut 1 | v2 |
|---|---|
| Question + answer + tip box + 2-3 pins + floor map + counter on almost every shot | No questions, tips, pins, map, counter, checklist. Only 4 room titles and 6 tiny feature words in the whole film |
| Bare build photos (K09, K10 and the before/after slider) showed as landscape pictures inside the portrait frame | Build photos and before/after are removed. Only the 21 graded clips + 3 portrait photos, all 1080×1920, always full screen |
| Number roll showed "19" and "10" before 11 | No number animation |
| Every shot same length, same slide-up text | Rhythm: fast quick-bite hook, then long slow-motion shots, match cuts, a speed drop, light leaks, room-to-room whip and zoom-through transitions |

Length 54.0 s (1620 frames at 30 fps), 1080×1920.

---

## PART A · Files for the bot (only these)

| Folder | Files |
|---|---|
| `public/clips/` | The 21 files from **FullHome-graded-v2-pack.zip** (`clip_K1-graded.mp4` … `clip_T1b-graded.mp4`) |
| `public/photos/` | `H04-storage-bed-open-graded-1080x1920.jpg`, `H05-storage-bed-angle2-graded-1080x1920.jpg`, `H07-wardrobe-inside-graded-1080x1920.jpg` (in the same pack) |
| `public/brand/` | Forma Studio logo, PNG, transparent |
| `public/sfx/` | Royalty-free: whoosh ×3, sub-bass hit ×2, soft riser, reverse swell, light shimmer, drawer glide, wood slide, gas-strut lift |

Do **not** add any other photo or video (no "before" photos, no build photos). They are landscape and break the portrait look.

---

## PART B · Paste into the editing bot

```
Build a Remotion project "forma-livedin-cinematic": one composition "LivedIn", 1080x1920, 30 fps,
durationInFrames 1620 (54.0 s). This is a CINEMATIC film, not a tutorial: let the home speak.
Very little text, long slow-motion shots, every cut on the music beat.

=== HARD RULES ===
1. Use ONLY the 21 clips in public/clips and the 3 photos in public/photos. No other images.
2. Before building, run: for f in public/clips/* public/photos/*; do ffprobe -v error -select_streams v:0
   -show_entries stream=width,height -of csv=p=0 "$f"; done
   Every line must read 1080,1920. If one doesn't, stop and report it; never letterbox or pillarbox.
3. Every <OffthreadVideo> and <Img>: position absolute, width 1080, height 1920, objectFit "cover".
   Never "contain", never a blurred background fill, never bars. Every frame is full-bleed portrait.
4. NOT allowed anywhere: question lines, answer titles, tip cards, callout pins, floor map, counters,
   number rolls, checklists, before/after sliders, blueprint lines, progress bar, emojis.
5. No colour filters: the clips are final-graded. Mute all clip audio.
6. Cut grid = 120 BPM: 1 beat = 15 frames. Every hard cut is on a multiple of 15 frames (all
   timings below already are).

=== PREP (run first) ===
npx create-video@latest (blank, TypeScript). Install @remotion/transitions, @remotion/motion-blur,
@remotion/light-leaks, @remotion/google-fonts. Fonts: Playfair Display (400 italic, 600),
Montserrat (300, 500).
Smooth slow motion for the 30 fps iPhone clips (DJI clips are already 60 fps):
for c in L1 L2 L3 L4 B1 B3 T1b K9 K10; do
  ffmpeg -i public/clips/clip_${c}-graded.mp4 -vf "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
    -c:v libx264 -crf 14 -an public/clips/clip_${c}-60.mp4; done
Watch each -60 file. If edges wobble on one, use its original file at rate 0.6 instead of 0.5.
"-60" below means: use that file.

=== CAMERA LANGUAGE (apply to every shot) ===
- Slow motion: playbackRate 0.5 unless the timeline says otherwise.
- Every shot has a slow, eased camera move (Easing.inOut(Easing.cubic)) on its own wrapper:
  push-in scale 1.00 -> 1.06, plus a 20-30 px drift (alternate: left, right, up) so no two
  shots in a row move the same way. Photos: push 1.00 -> 1.10 with a 30 px drift.
- No shot is static. No shot shows text in its first 8 frames (let the image land first).

=== TEXT (only these) ===
A) Hook words: Playfair Display 600, 108px, white, letter-spacing -1px,
   text-shadow 0 6px 30px rgba(0,0,0,.45), centred at y 860.
B) Film title: "LIVED IN" Montserrat 300, 84px, cream #F6EFE6, letter-spacing animates 60px -> 22px
   over 40 frames, with filter blur 10px -> 0 and opacity 0 -> 1. Under it,
   "A FORMA HOME · COIMBATORE" Montserrat 500, 22px, letter-spacing 8px, gold #C9A46A, fades in 10 frames later.
C) Room titles (4): Montserrat 300, 30px, cream, letter-spacing 18px, centred at y 1560 (lower third),
   with a 1px gold line above that draws from 0 -> 140px wide. Same blur-to-sharp + spacing animation
   as B (24 frames), hold, fade out over 12 frames.
D) Feature words (6 in the whole film): Playfair Display 400 italic, 40px, white 92%, left-aligned
   at x 90, y 1480, a 2px gold line 0 -> 60px draws before the word (8 frames), the word rises 16px
   and fades in (12 frames), holds, fades out (10 frames). Soft shadow, no box.
E) Final line + end card (see timeline).
Keep all text inside x 80-1000, y 220-1560 except the room titles. Never over a hand or moving door.

=== TRANSITIONS ===
- Cut: hard cut on the beat (most of the film).
- Match cut: cut on the motion (door opening -> drawer opening) so the movement continues.
- Flash cut (hook only): 2-frame white flash 0.85 -> 0 + scale punch 1.05 -> 1.00 in 6 frames.
- Source times below were checked frame by frame: each one starts just before the action.
- Speed drop: the last hook shot plays at 2.0x, then snaps to 0.4x on the beat with a sub-bass hit.
- Whip pan: outgoing translateX 0 -> -1080, incoming 1080 -> 0, 8 frames, wrapped in
  <CameraMotionBlur shutterAngle={270} samples={8}>.
- Zoom-through: outgoing scale 1 -> 1.6 + blur 0 -> 14px, incoming scale 1.6 -> 1 + blur 14 -> 0,
  10 frames total, with motion blur, on a whoosh.
- Light-leak dissolve: <LightLeak> (from @remotion/light-leaks) in a 20-frame overlap on top of a
  cross-dissolve. If the package isn't available, use a warm radial gradient (#FFD9A0 -> transparent),
  mix-blend-mode screen, opacity 0 -> 0.7 -> 0, drifting left to right.
- Dip to light: 8 frames up to warm white (#FFF4E6, opacity 0.9) and back down.

=== TIMELINE (frames, 30 fps) ===

--- HOOK · quick bite (0-120) --- 8 shots x 15 frames, rate 1.5, Flash cut on every cut
   0- 15  clip_K3 from 1.3 s            pantry doors swing open on the jars (bright first frame)
  15- 30  clip_K1 from 2.1 s            hand lifts the rolling shutter
  30- 45  clip_K6 from 0.9 s            drawer glides out
  45- 60  clip_K10-60 from 1.5 s        loft doors lift
  60- 75  H04 photo, fast push 1.00 -> 1.15     lift-up bed open
  75- 90  clip_B3-60 from 0.2 s         sliding wardrobe
  90-105  clip_L2-60 from 0.1 s         TV wall
 105-120  clip_K11 from 3.0 s, rate 2.0 (the speed drop starts here)
 Words (style A), each snaps in on a cut with a 4-frame scale 1.15 -> 1.00:
   0-45 "Small home."   45-115 "Not a thing out of place."
 SFX: soft riser 60-120, tick on each cut.

--- TITLE (120-180) ---
 120-180 clip_K12 from 0, rate 0.4 (overhead swirl, true slow motion after the drop)
 Sub-bass hit + reverse swell at 120. Film title (B) in at 128, out by 176.

--- KITCHEN (180-795) ---
 180-240 clip_K5 from 1.0 s           glide to the chimney and hob. Room title "THE KITCHEN" 188-236
 240-300 clip_K1 from 1.9 s           hand rolls the shutter up.  Feature "Rolling shutter" 252-296
 300-360 clip_K2 from 1.0 s           shelf slides out (match cut: shutter up -> shelf out)
 360-420 clip_K3 from 0.9 s           pantry doors open
 420-480 clip_K6 from 0.8 s           top-down drawer glide.  Feature "Soft-close. Full extension." 432-520
 480-525 clip_K8 from 1.5 s           drawer stack (match cut on the pull)
 525-570 clip_K7 from 0               plate basket
 570-600 clip_K9-60 from 0            plate rack above the sink
 600-660 clip_K4 from 1.0 s           wall units open
 660-735 clip_K10-60 from 1.0 s       loft lifts.  Feature "Up to the ceiling" 676-730
 735-795 clip_K11 from 2.0 s, rate 0.5   whole kitchen, light-leak dissolve in at 735
 Transition at 795: zoom-through into the living room.

--- LIVING (795-1050) ---
 795-855 clip_L4-60 from 0            through the arch.  Room title "THE LIVING" 803-851
 855-915 clip_L2-60 from 0            TV wall
 915-975 clip_L3-60 from 0            showcase shelves
 975-1050 clip_L1-60 from 1.0 s       book niches.  Feature "Built into the wall" 990-1045
 Transition at 1050: whip pan into the bedroom.

--- BEDROOM (1050-1350) ---
 1050-1125 clip_B1-60 from 0.5 s      upholstered bed wall.  Room title "THE BEDROOM" 1058-1121
 1125-1185 H04 photo, push in         Feature "Hydraulic lift-up bed" 1137-1225 + gas-strut SFX
 1185-1230 H05 photo, push in, drift the other way
 1230-1290 clip_B3-60 from 0          sliding wardrobe, closed
 1290-1350 H07 photo, revealed by a right-to-left wipe that follows the sliding shutter
           (wood-slide SFX), then push in.  Feature "Sliding wardrobe" 1302-1346
 Transition at 1350: dip to light.

--- BATH (1350-1440) ---
 1350-1440 clip_T1b-60 from 0         vessel basin and vanity.  Room title "THE BATH" 1358-1436

--- FINALE (1440-1530) ---
 1440-1530 clip_K11 from 6.0 s, rate 0.4, slow push 1.00 -> 1.10, light leak across it.
 1452 "Small home." (style A, 96px)   1470 "Every corner, lived in." (Playfair 400 italic 56px, gold)
 Both fade out by 1526.

--- END CARD (1530-1620) ---
 Deep brown #1C140E with a very slow warm light leak drifting across.
 1534 logo fades and rises 20px.  1546 "Plan your space. Plan your home." Playfair 400 italic 52px cream.
 1560 "formastudio.site/estimator" Montserrat 500 30px gold.  1566 "@forma_studio_7" Montserrat 300 26px cream 80%.
 1608-1620 cross-dissolve into the first frame of the hook (clip_K3 at 1.3 s) so the Instagram replay loops.

=== SOUND ===
SFX only, light (the marketing team adds a fast-beat song in Instagram):
whoosh on the zoom-through, whip pan and dip to light; sub-bass hit at 120 and 1440;
soft foley on mechanisms (shutter, drawer glide, gas strut, wood slide) at -24 dB.
Master about -18 LUFS, peaks below -1 dB.

=== CHECK BEFORE RENDER ===
- Scrub at 1 frame per second: every frame is full-bleed portrait, no bars, no picture-in-picture.
- Count the text: 2 hook lines, 1 title, 4 room titles, 6 feature words, 2 final lines, end card. Nothing else.
- No shot stutters in slow motion (if one does, use its original file at rate 0.6).
- Every cut is on a multiple of 15 frames.

=== EXPORTS ===
1) Forma-LivedIn-Cinematic.mp4   H.264 High, 1080x1920, 30 fps, CRF 16, AAC 320k.
2) Story-LivedIn-Cinematic.mp4   frames 0-300 (hook + title + first kitchen shot) + a 45-frame end:
   "The full home is on our page" with y 1250-1600 left empty for the link sticker.
3) Cover-LivedIn-Cinematic.jpg   frame 760 (whole kitchen) with "LIVED IN" (style B, fully in) on it.
```

---

## PART C · Posting

Same as v1 Part C (caption, alt text, pinned comment, Story), with one change: since there's no checklist card in the film, the caption carries the list. Music: fast-beat track from Meta Sound Collection, started so a beat lands on the first cut.
