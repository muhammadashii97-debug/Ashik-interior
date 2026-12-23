# LIVED IN · Full Home (Kitchen + Rest of home in ONE video) · post Mon Jan 4, 7:30 pm

> **Dec 23: the FINAL build prompt is now `livedin-fullhome-remotion-prompt.md`** (graded v2 clips, quick-bite hook, slow-motion beats, 11 needs). This file is the older draft, kept for reference.

> **Dec 18 evening:** the post date moved to **Mon Jan 4** (new schedule). The video plan is being rewritten from the start around the real clips in livedin-fullhome-clip-guide.md (DJI 094 leads the kitchen). The sections below are the earlier draft.
Owner decision (Dec 18): nothing posts tonight. The Kitchen v3 ideas and the Rest of home go into one video, "Every need has a place", about 65 s. DON'T BUY 1/8 Kitchen still posts tomorrow, Sat Dec 19.

**Story:** "Small home. So many things. Where does it all go?" Then the video walks room by room, on a little animated floor map: Kitchen, Living, Bedroom, Bath. Every unit is one need answered: the QUESTION sits on the cleaned build photo, a gold blueprint draws on, a light sweep plays, then the ANSWER comes on the finished clip with callout pins and a Forma tip. It ends on a before/after slider, a "SMALL HOME PLAN · Save this" checklist and the estimator link.

## Schedule
| Day | What | Who |
|---|---|---|
| Mon Dec 21 | Step 1: clean the 8 home photos. Step 2: prepare the 6 home clips. (Kitchen photos and clips are already done from v2.) | Owner |
| Tue Dec 22 | Step 3: build the full video, the Story cut and the cover | Editor |
| Wed Dec 23 | Upload to Drive. I check it frame by frame and send fixes. | Me |
| Thu Dec 24 | Final fixes and export | Editor |
| **Fri Dec 25, 7:30 pm** | Post (Step 4) | Owner |
| Fri Jan 1 | Carousel "Bare to lived in", made from the same assets | Editor (prompt follows next week) |

---

## STEP 1 · Clean the home photos (same method as the kitchen)
Use the Gemini app or ChatGPT image edit, one photo at a time, with the BASE PROMPT plus that photo's line. Compare every result with the original: if any unit changed shape or colour, redo it, or use Magic Eraser. Save each as H0X-clean.jpg.

**BASE PROMPT**
```
Edit this real photo of a home interior during installation. Make it a clean, professional photo.
REMOVE: dust, stains, paint and cement marks, loose items, bags, cloth, tools, stickers, protective
plastic labels, and printed brand text on plywood. Clean the floor so it looks freshly mopped.
KEEP EXACTLY THE SAME: every cabinet, shelf, frame, panel, bed, basin, wall colour, window, door,
switch board and the camera angle. Do not move, reshape, recolour, add or remove any of them.
Do not finish unfinished work. Do not add furniture, decor, plants or people. Do not crop or extend.
LIGHT: even, bright, natural daylight; neutral white balance; lift dark shadows a little; no HDR look.
Photorealistic, sharp, highest resolution.
```

| File | Drive name | Use | Extra line |
|---|---|---|---|
| **H01** bare TV wall | 10f6149e | Living, before TV wall | `Remove the white marks and scratches on the navy-blue wall. Keep the zigzag wooden ledge and the switch board exactly as they are.` |
| **H02** bookshelf niches | c7c552a5 | Living, before bookshelf | `Remove dust inside the niches. Keep the sofa edge at the bottom as it is.` |
| **H03** bed-wall frame | 6e688e7c | Bedroom, before bed wall | `Remove the printed brand text on the plywood frame and the dust on the floor and bed base.` |
| **H04** storage bed open | d318a7ea | Bedroom, answer for storage bed | `Remove marks and dust on the floor tiles and inside the storage boxes.` |
| **H05** storage bed, second angle | 65f0cdd2 | Bedroom, storage bed insert | `Remove marks on the floor and any loose items near the window.` |
| **H06** wardrobe frame | 880a665a | Bedroom, before wardrobe | `Remove the plastic chair and the black bag at the bottom; fill that area with the same floor and wall. Keep the sliding frame exactly the same.` |
| **H07** wardrobe inside | ec51b78f | Bedroom, answer for wardrobe | `Remove the bags and cloth at the bottom right. Keep the drawer, shelves, hanging rod and sliding shutter exactly the same.` |
| **H08** vanity with basin | bacc1732 | Bath, before vanity | `Remove the printed protective sticker/plastic on the basin so it looks clean, and the dust on the floor. Keep the open cabinet exactly the same.` |

