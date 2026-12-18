# LIVED IN Kitchen v2 · "Small kitchen, planned right" · editor prompt

Paste everything below the line into the editing chat. Section 0 is for the owner, before the edit.

---

## 0 · BEFORE THE EDIT: reshoot 4 shots (about 30 minutes, same kitchen)
The current footage shows the units, but it never shows the PROBLEM, and a head or a foot blocks some shots. These 4 shots give the video its story. Shoot them on the phone's **1x lens** (not 0.5x), **4K 30 fps**, with **all kitchen lights and the under-cabinet LEDs ON**, the counter wiped clean, and **hands only** (no face, no back of the head, no feet in frame). Hold the phone with two hands, or use a gimbal, and move slowly.

| # | Shot | How |
|---|---|---|
| R1 | **The problem** | Put the mixer, kettle, toaster, 6 to 8 jars and a stack of plates on the counter, so it looks crowded. Hold the frame for 4 s, wide, from the doorway. |
| R2 | **The fix** | Same angle, one take: a hand lifts the mixer off the counter and puts it in the appliance unit, then pulls the rolling shutter down. Shoot at **60 fps** for slow motion. |
| R3 | **Tandem drawer glide** | Low angle, at drawer height, side-on: pull the drawer fully open and let it soft-close. 60 fps. No feet in frame. |
| R4 | **The payoff** | Same angle as R1, counter now empty, all lights on. A slow 4 s push-in (walk forward slowly). |

Also re-take the **plate rack** shot from the side, so no head blocks it.

## 1 · STORY (24 s, problem, then solution, then line)
Voiceover in the owner's own voice. Tamil (Tanglish below) is best for the region; use English subtitles on screen. If there's no voiceover, use the on-screen text only.

| Time | Shot | On-screen text (big, 2 lines max) | Voiceover (meaning) | Tanglish VO (check the wording, say it naturally) |
|---|---|---|---|---|
| 0.0 to 2.0 | R1 crowded counter (start with a 1.08x zoom, settling to 1.0x) | **Small kitchen?** Everything ends up on the counter. | Small kitchen? Everything ends up on the counter. | Chinna kitchen-ah? Ellaame counter mela dhaan. |
| 2.0 to 3.5 | 3 fast cuts: the jars, the mixer, the plates (from R1) | | | |
| 3.5 to 5.0 | Black flash, 6 frames, then R2 starts | **It's not space. It's planning.** | The problem isn't space. It's planning. | Problem space illa. Planning dhaan. |
| 5.0 to 8.0 | R2: mixer into the unit, shutter rolls down (slow motion on the shutter) | **01 · Rolling shutter** Mixer and appliances, hidden. | Mixer and appliances go behind a rolling shutter. | Mixer, appliances ellaam rolling shutter-kulla. |
| 8.0 to 10.0 | Pantry door opening (current clip, 0.75x) | **02 · Tall pantry** All groceries, one place. | Groceries in one tall pantry. | Groceries-ku oru tall pantry. |
| 10.0 to 12.5 | Plate pull-out (current clip, cropped to the drawer) + new plate-rack shot | **03 · Plates** Pull-out drawer + built-in rack. | A pull-out drawer and a built-in rack for plates. | Plates-ku pull-out drawer, built-in rack. |
| 12.5 to 15.5 | R3 tandem drawer glide (slow motion), then the current top-down drawer shot | **04 · Tandem drawers** Every vessel, its own place. | Tandem drawers: every vessel has its place. | Tandem drawers: ovvoru paathiramum athoda idathula. |
| 15.5 to 17.5 | Loft (current clip) | **05 · Loft** Storage up to the ceiling. | Loft storage up to the ceiling. | Loft, ceiling varaikkum storage. |
| 17.5 to 21.0 | R4 payoff push-in | **Same small kitchen.** Nothing on the counter. | Same small kitchen. Nothing on the counter. | Adhe chinna kitchen. Counter-la onnum illa. |
| 21.0 to 24.0 | End card | **Space doesn't matter.** Plan your space. Plan your kitchen. · FORMA STUDIO · formastudio.site | Space doesn't matter. Plan your space, plan your kitchen. | Space mukkiyam illa. Plan your space. Plan your kitchen. |

## 2 · LOOK: make every frame premium
Apply to every clip, the same way, so it reads as one film.
1. **Colour:** the footage is yellow-green. Neutralise the white balance (slightly cooler: whites should look white, not cream), contrast +10 to 15%, shadows lifted a little, saturation +5 to 8%, a light sharpen, and a soft vignette. Then a gentle warm grade on top (warm highlights, neutral shadows). If you can, do the colour pass in DaVinci Resolve or CapCut before Remotion, or use this ffmpeg chain per clip:
   `colortemperature=temperature=5800:mix=0.6,eq=contrast=1.12:brightness=0.03:saturation=1.08:gamma=1.05,curves=preset=medium_contrast,unsharp=5:5:0.6,vignette=PI/5`
   In Remotion, the closest you can get is a CSS filter of `contrast(1.12) saturate(1.08) brightness(1.03)` plus a radial-gradient vignette overlay.
2. **Crop and stabilise:** scale every handheld clip to 1.08 to 1.12x, to remove shake at the edges and crop out heads, feet, the exhaust pipe and wall sockets where you can. Stabilise R1 to R4 if they're handheld.
3. **Speed ramps:** each move runs at normal speed, drops to 0.4 to 0.5x at the key moment (shutter rolling, drawer gliding, door swinging open) and comes back to normal. No clip longer than 3 s.
4. **Light accents:** a soft light sweep (a thin diagonal gradient moving across in 0.6 s) on the 5 numbered unit titles only. Keep them subtle.
5. **Text:** the same fonts as the series (Playfair for the big lines, Montserrat for small text, gold accent). The numbers 01 to 05 stay in gold. Text sits in the upper third, never over a hand or a mechanism. Keep the "Forma Studio · Lived In" kicker.
6. **Transitions:** hard cuts on the beat. One black flash before "It's not space. It's planning." No spins or glitch effects.

## 3 · SOUND (this is half the "soul")
- **Music:** leave the music track empty in the export. The owner adds a fast-beat trending Tamil song in Instagram. Cut on a steady 120 BPM grid (one cut every 2 beats) so any fast song lines up.
- **Voiceover:** the owner's recording, cleaned (noise reduction, normalise to -14 LUFS), ducked under nothing because the export has no music.
- **Sound effects** at a low level: a counter clutter clink at 0.0 s, a whoosh into the black flash, the shutter rolling at 5.5 s, the pantry door at 8 s, the drawer glide plus soft-close thud at 13 s, a soft chime on "Same small kitchen", and a low hit on the end card.

## 4 · EXPORT AND QA
- 1080x1920, 30 fps, H.264, about 24 s. Name: **Forma-LivedIn-2-Kitchen-v2.mp4** in Drive > Work Videos > December.
- Also export a **Story cut**: 0 to 8 s (the problem, then the shutter fix), plus a 3 s end card "5 storage ideas inside · Watch the full reel", with y 1250 to 1600 left empty. Name: Story-LivedIn-Kitchen-v2.mp4.
- QA: check that there's no face, head or feet in frame; that all text is inside the middle 1080x1440 on the cover frame; that the first frame is the crowded counter (that frame is the hook, so no logo first); and that every claim on screen is visible in the shot.
- Cover: the R4 payoff frame with "Same small kitchen. Nothing on the counter."
