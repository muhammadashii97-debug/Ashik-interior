# Forma Studio · DON'T BUY series · First-5-seconds fix + "FORMA STUDIO" grid puzzle

Three parts:
1. **PART 1:** paste into the editing chat to fix the 8 videos you already made. The slow motion stays.
2. **PART 2:** paste into the editing chat to make the 8 covers. Six of them join into one picture on the profile.
3. **PART 3:** posting order and grid rules (for you, not the editor).

Layout preview: `grid-puzzle-mockup.jpg` in this folder. Its fonts are stand-ins; the real covers use Playfair and Montserrat.

---

## PART 1 · FIRST 5 SECONDS + FIXES (keep slow motion)

```
Edit the 8 existing Remotion videos (Forma-Movers, -Kitchen, -2BHK, -Wardrobe, -3BHK, -TV, -Study,
-Crockery).

KEEP THE SLOW-MOTION PACING. Do NOT shorten the tier screens, the price holds or the end card.
Only change what is listed below.

================ A. FIRST 5 SECONDS (all 8 videos) ================
Goal: no reason to swipe before 5 s. Something gets better on screen every second, and the first
price is moving by 5.0 s.

FRAME 0 (feed thumbnail):
  - ALL hook lines fully visible and still on frame 0. Today only "until..." types in; show the whole
    line "until you see what ₹X a sq ft gets you." from frame 0.
  - The hero photo starts at about 60% light (exposure 0.6), not dark grey. It should already look good
    as a still in the feed.
  - Under the photo, a tease row: three small tier dots (green #55705B · orange #A3542A · purple
    #4A2F5C), each with "₹ ?" beside it, plus the label "3 budgets inside". Montserrat 30, cream 80%.
  - Keep the "DON'T BUY SERIES · n / 8" pill.

ROOM VIDEOS (Kitchen, Wardrobe, TV, Study, Crockery):
  0.0-2.0  Slow lights-on to full (keep the slow ease) plus a slow push-in, scale 1.00 -> 1.08.
           The signature light (LEDs / glass / lamp / TV screen) blooms at 1.2 s.
  2.0-2.6  The tease dots light up one by one (green, orange, purple; 6 frames apart). Each "₹ ?"
           pulses once.
  2.6-4.4  NO BLANK FRAME.
           - The lit photo zoom-dissolves straight into the gold sketch.
           - The sketch lines are already 30% drawn on the first frame of this scene.
           - The heading ("75 sq ft kitchen. 3 budgets." etc.) arrives in the same frame as the drawing.
           - The signature move starts at 2.8 s and plays slowly: drawers slide / doors open / TV on /
             lamp on / glass shine.
  4.4-5.0  The real photo fills in and the SMART tier band wipes in. The price odometer starts rolling
           at 4.8 s.
  Everything after this keeps its current slow timing (just shifted earlier by the time saved).

2BHK / 3BHK:
  0.0-2.0  Frame 0 shows the full hook; slow lights-on on the hero photo.
  2.0-5.0  - The blueprint is already 40% drawn on its first frame.
           - The walls rise from 2.6 s.
           - The first furniture block drops at 3.4 s; then one block every 0.6 s, with the item
             counter running ("ITEMS 3 / 6" by 5.0 s).
           - No navy screen without drawing.

MOVERS:
  0.0-2.0  - Frame 0 shows "Renting?" AND "Don't buy furniture / you can't carry / when you move." in
             full.
           - The wardrobe photo is at about 60% light; slow lights-on.
  2.0-4.4  - All 3 cards are on screen from 2.0 s; never a single card on an empty background.
           - They flip ✕ -> ✓ at 2.2, 3.0 and 3.8 s.
  4.4-5.0  "INTRODUCING Forma Movers" arrives with the Century board already in frame.

================ B. FIXES FROM REVIEW ================
1. EMPTY FRAMES: no frame may show only a heading on a blank background. This applies at about
   2.6 s in all room videos, and at 9.5-13 s and the blank frame just before the end card in Movers.
2. TV UNIT: add the tier chip under the material line and hold it with the price:
   - Smart "Wall panel extra ₹500 / sq ft"
   - Signature "Wall panel extra ₹800 / sq ft"
   - Luxe "Wall panel extra ₹1,200 / sq ft"
3. 2BHK + 3BHK:
   - Footer: "Prices + 18% GST · Transport ₹2,000 · Lighting extra".
   - Remove "Fixed price, no surprises" from "Every package includes".
   - The footnote "*From drawing approval and site readiness" becomes 26 px, cream 70%.
4. The gold underline under the big price sits in the gap above the small "× sq ft" line. It must
   never touch text.
5. MOVERS product list: route the price-tag string beside the text block, never through text.
6. LIGHT LEAKS: warm gold / amber only, no pink.
7. MOVERS 9.5-13 s: the flat-pack stack, truck and re-assembly stay sharp and readable; no dark
   smear frames.

Keep: all prices, warranties, signature moves, CTA, end card, loop.
Export again with the same file names.
QA: frame 0 readable with all hook lines; no blank frame in the first 5 s; first price rolling by
5.0 s; no pink.
```

---

## PART 2 · COVERS: 6-TILE "FORMA STUDIO" PUZZLE + 2 NORMAL COVERS

