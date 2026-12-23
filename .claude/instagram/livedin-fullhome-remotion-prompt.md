# LIVED IN · Full Home · FINAL build prompt (Remotion) · post Mon Jan 4, 7:30 pm

> **Dec 23: superseded by `livedin-fullhome-remotion-prompt-v2-cinematic.md`** (owner: cut 1 felt like a teaching video, 2 landscape frames).

Concept: **"Fast first, then slow."** 0 to 4 s is a quick bite: 9 of the best moments cut on the beat at double speed, so people see the whole home and stay. Then the video slows down and shows each idea one by one in smooth slow motion, as a need and its answer. It ends with a before/after slider, a save card and the estimator link.

Length 60.0 s (1800 frames at 30 fps), 1080×1920. Every clip is from the graded v2 pack (warm premium grade, all 1080×1920).

---

## PART A · Give the bot these files (one folder)

| Folder | Files |
|---|---|
| `public/clips/` | All 21 files from **FullHome-graded-v2-pack.zip**: `clip_K1-graded.mp4` … `clip_T1b-graded.mp4` |
| `public/photos/` | `H04-storage-bed-open-graded-1080x1920.jpg`, `H05-storage-bed-angle2-graded-1080x1920.jpg`, `H07-wardrobe-inside-graded-1080x1920.jpg` (in the pack) |
| `public/photos/` | Build photos for the "before" flashes, cleaned: `K01 K04 K05 K06 K08 K09 K10 K11` and `H01 H02 H03 H06 H08` (`-clean.jpg`). If one is missing, that beat simply starts on the clip. |
| `public/lut/` | `Forma-LIVED-IN.cube` (in the pack) |
| `public/brand/` | Forma Studio logo (PNG, transparent) |
| `public/sfx/` | Royalty-free SFX: whoosh ×3, pop ×2, tick, soft riser, camera-flash hit, slider swipe, chime, drawer glide, wood slide, gas-strut "lift" |

Owner checks before export (all confirmed Dec 22): tandem drawers are **soft-close and full-extension**; the bed is a **hydraulic lift-up bed**.

---

## PART B · Paste this into the editing bot