All 8 photos are attached, renamed H01 to H08 in story order, with a storyboard sheet (H00).

## STEP 2 · Home clips (from the ORIGINAL phone clips, not the export, which has titles burned in)
| Clip | Shot | Old export time | Fix |
|---|---|---|---|
| **D1** | TV wall, panning to the showcase shelf (lamp, plant, toys) | 2.0–7.0 s | Stabilise. Cut the slow pan onto the showcase. Crop 1.1x. |
| **D2** | Bookshelf niches with books | 7.0–10.0 s | Stabilise. Slow push-in. |
| **D3** | Upholstered bed wall | 10.0–13.0 s | Stabilise. Slow push-in 1.0 to 1.1x. |
| **D4** | Wardrobe (closed, with lock) | 13.0–15.0 s | Use 1 s only, as the "closed" shot before H07. |
| **D5** | Vanity with the vessel basin | 15.0–18.0 s | Stabilise. Crop to remove the empty white wall on the left. |
| **D6** | Any steady wide shot of the living or bedroom | — | Optional, for the payoff. |

Same colour fix as the kitchen clips: slightly cooler white balance, contrast +12, brightness +3, saturation +8, sharpen +10, vignette 10, then "Enhance quality". Export at 1080×1920, 30 fps.

---

## STEP 3 · Build the video (paste into the editor)
```
Create "Forma-LivedIn-FullHome", 1080x1920, 30 fps, ~65 s. Reuse everything from
"Forma-LivedIn-Kitchen-v2" (grade, light sweep, fonts Playfair Display / Montserrat, gold #C9A46A,
kicker "FORMA STUDIO · LIVED IN", end card) and the v3 components described here.
Remotion: spring() for pops/slides (damping 14, stiffness 120); SVG strokeDashoffset for drawn lines.
Assets: kitchen K01–K11-clean + C1–C7; home H01–H08-clean + D1–D6.

=== COMPONENTS ===
LineArtItem — gold 3px line icons: mixer, grinder, cooker, jar, plate stack, vessel stack, books,
  toy car, folded clothes, blanket, suitcase, toothbrush cup, box. Pop: scale 0.6→1 + 4° wobble.
Blueprint — gold 2px lines draw over a build photo in 0.6 s, tracing the unit outlines (+2 dimension
  ticks, no numbers), glow once before the sweep.
CalloutPin — 14px gold dot pops on the feature, 1.5px leader line draws to a label chip
  (Montserrat 26px white on rgba(28,20,14,0.6), radius 10). Keyframe x/y so it stays on the object.
  Max 3 per clip, 0.25 s stagger.
TipCard — 920x170 dark-brown glass, 1px gold border, radius 16. "FORMA TIP" (gold Montserrat 22px,
  letter-spaced) + Playfair 34px white, max 2 lines. Slide up 40px in 10 frames, hold ≥1.8 s.
  Default y 1290–1460; move to y 300–470 if a hand or mechanism is there.
FloorMap — mini line-art plan of the home (4 boxes: KITCHEN, LIVING, BEDROOM, BATH; label
  "plan view · not to scale"), 220x220, top-right under the kicker. The current room fills gold.
  Between rooms it grows to full screen for 1.0 s, a gold dot travels to the next room, and the room
  name springs up big ("THE LIVING ROOM"), then it shrinks back to the corner.
NeedsCounter — under the FloorMap: "Needs planned: 0/11", counting up with a tick SFX at every answer.
BeforeAfterSlider — two layers + thin gold vertical divider with round handle sliding right→left.

=== TIMELINE ===
0.0–3.6   HOOK on dark brown: line-art outline of a small home (4 rooms). LineArtItems pop in every
          0.15 s and pile up across all rooms (mixer, jars, vessels, books, toys, clothes, blankets,
          suitcase, toothbrush cup) until it's crowded; slight push 1.00→1.06.
          Kinetic text word by word: "Small home." → gold "So many things." → at 2.6 s
          "Where does it all go?"
3.6–5.2   The outline turns into the FloorMap; white flash 2 frames to K01-clean (FIT WIDTH,
          blurred fill), Blueprint on the U counter. Text: "We planned a place for each one."
          FloorMap + NeedsCounter dock top-right. KITCHEN fills gold.

KITCHEN (each beat ≈ 4.2 s: build photo + Blueprint + QUESTION ≈1.4 s → sweep → clip + ANSWER +
pins + tip ≈ 2.8 s, mechanism moments at 0.5x)
 1  K05→C1  Q "The mixer lives on the counter?"  A "01 · Not here. It rolls behind a shutter."
            Pins: Rolling shutter · Pull-out shelf   Tip: "Plan a plug point inside the unit."
 2  K06/K07→C2  Q "Masala, dal, rice… where do the jars go?"  A "02 · One tall pantry. Every jar in sight."
            Pins: Tall pantry · Jars at eye level   Tip: "Shallow shelves: no jar hides at the back."
 3  K08→C4+C3 (C3 cropped 1.3x LEFT, no back/head)  Q "Wet plates piling up near the sink?"
            A "03 · A rack to dry. A drawer to store."  Pins: Steel plate rack · Pull-out drawer
            Tip: "Keep the plate rack close to the sink."
 4  K09→C5  Q "Vessels stacked and falling over?"  A "04 · Tandem drawers. Every vessel, its own place."
            Pins: Soft-close · Full extension · Cutlery tray (owner to confirm the first two)
            Tip: "Drawers beat shelves: you see everything, you lift nothing."
 5  K10→C6  Q "Things you use once a month?"  A "05 · Up in the loft, out of the way."
            Pin: Loft up to the ceiling   Tip: "Loft = festival vessels and extra stock."
 → K11 (0.6 s) → C7 warm wide, 1.4 s. Text: "The kitchen: nothing on the counter."

FloorMap transition → "THE LIVING ROOM"
 6  H01→D1  Q "TV, toys, little things for display… where?"  A "06 · TV and showcase, one wall."
            Pins: TV wall · Showcase shelves   Tip: "Fix the TV height and sockets before the wall is finished."
 7  H02→D2  Q "Books piling up on tables?"  A "07 · Shelves built into the wall. Zero floor space."
            Pin: Built-in niches   Tip: "Niches add storage without eating the floor."

FloorMap transition → "THE BEDROOM"
 8  H03→D3  Q "A bedroom that feels like a hotel?"  A "08 · Upholstered bed wall, wall to wall."
            Pin: Upholstered panels   Tip: "Wall-to-wall panels make a small room look wider."
 9  (dark frame, line-art blanket + suitcase icons pop)  Q "Extra blankets? Suitcases?"
            → H04 then H05 (slow push 1.0→1.08, warm grade, a "lift" whoosh)
            A "09 · Lift the bed. Storage underneath."  Pins: Lift-up bed · Full storage base
            Tip: "A lift-up bed turns the floor under it into storage."
 10 H06→D4 (1 s, closed)→H07 (push-in)  Q "No room to open wardrobe doors?"
            A "10 · Sliding shutters. Drawer, shelves and hanging inside."
            Pins: Sliding shutter · Drawer with lock · Hanging rod
            Tip: "Sliding doors need no swing space. Made for small bedrooms."

FloorMap transition → "THE BATH"
 11 H08→D5  Q "Toiletries all over the basin?"  A "11 · Storage under the basin."
            Pins: Vessel basin · Cabinet below   Tip: "Choose moisture-resistant boards for bathrooms."

PAYOFF (~4 s): BeforeAfterSlider on 3 quick pairs, 1.2 s each: K01→C7, H01→D1, H03→D3.
          Then the hook's line-art items fly UP out of frame one by one (whoosh). FloorMap: all 4
          rooms gold, NeedsCounter "11/11" glows.
          Text: "Same small home." / gold "Every need has a place."
SAVE CARD (~4 s): gold "SMALL HOME PLAN" + "Save this ↓" (bounce). 8 lines, 0.2 s apart, icon + ✓:
          1 Appliances behind a shutter  2 One tall pantry for jars  3 Drawers, not shelves, for vessels
          4 Loft for once-a-month things  5 TV and showcase on one wall  6 Built-in bookshelf niches
          7 Lift-up storage bed  8 Sliding wardrobe for small rooms
END CARD (~3.5 s): "Space doesn't matter." / "Plan your space. Plan your home." + FORMA logo +
          "Get your estimate: formastudio.site/estimator" + "Follow @forma_studio_7".

=== RULES ===
- Question/answer text upper third (y 260–560), max 2 lines, never on a hand or mechanism.
- Titles fade/slide in within 10 frames (no half-typed titles).
- Build photos always FIT WIDTH with blurred fill. Never zoom in until the photo becomes a blank wall.
- Keep the slow motion on every mechanism.
- No music (added in Instagram). SFX: pops, ticks, whooshes, line "draw" shimmer, slider swipe,
  room-transition chime, real mechanism sounds. Mix to about -16 LUFS.
- Cover frame: everything inside the centre 1080x1440.
EXPORTS: "Forma-LivedIn-FullHome.mp4"; "Story-LivedIn-FullHome.mp4" = hook + kitchen beat 1
(about 10 s) + card "11 storage ideas inside · Watch the full reel" with y 1250–1600 empty;
"Cover-LivedIn-FullHome.jpg" = payoff slider frame at 50% (K01 | C7) with "Same small home.";
"Save-Card-SmallHome.jpg" = the SMALL HOME PLAN card as a still.
```