```
Make 8 Instagram Reel covers as Remotion <Still>s.
- Every cover file is 1080x1920 (9:16).
- Instagram shows only the CENTRE 1080x1440 (3:4, y 240-1680) on the profile grid.

================ THE PUZZLE (6 covers) ================
Six covers together form one picture on the profile grid, 3 columns x 2 rows, reading:
    row 1:  F O | R M | A ■        (■ = the gold square from our logo)
    row 2:  S T | U D | I O
Final grid positions (Instagram shows the NEWEST post top-left):
    row 1:  Crockery | Study | TV
    row 2:  3BHK | Wardrobe | 2BHK

BUILD:
1. <Still id="PuzzleMaster"> 3240x2880, made of six 1080x1440 tiles.
   BACKGROUND, per tile:
   - That tile's room photo, cover-fit, blur 6 px, brightness 42%:
     - Crockery: home_crockery.jpg
     - Study: home_study.jpg
     - TV: home_tv.jpg
     - 3BHK: home_bedroom.jpg
     - Wardrobe: home_dressing.jpg
     - 2BHK: home_kitchen.jpg
   - Over the WHOLE master: one continuous gold #B8935E grid, 2 px lines every 120 px at 11% opacity,
     plus a soft espresso vignette. The grid lines must run straight across tile edges so the six
     tiles read as one picture.
   LETTERS:
   - Playfair Display 700, cream #EDE4D6.
   - Each row has 6 slots of 540 px. Each letter is centred in its own slot, so NO letter ever
     crosses a tile edge.
   - Font size about 490 px: the widest letter (M) must be 470 px wide or less.
   - Baseline at tile-local y 1000 in both rows.
   - Row 1, slot 6: the gold square (#B8935E).
     - Side = 26% of the cap height.
     - Its top is aligned with the cap top of the letters.
     - x = slot left + 40 px.
   - A very soft 0-20 px warm glow behind the letters.
   ROOM LABEL per tile:
   - Montserrat 600, 62 px, gold, letter-spacing 6 px, centred at tile-local y 1150.
   - Labels: CROCKERY · STUDY · TV UNIT · 3BHK · WARDROBE · 2BHK.
2. Six <Still>s (Cover-Crockery, Cover-Study, Cover-TV, Cover-3BHK, Cover-Wardrobe, Cover-2BHK),
   each 1080x1920:
   - y 240-1680: exactly that tile cut from PuzzleMaster.
   - y 0-240 and y 1680-1920: espresso #14100E. These bands are seen only in the Reels tab.
     - Top band: "DON'T BUY A <ROOM>" (Montserrat 600, 46 px, gold, spaced 8 px, centred at y 140).
     - Bottom band: "from ₹X · n / 8" (Montserrat 500, 40 px, cream 80%, centred at y 1790).
       - Crockery: "from ₹1,300 / sq ft · 8 / 8"
       - Study: "from ₹1,300 / sq ft · 7 / 8"
       - TV: "from ₹1,300 / sq ft · 6 / 8"
       - 3BHK: "from ₹3.79 lakh + GST · 5 / 8"
       - Wardrobe: "from ₹1,300 / sq ft · 4 / 8"
       - 2BHK: "from ₹3.19 lakh + GST · 3 / 8"
   - Nothing important within 30 px of the tile's left and right edges.

================ 2 NORMAL COVERS ================
Cover-Movers and Cover-Kitchen, 1080x1920. Keep everything important inside the centre 1080x1440:
  - Night background.
  - The hook in Playfair cream at the top of the centre area.
  - The lit hero picture in the middle.
  - A gold price pill at the bottom of the centre area.
Movers: "RENTING?" / "Furniture that moves with you." · 3x3 product grid · "from ₹5,999 + GST" · "1 / 8"
Kitchen: "DON'T BUY A KITCHEN" · kitchen_luxe lit · "from ₹1,800 / sq ft" · "2 / 8"

================ QA ================
- Lay the 6 tile centres side by side in final grid order with 4 px gaps. They must read
  FORMA■ / STUDIO, with the grid lines continuous and no letter touching a tile edge.
- Export JPG, quality 95.
```

---

## PART 3 · POSTING ORDER + GRID RULES

The final profile grid looks like this (newest at the top):

| | left | middle | right |
|---|---|---|---|
| row 1 | **Crockery** (FO) | **Study** (RM) | **TV** (A■) |
| row 2 | **3BHK** (ST) | **Wardrobe** (UD) | **2BHK** (IO) |
| row 3 | Kitchen (normal) | Movers (normal) | your older post |

**Posting order:**
1. Movers (normal cover)
2. Kitchen (normal cover)
3. 2BHK
4. Wardrobe
5. 3BHK → after this one the top row reads **STUDIO**
6. TV
7. Study
8. Crockery → **FORMA / STUDIO** is complete

**Rules so the picture doesn't break**
1. **Pinned posts:** unpin all pinned posts before post 3, or pin exactly 3 (a full row). Pinned posts sit first on the grid and push every tile out of place.
2. **Nothing else on the grid during posts 3–8.** Work videos go to Stories during these days, or post them with "Show on profile grid" off if your app has that option.
3. **Finish each row quickly.** Between posts 3–4, 6–7 and 7–8 the top row is half-built and the letters sit in the wrong place. Best is to post 2BHK, Wardrobe and 3BHK on 3 days in a row, take a 2–3 day break (Stories only), then post TV, Study and Crockery on 3 days in a row.
4. **Uploading the cover:**
   - When posting, tap **Edit cover → Add from camera roll** and pick that video's Cover-<Name>.jpg.
   - On the profile-grid crop preview, leave it centred.
5. **After the series:** post in groups of 3 (3 reels, or reels plus a carousel) so FORMA STUDIO moves down one full row at a time and stays intact.