```
Build a Remotion project "forma-livedin-fullhome": one composition "FullHome", 1080x1920, 30 fps,
durationInFrames 1800 (60.0 s). Then render it and the extra exports listed at the end.

=== 0. SETUP AND PREP (run these first) ===
1) npx create-video@latest (blank, TypeScript). Install @remotion/google-fonts, @remotion/transitions,
   @remotion/media-utils. Fonts: Playfair Display (700, 700 italic) and Montserrat (500, 700, 900).
2) Slow-motion prep. The iPhone clips are 30 fps; make smooth 60 fps copies so slow motion never stutters:
   for c in L1 L2 L3 L4 B1 B3 T1b K9 K10; do
     ffmpeg -i public/clips/clip_${c}-graded.mp4 -vf "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
       -c:v libx264 -crf 14 -an public/clips/clip_${c}-60.mp4; done
   Use the "-60" file for those codes everywhere below. DJI clips (K1-K8, K11, K12) are already 60 fps.
   Watch each -60 file once: if any frame warps (wobbly edges), use the original file for that clip.
3) Build photos: apply the Forma look so they match the clips, and make them 1080x1920:
   for f in public/photos/K*-clean.jpg public/photos/H0[12368]-clean.jpg; do
     ffmpeg -i "$f" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,lut3d=public/lut/Forma-LIVED-IN.cube"
       -q:v 2 "${f%.jpg}-g.jpg"; done
4) Mute every clip's own audio (volume 0). All sound comes from the SFX track. No music in the
   export: the team adds a fast-beat royalty-free track in Instagram (Meta Sound Collection).
   The cut grid is 120 BPM: one beat = 15 frames, so every hard cut lands on a multiple of 5 frames.

=== 1. LOOK AND TYPE ===
Brand gold #C9A46A, deep brown #1C140E, cream #F6EFE6, white #FFFFFF.
Kicker (top, y 150, centred): "FORMA STUDIO · LIVED IN", Montserrat 700, 26px, letter-spacing 6px, cream 85%.
Safe area: all text inside x 80-1000, y 220-1500 (Instagram UI covers the bottom 380px and right edge).
Text never sits on a hand or a moving mechanism; move it to the other third if it does.
Every title animates in within 8 frames; nothing is ever half-typed on screen.
Clips: <OffthreadVideo> with startFrom (frames of the source) and playbackRate as given;
objectFit cover. Every clip gets a slow push-in: scale 1.00 -> 1.04 over its sequence.
Photos: <Img> with a Ken Burns push 1.00 -> 1.08 (ease in-out).
Grain: none. Vignette: none (already in the grade). No extra filters: the clips are final-graded.

=== 2. COMPONENTS (build these first) ===
KineticWords   Words spring in one by one (spring damping 12, stiffness 180, from y+40 and
               scale 0.85, 3-frame stagger). Optional gold highlight on one word.
NumberRoll     A number that rolls up like an odometer (each digit slides up 10 frames).
FlashCut       2-frame white flash (opacity 0.9 -> 0) on a cut + scale punch 1.06 -> 1.00 over 6 frames.
WhipPan        Exit: translateX 0 -> -1080 with 24px motion blur in 6 frames; enter mirrors it.
SpeedRamp      Wraps a clip: playbackRate eases from rateA to rateB over N frames
               (compute startFrom per frame by integrating the rate so the motion is continuous).
Blueprint      Gold #C9A46A 3px SVG lines draw over a build photo in 12 frames (strokeDashoffset),
               tracing the unit outline + 2 dimension ticks (no numbers). One soft glow pulse at the end.
LightSweep     A 300px-wide diagonal band of warm white (linear-gradient, mix-blend-mode screen,
               opacity 0.55) crosses the frame left to right in 10 frames. Used on every photo -> clip change.
QuestionLine   The need, as a question. Montserrat 700 46px white, text-shadow 0 4px 18px rgba(0,0,0,.45),
               on a soft dark gradient strip (top 0 -> 35%). Y 300. KineticWords in.
AnswerTitle    Gold number badge (64px circle, Montserrat 900 30px brown "01") pops (spring), then
               the answer in Playfair Display 700 64px white, max 2 lines, y 300-480. Slides up 30px in 8 frames.
CalloutPin     14px gold dot pops on the feature, a 2px gold leader line draws to a label chip
               (Montserrat 700 28px white on rgba(28,20,14,.62), radius 12, 1px gold border).
               Keyframe x/y so the dot stays on the object while the camera moves (check every 10 frames).
               Max 3 per beat, 6-frame stagger. Starting positions are given per beat as % of the frame.
TipCard        920x170 dark glass card (rgba(28,20,14,.66), backdrop blur 10px, 1px gold border, radius 18)
               at y 1290. "FORMA TIP" gold Montserrat 700 22px letter-spaced + Playfair 36px white, max 2 lines.
               Slides up 40px in 8 frames, holds, fades out in the last 6 frames of the beat.
FloorMap       Line-art plan of a small home: 4 rooms KITCHEN, LIVING, BEDROOM, BATH, 220x220 at top-right
               (x 820, y 210), label "plan view · not to scale" 14px. The current room fills gold 60%.
               Room change: it grows to full screen in 8 frames, a gold dot travels to the next room
               in 10 frames, the room name springs up big in the centre ("THE LIVING ROOM", Playfair 96px),
               then it shrinks back to the corner in 8 frames.
NeedsCounter   Under the FloorMap: "NEEDS PLANNED" 16px + NumberRoll "0/11" in Montserrat 900 40px gold.
               +1 with a tick SFX the moment each AnswerTitle lands.
ProgressBar    3px gold bar at the very top (y 0), width grows 0 -> 1080 over the whole video.
BeforeAfter    Two layers + a 3px gold vertical divider with a 44px round handle that slides right -> left
               over 24 frames (ease in-out); labels "BEFORE" / "AFTER" Montserrat 700 24px.
SaveCard       Full-screen cream #F6EFE6 card: gold "SMALL HOME PLAN" (Playfair 72px), "Save this ↓"
               (Montserrat 700 34px brown, bouncing arrow), 11 lines with a gold tick each, 4-frame stagger.
EndCard        Deep brown background, gold hairline frame inset 40px.

=== 3. TIMELINE (frames at 30 fps) ===

--- HOOK · quick bite (0-120) ---  hard cuts on the beat, every clip at 2.0x, FlashCut on each cut
  0-10    clip_K1    startFrom 0.6 s   shutter rolls up
 10-20    clip_K3    startFrom 0.4 s   pantry doors swing open
 20-30    clip_K6    startFrom 0.3 s   tandem drawer glides out
 30-40    clip_K10-60 startFrom 1.5 s  loft doors lift
 40-50    H04 photo  fast push 1.00 -> 1.15 (lift-up bed)
 50-60    clip_B3-60 startFrom 0.2 s   sliding wardrobe
 60-70    clip_L2-60 startFrom 0.2 s   TV wall
 70-80    clip_T1b-60 startFrom 0.3 s  vanity
 80-90    clip_K11   startFrom 1.0 s   whole kitchen
 90-120   clip_K2    startFrom 0.5 s   SpeedRamp 2.0x -> 0.4x over frames 90-104, then 0.4x (mixer shelf
          slides out in slow motion). FlashCut at 90 + soft riser 80-90.
 TEXT:  0-40  KineticWords "SMALL HOME." Playfair 120px white, centred y 760
        40-88 "11 STORAGE IDEAS" Montserrat 900 96px gold, the "11" as NumberRoll from 00, y 760
        92-120 "NOW, ONE BY ONE ↓" Montserrat 700 52px white, y 820; kicker fades in at 92;
        ProgressBar starts at 0. SFX: whoosh on 0, pop on every cut, hit on 90.

--- KITCHEN opener (120-150) ---
 clip_K12 (overhead swirl) startFrom 0, rate 0.5, blurred 12px behind the FloorMap.
 FloorMap full screen -> dot to KITCHEN -> "THE KITCHEN" -> docks top-right by 150.
 NeedsCounter appears "0/11". SFX chime.

--- 01 Appliances (150-255) ---
 150-165 K05-clean-g photo + Blueprint on the appliance unit; QuestionLine "Mixer and grinder on the counter?"
 165-171 LightSweep
 165-215 clip_K1 startFrom 0, rate 0.5 (hand rolls the shutter up)
 215-255 clip_K2 startFrom 0.3 s, rate 0.5 (pull-out shelf slides out)
 AnswerTitle at 170: "01" + "Behind a rolling shutter."  Counter -> 1
 Pins (from 180): Rolling shutter (55%, 30%) · Pull-out shelf (50%, 72%, on clip_K2)
 TipCard 200-255: "Plan a plug point inside the unit."   SFX: wood slide on the shutter.

--- 02 Jars (255-360) ---
 255-270 K06-clean-g + Blueprint; Q "Masala, dal, rice… where do the jars go?"
 270-360 clip_K3 startFrom 0, rate 0.5 (pantry doors open to the jars)
 Answer at 275: "02" + "One tall pantry. Every jar in sight."  Counter -> 2
 Pins: Tall pantry (50%, 25%) · Jars at eye level (55%, 50%)
 Tip 300-360: "Shallow shelves: no jar hides at the back."

--- 03 Vessels (360-465) ---
 360-375 K09-clean-g + Blueprint; Q "Vessels stacked and falling over?"
 375-420 clip_K6 startFrom 0.2 s, rate 0.5 (top-down drawer glide)
 420-465 clip_K8 startFrom 1.0 s, rate 0.5 (drawer stack)
 Answer at 380: "03" + "Tandem drawers for every vessel."  Counter -> 3
 Pins: Soft-close (40%, 60%) · Full extension (60%, 70%) · Cutlery tray (75%, 55%)
 Tip 405-465: "Drawers beat shelves: see everything, lift nothing."
 Teaser chip 430-465, top-left y 230: "Wait for no. 9 👀" (Montserrat 700 30px, gold border). SFX drawer glide.

--- 04 Plates (465-570) ---
 465-480 K08-clean-g + Blueprint; Q "Wet plates piling up near the sink?"
 480-525 clip_K7 startFrom 0, rate 0.5 (plate basket inside the drawer)
 525-570 clip_K9-60 startFrom 0, rate 0.43 (plate rack above the sink)
 Answer at 485: "04" + "A basket to store. A rack to dry."  Counter -> 4
 Pins: Plate basket (55%, 45%, on K7) · Plate rack above the sink (50%, 40%, on K9)
 Tip 510-570: "Keep the drying rack right above the sink."

--- 05 Daily things (570-660) ---
 570-660 clip_K4 startFrom 1.0 s, rate 0.6 (wall units open). No photo: open straight on the clip.
 Q at 570 (holds 20 frames): "Spices and daily things?"
 Answer at 590: "05" + "Wall units at arm's reach."  Counter -> 5
 Pins: Wall units (50%, 25%) · Glossy shutters (65%, 35%)
 Tip 610-660: "Keep daily things between eye and hip level."

--- 06 Once a month (660-765) ---
 660-675 K10-clean-g + Blueprint; Q "Things you use once a month?"
 675-765 clip_K10-60 startFrom 1.0 s, rate 0.5 (loft doors lift)
 Answer at 680: "06" + "Up in the loft."  Counter -> 6
 Pin: Loft up to the ceiling (45%, 22%)
 Tip 705-765: "Loft = festival vessels and extra stock."

--- Kitchen payoff (765-825) ---
 765-795 clip_K5 startFrom 1.0 s, rate 0.6 (glide to the chimney and hob)
 795-825 clip_K11 startFrom 2.0 s, rate 0.6 (whole kitchen), long LightSweep across it
 Text 775-825: Playfair 60px "The kitchen:" + gold "nothing on the counter."

--- LIVING opener (825-855) ---
 clip_L4-60 rate 0.6, blurred 12px. FloorMap -> "THE LIVING ROOM". SFX chime.

--- 07 TV and display (855-960) ---
 855-870 H01-clean-g + Blueprint; Q "TV, toys and little things for display?"
 870-915 clip_L2-60 startFrom 0, rate 0.6
 915-960 clip_L3-60 startFrom 0, rate 0.6
 Answer at 875: "07" + "TV and showcase on one wall."  Counter -> 7
 Pins: TV unit (55%, 72%, on L2) · Showcase shelves (35%, 40%, on L3)
 Tip 900-960: "Fix the TV height and sockets before the wall is finished."

--- 08 Books (960-1065) ---
 960-975 H02-clean-g + Blueprint; Q "Books piling up on tables?"
 975-1065 clip_L1-60 startFrom 1.0 s, rate 0.6 (skip the first second)
 Answer at 980: "08" + "Niches built into the wall."  Counter -> 8
 Pin: Built-in niches (45%, 35%)
 Tip 1005-1065: "Niches add storage without eating the floor."

--- BEDROOM opener (1065-1095) ---
 clip_B1-60 rate 0.6, blurred 12px. FloorMap -> "THE BEDROOM". SFX chime.

--- Bed wall moment (1095-1155) ---  (no number, a breather)
 1095-1105 H03-clean-g, LightSweep
 1105-1155 clip_B1-60 startFrom 0.5 s, rate 0.6
 Text: Playfair 58px "Upholstered bed wall." + gold "A hotel feel at home."

--- 09 Blankets and suitcases (1155-1260) ---
 1155-1170 deep-brown frame; line-art blanket and suitcase icons pop in gold;
           Q "Extra blankets? Suitcases?"
 1170-1215 H04 photo, push 1.00 -> 1.08; two gold lines trace the gas struts (Blueprint style) + "lift" SFX
 1215-1260 H05 photo, push 1.00 -> 1.08
 Answer at 1175: "09" + "Lift the bed. Storage underneath."  Counter -> 9
 Pins: Hydraulic lift-up (60%, 45%) · Full storage base (45%, 70%)
 Tip 1200-1260: "A lift-up bed turns the floor under it into storage."
 The "Wait for no. 9" chip returns for 20 frames with a gold tick.

--- 10 Clothes (1260-1365) ---
 1260-1275 H06-clean-g + Blueprint; Q "No room to open wardrobe doors?"
 1275-1320 clip_B3-60 startFrom 0, rate 0.6 (closed sliding wardrobe)
 1320-1365 H07 photo revealed by a vertical wipe from right to left (as if the shutter slides open),
           synced with a slide SFX; then push-in 1.00 -> 1.06
 Answer at 1280: "10" + "Sliding wardrobe. No door swing."  Counter -> 10
 Pins (on H07): Sliding shutter (75%, 45%) · Drawer with lock (35%, 58%) · Hanging rod (35%, 22%)
 Tip 1300-1365: "Sliding doors need no swing space. Made for small rooms."

--- BATH opener (1365-1390) ---
 clip_T1b-60 blurred. FloorMap -> "THE BATH" (faster: 25 frames).

--- 11 Toiletries (1390-1495) ---
 1390-1405 H08-clean-g + Blueprint; Q "Toiletries all over the basin?"
 1405-1495 clip_T1b-60 startFrom 0, rate 0.55
 Answer at 1410: "11" + "Storage under the basin."  Counter -> 11 (glow pulse)
 Pins: Vessel basin (60%, 40%) · Cabinet below (55%, 70%)
 Tip 1435-1495: "Choose moisture-resistant boards for bathrooms."

--- PAYOFF (1495-1600) ---
 BeforeAfter, 30 frames each: K01-clean-g -> clip_K11 frame at 4.0 s · H01-clean-g -> clip_L2 last frame
 · H03-clean-g -> clip_B1 frame at 3.0 s. SFX slider swipe each.
 FloorMap: all 4 rooms fill gold; NeedsCounter "11/11" glows.
 1585-1600 Text: "Same small home." (Playfair 72px white) / "Every need has a place." (gold).

--- SAVE CARD (1600-1705) ---
 SaveCard lines (icon + tick, 4-frame stagger):
  1 Appliances behind a shutter      2 One tall pantry for jars        3 Tandem drawers for vessels
  4 Plate basket + rack by the sink  5 Wall units for daily things     6 Loft for once-a-month things
  7 TV and showcase on one wall      8 Built-in book niches            9 Hydraulic lift-up storage bed
  10 Sliding wardrobe                11 Storage under the basin
 SFX: soft tick per line.

--- END CARD (1705-1800) ---
 1705 "Space doesn't matter." (Playfair 80px cream, KineticWords)
 1730 "Plan your space. Plan your home." (gold, Playfair italic 56px)
 1750 FORMA STUDIO logo pops (spring) + "Get your estimate · formastudio.site/estimator" (Montserrat 700 32px)
      + "Follow @forma_studio_7" (Montserrat 500 28px cream 80%)
 1794-1800 crossfade toward the first frame of clip_K1, so the Instagram replay loops smoothly.

=== 4. SOUND (SFX only) ===
whoosh on every room change and the hook start; pop on hook cuts and pins; tick on each counter +1;
real-feel SFX on mechanisms (shutter, drawer glide, wood slide, gas-strut lift); chime on room titles;
slider swipe on the payoff. Mix to about -16 LUFS, peaks below -1 dB. Keep SFX light: music goes on top.

=== 5. CHECK BEFORE RENDER ===
- Scrub every beat: no text over a hand or mechanism, pins stay on their objects, no half-shown titles.
- Every cut lands on a multiple of 5 frames (120 BPM grid).
- The first frame is a bright, moving shot (K1), never black.
- Cover check: the centre 1080x1440 of frame 1585 must read on the grid.

=== 6. EXPORTS ===
1) Forma-LivedIn-FullHome.mp4   H.264, 1080x1920, 30 fps, CRF 16 (about 20 Mbps), AAC 320k (SFX only).
2) Story-LivedIn-FullHome.mp4   15 s: frames 0-255 (hook + idea 01) + a 1.5 s card
   "11 storage ideas inside · Watch the full reel" with y 1250-1600 left empty for the link sticker.
3) Cover-LivedIn-FullHome.jpg   frame 1520 (BeforeAfter at 50%, kitchen) + "Same small home." on it.
4) Save-Card-SmallHome.jpg      a still of the SaveCard with all 11 lines.
```