## STEP 4 · Post Mon Jan 4, 7:30 pm
**Caption**
> Small home storage ideas from a real South Indian home in Coimbatore, Tamil Nadu.
>
> Small home, so many things? We planned a place for each one. Kitchen: appliances behind a rolling shutter, a tall pantry, a plate rack and pull-out drawer, tandem drawers and loft storage. Living: TV and showcase on one wall, bookshelf niches built into the wall. Bedroom: an upholstered bed wall, a lift-up storage bed and a sliding wardrobe. Bath: storage under the basin.
>
> Save the small home checklist at the end for your own plan.
> Space doesn't matter. Plan your space, plan your home.
>
> We design homes across Tamil Nadu, Kerala and Karnataka. Get your estimate at formastudio.site/estimator
>
> #homeinterior #modularkitchen #southindianhomes #keralahomes #bangaloreinteriors

- **Alt text:** A small South Indian home in Coimbatore, Tamil Nadu, by Forma Studio, from bare site to finished: modular kitchen with rolling shutter, tall pantry, plate rack and tandem drawers; living room TV wall and bookshelf niches; bedroom upholstered bed wall, lift-up storage bed and sliding wardrobe; bathroom vanity; and a small home planning checklist.
- **Location:** Coimbatore, Tamil Nadu. Share to Facebook: ON.
- **Story:** the Story cut with a link sticker to the reel, then Save-Card-SmallHome.jpg with the estimator link sticker "Get your price".
- **Pinned comment:** "Which one do you need most in your home? Reply with the number 1 to 11 👇"

**Owner to confirm before export:**
1. Tandem drawers: **soft-close and full-extension (both confirmed Dec 22)**.
2. The bed: **hydraulic lift-up (confirmed Dec 22)**.