---

## PART C · Posting (Mon Jan 4, 7:30 pm IST)

**Music:** a fast-beat royalty-free track from Meta Sound Collection (needed if this reel is boosted), around 120 BPM. In Instagram, start the song so a beat hits on the first cut. Never a soft song.

**Cover:** Cover-LivedIn-FullHome.jpg. Check it in the 3:4 grid crop.

**Caption**
> Small home storage ideas from a real South Indian home in Coimbatore, Tamil Nadu 👇
>
> Small home, so many things? We planned a place for each one. 11 ideas:
> 1 Appliances behind a rolling shutter
> 2 One tall pantry for every jar
> 3 Soft-close, full-extension tandem drawers
> 4 Plate basket and a drying rack by the sink
> 5 Wall units for daily things
> 6 Loft for once-a-month things
> 7 TV and showcase on one wall
> 8 Book niches built into the wall
> 9 Hydraulic lift-up storage bed
> 10 Sliding wardrobe for a small bedroom
> 11 Storage under the basin
>
> Save it for your own home plan. Space doesn't matter. Plan your space, plan your home.
>
> We design homes across Tamil Nadu, Kerala and Karnataka. Get your estimate at formastudio.site/estimator or WhatsApp +91 97873 67367.
>
> #homeinterior #modularkitchen #smallhomeideas #southindianhomes #coimbatoreinteriors

- **Alt text:** A small South Indian home in Coimbatore by Forma Studio: modular kitchen with a rolling shutter appliance unit, tall pantry, soft-close tandem drawers, plate basket and rack, wall units and loft; living room TV wall, showcase and book niches; bedroom upholstered bed wall, hydraulic lift-up storage bed and sliding wardrobe; bathroom vanity; and an 11-point small home planning checklist.
- **Location:** Coimbatore, Tamil Nadu. Share to Facebook: ON.
- **Pinned comment:** "Which one do you need most in your home? Reply with the number 1 to 11 👇"
- **Story (same evening):** the Story cut with a link sticker to the reel, then Save-Card-SmallHome.jpg with the estimator link sticker "Get your price".
