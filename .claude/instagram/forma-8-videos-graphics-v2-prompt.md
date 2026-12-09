# Forma Studio · "DON'T BUY" series · 8 videos · v2 (better graphics)

Replaces `Forma_8_Videos_Graphics_Prompt.md`. Same hooks, same prices, much richer motion.

**How to use in the editing chat**
1. Upload `Forma_Video_Assets_Dec2026.zip` and paste **PART A** once.
2. Paste one block from **PART B** at a time, in this order: Movers, Kitchen, 2BHK, Wardrobe, 3BHK, TV unit, Study, Crockery.
3. After each draft, check it against the **QA list** (end of PART A). If anything is wrong, use **PART D**.
4. Post with the cover and caption from **PART C**.

**What changed from the last version**
- **Remotion is used properly.** The prompt now names the exact packages:
  - `@remotion/transitions`, `@remotion/effects`, `@remotion/paths`, `@remotion/motion-blur`, `@remotion/shapes`, `@remotion/google-fonts`, `@remotion/layout-utils`;
  - `@remotion/three` where 3D is needed.
- **Each video gets its old signature move back, built properly:**
  - Kitchen: drawers slide out.
  - Wardrobe: doors open on 3D hinges.
  - TV: the screen powers on and shows the price.
  - Crockery: glass shine and the shelves light up.
  - Study: the desk lamp clicks on.
  - 2BHK: a blueprint rises into a 3D home.
  - 3BHK: "One more room."
  - Movers: wood → furniture → truck.
- **Before → after happens inside the first 1.5 s of every video.** This is our best-performing move (Nov 20 reel: 1,660 views).
- **Movers changes:**
  - No fitting price, no delivery price, no "Porter".
  - Positive points only.
  - A new **WOOD → FURNITURE** build.
  - The problem cards now flip into Forma answers, so the video ends positive.
  - Every price now holds for 3 s (3 products per screen).
- **Growth layer:**
  - Series badge "1 of 8".
  - "Next in the series" teaser plus an animated **+ Follow** tap on every end card.
  - A comment question (1 / 2 / 3).
  - A save cue on the compare screen.
  - Seamless loop.
- **Shorter:** tier videos are about 23 s instead of 24-25 s, and Movers is about 32 s.

---

## PART A · MASTER PROMPT (paste once)

```
You are a senior motion designer building 8 short vertical videos in REMOTION for FORMA STUDIO,
an interior woodwork company in Coimbatore. The last version looked flat: text sliding over still
photos. This version must look like a premium brand film. Use real Remotion tools: springs,
TransitionSeries, path drawing, effects, motion blur and 3D. Every video must be clear with the sound OFF.
Output: 1080x1920, 30 fps, H.264 (CRF 18), NO audio track. Trending audio is added later in Instagram.

================ 0. REMOTION SETUP ================
- Run `npx remotion upgrade` first. Many effects below need Remotion 4.0.529 or newer.
- Add the packages with `npx remotion add <pkg>`:
  - @remotion/transitions: TransitionSeries, wipe, slide, fade, flip, plus a custom tier-colour wipe;
  - @remotion/effects: shine(), glow(), vignette(), noise(), lightLeak(), zoomBlur(), brightness(),
    exposure(), whiteBalance(), dropShadow();
  - @remotion/paths: evolvePath() for every line that draws itself;
  - @remotion/motion-blur: HtmlInCanvasMotionBlur on fast moves (zoom punch, flying cards, truck);
  - @remotion/shapes: pins, stars, circles, arrows;
  - @remotion/google-fonts: Playfair Display, Montserrat, Noto Sans;
  - @remotion/layout-utils: fitText() so long words like "CROCKERY UNIT" never overflow;
  - @remotion/three: React Three Fiber for the 3D home (2BHK/3BHK) and the Movers build.
  - If @remotion/three gives trouble, fall back to CSS 3D (perspective 1600px, preserve-3d).
- Animate ONLY with useCurrentFrame() + interpolate() / spring(). No CSS transitions or keyframes,
  because they do not render. Put interpolate() inline in style. Use the scale / translate / rotate
  properties.
- Images go in public/ and use staticFile(). Use <Img> or <CanvasImage> so effects can be applied.
- Structure:
  - src/brand.ts holds colours, fonts and timings.
  - src/fx/ holds one component per graphic, G1-G24 below, each taking props.
  - src/signature/ holds the 8 signature moves S1-S8.
  - src/videos/ holds the 8 compositions.
  - src/covers/ holds the 8 <Still> covers (1080x1350).
- Register 8 <Composition>s (Forma-Movers, Forma-Kitchen, Forma-2BHK, Forma-Wardrobe, Forma-3BHK,
  Forma-TV, Forma-Study, Forma-Crockery) and 8 <Still>s (Cover-Movers ... Cover-Crockery).
- Each video is a <TransitionSeries>. Tier changes use a custom presentation: a panel in the tier
  colour sweeps diagonally across in 15 frames, carrying a thin gold edge line.
- Global overlays on every frame, on top of everything:
  - film grain: noise() at 3% opacity, re-seeded every 2 frames;
  - vignette() on dark scenes;
  - the progress bar (rule 6).
- Render:
  - videos: npx remotion render <id> out/<id>.mp4 --codec h264 --crf 18
  - covers: npx remotion still <id> out/<id>.jpg

================ 1. WATCH-TIME + GROWTH RULES (most important) ================
1. FRAME 0 IS THE THUMBNAIL. On frame 0 the first hook lines are already fully visible over a striking
   picture. No black frame and no fade from black.
2. BEFORE -> AFTER IN THE FIRST 1.5 s. Every hook starts "bare": the picture is a gold line sketch or a
   dark, unlit photo. By 1.5 s it is fully lit (G1). This is our best-performing pattern.
3. SOMETHING MOVES EVERY 1-1.5 s: a pin, a line, a counter, a light, or a camera push.
   - The only still things are prices during their hold.
   - Even then the picture behind keeps a slow push-in and the light keeps breathing (±4% brightness,
     3 s cycle).
4. ONE IDEA PER SCREEN: at most 6 words per line and 3 lines of text at once.
5. READING TIME:
   - Any text stays at least 2 s.
   - Every PRICE holds completely still at least 3 s, after its roll finishes.
6. PROGRESS BAR: 6 px gold line at y = 1508, filling left to right over the whole video.
   It has a small glowing head dot.
7. PATTERN INTERRUPT every 4-5 s: a zoom punch (scale 1.00 -> 1.08 in 6 frames, settle with a spring,
   motion blur on), a tier wipe, or a light-leak flash (lightLeak() overlay at 35% on scene cuts).
8. NO OVERLAPPING TEXT, EVER. Old text fully leaves (8 frames) before new text arrives. Pictures may
   overlap.
9. Cuts on a 0.5 s grid (every 15 frames) so trending audio syncs later.
10. COMMENT CTA (G20) before the end card: "Which one would you pick?" with 1 / 2 / 3.
11. SAVE CUE: on the compare screen, a small bookmark icon drops in and bounces once, with "Save for
    later".
12. FOLLOW + NEXT (end card, section 8): "Next in the series: <next room>" and a "+ Follow" button
    that gets tapped.
13. SERIES BADGE: during the hook only, a small pill near the bottom of the safe zone (y 1440):
    "DON'T BUY SERIES · n / 8". Montserrat 26, gold outline.
14. LOOP: the last 0.5 s is a match cut to an exact copy of frame 0, so the replay is seamless.

================ 2. LAYOUT + SAFE ZONE ================
- All text and prices stay inside x 80-940 and y 250-1500.
  - Instagram covers the top 250 px, the bottom 400 px and the right 140 px.
  - Pictures and backgrounds may run full-bleed.
- PRICE SCREEN (top to bottom):
  - tier band y 250-338, with the G8 meter inside it on the right;
  - price y 350-470;
  - total line y 480;
  - material line y 522;
  - picture y 570-1230, kept 85% of the frame width or more;
  - callouts / upgrade cards y 1250-1440;
  - footer y 1462.
- SIZES:
  - prices 116-130 px;
  - headlines 90-150 px;
  - body text 40-48 px;
  - chips 31-34 px;
  - footer 26 px.
  - Use fitText() for any headline that may overflow 860 px.

================ 3. BRAND ================
COLOURS:
- night #14100E
- espresso #2A211B
- cream #EDE4D6
- paper #F6F1EA
- gold #B8935E (highlight #D9B77E)
- ink #2A211B
- muted #7A6A5C
- red #B3412E (only for ✕)
TIERS:
- SMART ESSENTIALS #55705B (tint #E6ECE6): badge "BEST PRICE"
- SIGNATURE COMFORT #A3542A (tint #F3E3D8): badge "MOST CHOSEN" (gold, stamps in, one soft pulse
  plus a shine() sweep)
- FORMA LUXE #4A2F5C (tint #E9E1EF): badge "PREMIUM"
- FORMA MOVERS: warm wood brown #6B4A32
FONTS:
- Playfair Display 700 for headlines and prices.
- Montserrat 500-700 for labels, letter-spaced 4-18 px for small caps.
- Noto Sans for the ₹ sign only.
- Numbers use the Indian format: ₹1,35,000 · ₹10,39,000.
LOGO: logo.png (the "F" is 3 cream bars plus a gold square top-right). For the end-card build, re-draw
  it in SVG so the bars can animate.
BACKGROUNDS are never flat:
- paper scenes: radial gradient #FBF8F3 -> #EDE5DA, plus a faint 40 px blueprint grid at 5%;
- night scenes: radial #2A211B -> #14100E, plus slow floating dust motes (20-30 tiny gold dots,
  noise-driven drift, 15-30% opacity).

================ 4. MOTION LANGUAGE (premium feel) ================
- EASING:
  - UI moves use Easing.bezier(0.16, 1, 0.3, 1).
  - Pops use spring({damping: 14, stiffness: 160}).
  - Heavy objects (boards, furniture blocks) use spring({damping: 10, mass: 1.4}) plus a 3 px landing
    shake and a dust puff.
- TEXT:
  - Text rises 24 px while it fades in (10 frames).
  - Headlines enter word by word, 4 frames apart, with a slight blur 6px -> 0.
  - Prices roll in with G5.
- CAMERA: every picture has a slow push-in (1.00 -> 1.06) plus a 10-20 px drift. Each scene drifts in
  a different direction.
- DEPTH: give pictures a soft shadow (dropShadow) and a 2-layer parallax. The picture card moves at
  1.0x; the gold grid, dust and pins move at 1.15x.
- LIGHT: warm light is the hero of this brand.
  - Use glow() on LED strips and lamps.
  - Use shine() for sweeps over glass, mirror and polish.
  - Use exposure()/brightness() for lights-on.
- MOTION BLUR: wrap zoom punches, flying cards, the truck and falling furniture blocks in
  HtmlInCanvasMotionBlur (shutterAngle 180, samples 8).
- TRANSITIONS (15 frames):
  - tier-colour diagonal wipe between tiers;
  - zoom-through (zoomBlur) into a picture for scene changes;
  - hard cut inside fast lists.
  - Never cross-fade text.

================ 5. PHOTO NOTES (read before building) ================
- Tier photos ({kitchen,wardrobe,tv,study,crockery}_{smart,signature,luxe}.jpg):
  - These are white-background illustrations, about 900x870.
  - On PAPER scenes, draw them with mixBlendMode "multiply" so the white disappears and the unit floats
    on the paper.
  - On NIGHT scenes, put them in a rounded 28 px card with a 2 px gold hairline border and a warm glow
    behind.
  - Most photos already have printed dimension arrows ("72" (Width)" etc.). Do NOT draw a second set.
    Use G3 "glow-trace" on top of the printed arrows instead.
- TV screen position (percent of the image, ±1%, check in Studio):
  - tv_smart: x 30-80%, y 38-66%
  - tv_signature: x 40-86%, y 38-65%
  - tv_luxe: x 27-72%, y 39-65%
- study_smart.jpg has a desk lamp. Its head is at about x 80%, y 40%. Use it for the lamp move.
- crockery_*.jpg already show small orange callout dots with leader lines. Put our gold G4 pins
  exactly on those dots.
- wardrobe_*.jpg show the wardrobe OPEN, with no shutters. The S2 doors are built in code over the photo.
- home_*.jpg are small (350-760 px wide).
  - Never show them bigger than 1.4x their own size.
  - Use them in mosaics and cards, never full-bleed.
- FM-*.jpg (Movers) are 1200x900. The product sits in the middle of a brown wall.
  - Always crop/zoom so the PRODUCT fills about 85% of the card height.
  - FM-W900D_front.jpg is a cut-out of the wardrobe (296x648). Use it no larger than about 1.6x.

================ 6. SIGNATURE MOVES (one per video; these made the old videos good) ================
S1 KITCHEN · DRAWERS SLIDE OUT
   - The gold line drawing of the L-kitchen draws (G2).
   - Its two base drawer fronts, drawn as closed rectangles, then slide OUT toward the camera.
     - They move 0 -> 70 px with perspective, so the bottom edge grows; spring.
     - Two thin runner lines appear.
   - Then kitchen_smart.jpg fills in through the lines. It already shows open drawers, so it matches.
   - The LED strip under the upper cabinets blooms (glow()).
S2 WARDROBE · DOORS OPEN ON 3D HINGES
   - Build 3 shutter panels in code over the photo's 3 sections.
     - Each panel is a laminate in cream #EAE0D2 with a soft vertical grain from noise().
     - Each has a slim gold profile handle and a soft edge shadow.
   - Doors swing: the left door on its left hinge, the right door on its right hinge, the middle door
     on its left hinge. Rotation is rotateY 0 -> ±105°, with perspective 1600 px and 3 frames between
     doors.
   - Behind them, the real photo is revealed. When a door passes 60°, the interior lights glow on
     (exposure 0.55 -> 1.0).
S3 TV · SCREEN POWERS ON
   - The screen area (section 5 coordinates) is black.
   - It shows a thin white horizontal line (2 frames), which opens vertically (6 frames) into a soft
     warm glow.
   - The tier PRICE appears ON the screen (Playfair, cream on espresso), then flies up into the price
     position (motion blur), and the screen settles to a soft gradient.
   - Use it on every tier.
S4 CROCKERY · GLASS SHINE + SHELVES LIGHT UP
   - shine() sweeps diagonally across the glass doors (0.8 s).
   - Then the shelf lights switch on one shelf at a time, top to bottom, 4 frames apart. Each shelf
     gets a small glow() bloom.
S5 STUDY · LAMP CLICKS ON
   - The scene starts dark (brightness 0.35).
   - A small "click" ring pops at the lamp head (x 80%, y 40%).
   - A warm cone of light (a radial gradient with screen blend) spreads from the lamp across the desk.
     The rest of the photo warms up in 0.8 s.
S6 2BHK · BLUEPRINT RISES INTO A 3D HOME
   - A floor plan draws on a navy-to-espresso blueprint grid (evolvePath, 1.0 s).
   - The camera tilts to isometric and the walls extrude upward (@remotion/three boxes with warm
     plaster material and a soft key light).
   - Room labels float above: LIVING · KITCHEN · BED 1 · BED 2.
   - Furniture blocks drop into rooms with heavy springs and dust puffs. Each block is wood-textured
     and has a floating label.
S7 3BHK · ONE MORE ROOM
   - The finished 2BHK model sits still for 0.3 s.
   - Zoom punch. Gold "One more room." appears.
   - BED 3 extrudes up beside it, and its wardrobe drops in.
S8 MOVERS · WOOD -> FURNITURE -> TRUCK -> NEW HOME (see Video 1)

================ 7. GRAPHICS LIBRARY (reusable components) ================
G1  LIGHTS-ON:
    - The picture goes from exposure 0.4 + saturation 0.6 to 1.0 / 1.0 over 0.8 s.
    - LED and lamp areas bloom with glow().
    - A light-leak flash at 25% on the moment it is fully lit.
G2  SKETCH-TO-REAL:
    - A gold 3 px line drawing of the unit draws itself with evolvePath (outline, then shelves, then
      doors) in 1.0 s on the blueprint grid.
    - Then the real photo fills in through a bottom-to-top mask with a soft 40 px feather.
    - The lines stay 0.3 s on top, then fade.
G3  DIMENSION GLOW-TRACE:
    - A bright gold dot with a short tail travels along the photo's printed dimension arrow in 0.5 s.
    - On arrival a clean pill pops over the label: "6 ft", "7 ft", "10 ft", etc.
    - Width first, then height.
G4  CALLOUT PINS:
    - Numbered gold dots spring onto exact parts of the photo; a ring pulses once.
    - A leader line draws (evolvePath) to a white label card at the side.
    - Max 3 per screen, 0.4 s apart. They stay until the scene ends.
G5  PRICE ODOMETER:
    - Each digit rolls into place from below, with motion blur, staggered 2 frames, 0.4 s total.
    - Then a gold underline swoosh draws (0.3 s).
    - Then a single shine() sweep runs across the number.
    - Then it HOLDS completely still for 3 s or more.
G6  MATERIAL STACK:
    - An isometric board corner splits into layers (0.6 s), holds 1.5 s, then closes.
    - Each layer gets a label:
      - HDHMR = "high-density fibre core + laminate";
      - BWP plywood = "cross layers of hardwood + waterproof glue".
    - The brand name sits on top.
G7  UPGRADE STACK: when moving up a tier, 2-3 "+ upgrade" cards fly in from the previous tier's colour
    (motion blur) and stack in the callout area. Each card has a "+" in a gold circle.
G8  TIER METER: 3 segments (Smart · Signature · Luxe) in the tier band. The active one fills in its
    tier colour with a liquid fill (0.4 s).
G9  WARRANTY SHIELD: a gold shield stamps onto the picture corner (scale 1.3 -> 1.0, 2 px shake, small
    spark burst). Inside: "5 YR" or "2 YR"; under it: "wood".
G10 BEFORE/AFTER SLIDER:
    - Smart vs Luxe photos share the frame. A gold handle with a round grip auto-drags left -> right
      -> centre.
    - The price labels ride on each side.
G11 COUNTER: a big number ticks up 0 -> N with a small bounce on each step.
G12 ISOMETRIC HOUSE: see S6.
G13 COINS: gold coins (3D-looking discs with an edge highlight) drop into a stack with a clink bounce
    while "Save ₹X" counts up.
G14 HANGING PRICE TAG:
    - A wooden-brown price tag on a gold string swings in from the top.
    - A damped pendulum: rotate 18° -> -9° -> 4° -> 0 over 0.9 s.
    - Then it holds still.
G15 ROUTE MAP:
    - A stylised Coimbatore street grid in thin gold lines (no real map tiles).
    - Two pins: OLD HOME and NEW HOME.
    - A dashed route draws while a small truck icon drives along it (motion blur), its headlights
      glowing.
G16 SWATCH FAN: 5 colour swatches fan out from one pivot like a paint fan deck. Each one is labelled.
    A small wardrobe icon's shutter changes to match each swatch.
G17 CHECK LIST: gold ticks spring in one by one beside text lines.
G18 FLIP CARD:
    - A dark card shows a red ✕ problem.
    - It flips (rotateY 180°, 0.5 s, the flip() presentation) to a cream card with a gold ✓ Forma
      answer.
G19 LIGHT SWEEP: shine() streak across glass, mirror or polish once (0.8 s).
G20 TAP CTA:
    - "Which one would you pick?" with three big round buttons 1 / 2 / 3 in the tier colours.
    - A finger icon taps "2", which pulses, and a small comment bubble pops: "2!"
G21 SAVE CUE: a bookmark icon drops in, bounces once, and fills gold. Text: "Save for later".
G22 FOLLOW BUTTON:
    - A rounded "+ Follow" button in Instagram style, but in brand colours (gold fill, espresso text).
    - A finger taps it and it changes to "Following ✓" (cream outline).
G23 LIGHT-LEAK CUT: lightLeak() overlay (hueShift toward warm gold) over a scene cut, 12 frames.
G24 DUST + SAWDUST PARTICLES: 30-60 small particles with noise drift. They are used for landings and
    for cutting in the Movers build.

================ 8. END CARD (every video, 3.0 s, night background) ================
0.0-0.6  The F logo builds bar by bar (springs, 3 frames apart), then the gold square pops with a
         shine(). "FORMA STUDIO" letter-spaces in (18 px).
0.6-2.5  HOLD. Lines appear in order, 3 frames apart, then everything is still:
           - "Get your estimate" (gold pill)
           - "formastudio.site"
           - "WhatsApp +91 97873 67367"
           - map pin + "Coimbatore"
         At 1.0 s, a small card above the pill: "Next in the series: <NEXT>" (given in each block).
         Beside it is the G22 "+ Follow" button, which gets tapped at 1.3 s.
2.5-3.0  Match cut back to frame 0 (the loop).

================ 9. WORDING RULES ================
- Warranty:
  - Kitchen (all tiers): "5-year wood · 1-year accessories".
  - Wardrobe / TV / Crockery / Study: Smart "2-year wood · 1-year accessories"; Signature and Luxe
    "5-year wood · 1-year accessories".
  - Movers: "2-year panel warranty".
  - Never write "10 year" or "2 years accessories".
- Footer on price screens: "Prices + 18% GST". NO date anywhere (no month, no year).
- Use only the prices in each block. Do not round them and do not invent discounts or offers.
- Brand names (Blum, Hettich, Ebco, Century, Sainik, Archidply) appear as plain text only, no logos.
- MOVERS ONLY: no fitting charge, no delivery charge, no "Porter", no negative wording at the end.

================ 10. QA BEFORE EXPORT ================
- Search all text for: "2026", "Nov", "Dec", "10 year", "2 years accessories", "Porter", "Fitting ₹".
  None may appear.
- Scrub frame by frame:
  - frame 0 readable;
  - before -> after done by 1.5 s;
  - no text outside x 80-940 / y 250-1500;
  - no overlapping text;
  - every price still for 3 s or more;
  - something moving at least every 1.5 s;
  - the last frame matches frame 0.
- Check the photos: none stretched, home_* photos no bigger than 1.4x, Movers products large in frame.
- Export Forma-<Name>.mp4 and Cover-<Name>.jpg (1080x1350).
```

---

## PART B · VIDEO BLOCKS (paste one at a time after PART A)

### VIDEO 1 · FORMA MOVERS (≈ 32 s) · series 1/8 · next: "Kitchen"

```
VIDEO: FORMA MOVERS. Ready-made furniture you take with you when you move. Target: people renting
in Coimbatore. Tone: warm, positive, smart choice.
Assets: FM-W600, FM-W900D, FM-BW900, FM-DR600, FM-CR900, FM-TV1500, FM-TV1800, FM-SD1200, FM-SS1200
(.jpg), FM-W900D_front.jpg (cut-out), logo.png

0.0-2.0  HOOK (night)
  Frame 0:
    - "Renting?" (Playfair 170, gold) at y 300.
    - Below it, FM-W900D.jpg zoomed to the wardrobe, in a rounded card y 640-1380, DARK (exposure 0.4).
  0.3 s: "Don't buy furniture / you can't carry / when you move." enters word by word (cream 58,
    y 470-610).
  0.4-1.2 s: G1 lights-on on the wardrobe, then a light-leak flash.
  Series pill "DON'T BUY SERIES · 1 / 8".
2.0-5.0  FLIP CARDS (night), G18
  3 cards, 1.0 s each. Each shows its ✕ side for 0.4 s, then flips to ✓ with a gold tick spring:
    ✕ "Fixed to the wall. Stays behind."  ->  ✓ "Comes apart. Moves with you."
    ✕ "Heavy. Hard to shift."             ->  ✓ "Flat-packs into a small load."
    ✕ "New house? Buy it all again."      ->  ✓ "Same furniture. New home."
  The cards stay stacked until 5.0 so all three ✓ lines can be read together (the last one is on
  screen 2 s). Zoom punch on the 3rd flip.
5.0-9.0  WOOD -> FURNITURE (paper, blueprint grid). Signature build, @remotion/three or CSS 3D.
  Title through this part: "INTRODUCING" (gold, spaced, 30) / "Forma Movers" (Playfair 124, ink),
  y 270-440.
  a) 5.0-5.6 BOARD:
     - A full Century board (Off White laminate face, light-brown MDF edge with speckle from noise())
       drops in flat with a heavy spring, a 3 px shake and a dust puff (G24).
     - A small stamp on its face: "CENTURY PRE-LAM MDF".
  b) 5.6-6.6 CUT:
     - A gold dashed cutting path draws over the board (evolvePath) outlining 6 panels:
       SIDE · SIDE · TOP · SHELF · DOOR · DOOR.
     - A bright spark head travels along the path, spraying sawdust particles.
     - Under the board: "Cut to size." (body 44).
  c) 6.6-7.4 EDGE + DRILL:
     - The panels lift apart (exploded view, springs).
     - A gold line runs along every panel edge (edge-banding).
     - Small drill dots pop with tiny ring pulses.
     - Text: "Edged. Drilled."
  d) 7.4-8.4 BUILD:
     - The panels fly together in 3D into the wardrobe carcass (motion blur): sides stand up, the top
       lands, the shelf slides in.
     - The two doors swing onto their hinges in Wenge Brew #3C2925.
     - Text: "Built to move."
  e) 8.4-9.0 MATCH:
     - The 3D wardrobe morphs into the real FM-W900D_front.jpg (mask wipe bottom -> top, shine()).
     - Text: "From board to bedroom."
9.0-12.0 IT MOVES WITH YOU (night), S8 + G15
  - The wardrobe splits into 6 vertical strips. Each turns 90° and lands as a plank in a neat
    flat-pack stack, tied with a gold strap line.
  - Route map: OLD HOME -> NEW HOME. The truck carries the stack along the dashed route (motion blur).
  - At NEW HOME the planks reverse-animate back into the wardrobe, with a sparkle (G19).
  - Caption only after it re-assembles: "Your furniture moves too." (gold Playfair 64).
12.0-24.0 THE RANGE (paper), 3 screens x 4.0 s, tier-style brown wipe between screens
  Each screen:
    - A category label (gold, spaced) and a counter "n / 9" top-right.
    - The 3 products arrive one at a time, 0.4 s apart. Each arrives big, then shrinks into its row
      (spring).
    - Rows are about 300 px tall, at y 380-1420. Each row has:
      - left: the photo card, cropped so the product is about 85% of the card height;
      - right: name (Playfair 54), code · size (Montserrat 26, muted), one feature line (30), and a
        G14 hanging price tag with the price (Playfair 64) and "+ GST".
    - By 1.2 s all 3 prices are on screen. They hold still to 4.0 s (2.8-3.0 s hold).
    - Light moves on a product during the hold: the mirror and glass get G19 sweeps.
  SCREEN 1 · WARDROBES
    - Single wardrobe 600 · FM-W600 · 600 x 2100 x 560 mm · ₹14,999 · "1 door · 5 shelves · fits
      narrow walls"
    - Wardrobe 900 with drawers · FM-W900D · 900 x 2100 x 560 mm · ₹19,999 · "2 doors + 2 drawers"
    - Baby wardrobe · FM-BW900 · 914 x 1676 x 457 mm · ₹20,999 · "2 doors + 2 drawers · child locks"
  SCREEN 2 · BEDROOM + DINING + LIVING
    - Dressing unit 600 · FM-DR600 · 600 x 1800 x 400 mm · ₹14,999 · "Full mirror door · 3 drawers"
    - Crockery 900 · FM-CR900 · 900 x 1800 x 400 mm · ₹14,999 · "2 glass doors · 2 closed below"
    - TV console 1500 · FM-TV1500 · 1500 x 450 x 400 mm · ₹9,999 · "2 drawers + open bay · TVs up
      to 55""
  SCREEN 3 · LIVING + STUDY
    - TV console 1800 · FM-TV1800 · 1800 x 450 x 400 mm · ₹11,999 · "Door · 2 drawers · door · TVs
      up to 65""
    - Study desk 1200 · FM-SD1200 · 1200 x 750 x 550 mm · ₹9,999 · "2-drawer pedestal · modesty panel"
    - Study top shelf 1200 · FM-SS1200 · 1200 x 600 x 300 mm · ₹5,999 · "Sits on the desk · no wall
      drilling"
  At 23.5 all 9 photos snap into a 3x3 grid for 0.5 s with "9 pieces. Fixed prices."
  Footer on every range screen: "Prices + 18% GST" (nothing else).
24.0-26.0 COLOURS (night), G16
  - "Pick your shutter colour" / "93 Century shades".
  - The fan opens with 5 named swatches: Off White #F3F2F0 · Sonoma Oak #C5AE8E · Urban Teak #B9885D ·
    Wenge Brew #3C2925 · Ocean Green #133D4D.
  - The small wardrobe's shutter changes to match each one.
  - Line: "Century pre-laminated MDF · Off White body".
26.0-28.0 BUY-BACK (night)
  - A gold double-ring seal springs in and slowly rotates its outer ring text: "BUY-BACK / up to 50% /
    as store credit*".
  - Coins (G13) drop beside it.
  - Then: "Moving on? We buy it back." Footnote: "*Terms apply".
28.0-29.5 WHY FORMA MOVERS (night), G17, positives only. 4 ticks, 3 frames apart:
    ✓ Fixed price, no package needed
    ✓ Fitted at your home
    ✓ 2-year panel warranty
    ✓ Buy-back as store credit*
29.5-30.5 G20 CTA: "Which room first?" with 3 buttons: 1 Bedroom · 2 Living · 3 Study.
          The finger taps 1.
30.5-33.5 END CARD. NEXT = "Kitchen". Then the loop cut.
```

### VIDEO 2 · KITCHEN (≈ 23 s) · series 2/8 · next: "2BHK home"

```
VIDEO: KITCHEN. Sample size 75 sq ft (L-shape, Run A 120" · Run B 108" · 96" high).
Assets: kitchen_smart.jpg, kitchen_signature.jpg, kitchen_luxe.jpg, logo.png

0.0-2.0  HOOK (night)
  Frame 0:
    - "DON'T BUY A" (gold, spaced 46) / "KITCHEN" (Playfair 150, cream).
    - Below: the kitchen_luxe card, DARK, with the gold line sketch over it.
  0.3 s: "until you see what ₹1,800 a sq ft gets you." (cream 44, 2 balanced lines).
  0.4-1.2 s: G1 lights-on. The glass cabinet LEDs bloom, then a light-leak flash.
  Series pill "DON'T BUY SERIES · 2 / 8".
2.0-4.0  S1 DRAWERS (paper)
  - G2 sketch of the L-kitchen; the 2 drawer fronts slide out.
  - kitchen_smart fills in; the LED strip blooms.
  - G3 glow-trace on the printed arrows: pills "10 ft", "9 ft", "8 ft high".
  - Text: "75 sq ft kitchen. 3 budgets."
4.0-8.5  TIER 1 · SMART ESSENTIALS (G8 step 1, badge BEST PRICE)
  - 0.5 s wipe in. G5 "₹1,800 / sq ft", which holds still.
  - Total: "= ₹1,35,000 for 75 sq ft + GST". Material: "HDHMR pre-laminated · Ebco".
  - Photo kitchen_smart. G4 pins: 1 "Internal shelves" · 2 "Soft-close hinges" · 3 "Sink cabinet +
    drawer unit".
  - G9 shield "5 YR wood", with "1-year accessories" under it.
8.5-13.0 TIER 2 · SIGNATURE COMFORT · MOST CHOSEN (orange wipe, step 2)
  - G7 cards fly in: "+ Sainik 710 BWP plywood" · "+ Acrylic shutters" · "+ Hettich hardware".
  - G5 "₹2,800 / sq ft" · "= ₹2,10,000 for 75 sq ft + GST" · "Sainik 710 BWP · Hettich".
  - Photo kitchen_signature, at 70% size, with the G6 BWP board stack opening at its lower-right
    corner: "cross layers + waterproof glue".
  - Pins: "Acrylic shutters" · "12 mm + WPC double back".
  - Shield 5 YR. The MOST CHOSEN badge stamps in with shine().
13.0-17.5 TIER 3 · FORMA LUXE (purple wipe, step 3)
  - G7: "+ Archidply BWP" · "+ PU / glass shutters" · "+ Blum hinges".
  - G5 "₹3,800 / sq ft" · "= ₹2,85,000 for 75 sq ft + GST" · "Archidply BWP · Blum / Hettich".
  - Photo kitchen_luxe. G19 shine on the glass shutters; the glass cabinet glow blooms.
  - Pins: "PU / glass shutters" · "Blum hinges" · "Hettich runners". Shield 5 YR.
17.5-19.5 COMPARE (paper)
  - G10 slider Smart vs Luxe. The labels ₹1,800 and ₹3,800 ride on each side.
  - Headline: "Same size. 3 budgets."
  - G21 save cue.
19.5-20.5 G20: "Which one would you pick?" 1 / 2 / 3
20.5-23.5 END CARD. NEXT = "2BHK home". Then the loop.
Footer on price screens: "Prices + 18% GST"
```

### VIDEO 3 · 2BHK WHOLE HOME (≈ 30 s) · series 3/8 · next: "Wardrobe"

```
VIDEO: 2BHK WHOLE-HOME WOODWORK PACKAGE.
Assets: home_kitchen.jpg, home_bedroom.jpg, home_tv.jpg, home_crockery.jpg, home_study.jpg,
home_dressing.jpg, logo.png

0.0-2.5  HOOK (night)
  Frame 0:
    - "DON'T BUY A" / "2BHK INTERIOR" (Playfair 118, fitText).
    - Below: home_kitchen.jpg in a card, DARK.
  0.3 s: "until you see what ₹3.19 lakh gets you."
  0.4-1.2 s: G1 lights-on on the kitchen (the under-cabinet LEDs and the island strip bloom).
  Series pill "3 / 8".
2.5-7.0  S6 THE HOME BUILDS ITSELF (blueprint -> 3D), with a G11 counter.
  Furniture drops into rooms, each with a floating label:
    Kitchen 75 sq ft -> Wardrobe 6x7 ft (Bed 1) -> Wardrobe 6x7 ft (Bed 2) -> Study 4x6 ft ->
    TV unit + wall panel -> Crockery 4x6 ft
  The counter ticks 1 -> 6, then: "6 ITEMS. ONE PACKAGE."
  The camera orbits 15° slowly through the whole scene.
7.0-11.5 TIER 1 · SMART ESSENTIALS (step 1)
  - Label "2BHK · WHOLE-HOME WOODWORK". G5 "₹3,19,000 + GST", which holds.
  - G13 coins: "Save ₹8,450 vs buying separately".
  - A 2x3 mosaic of the 6 room photos. Each one lights on in turn (G1, 3 frames apart).
  - Material: "HDHMR kitchen + pre-lam MDF units · Ebco".
  - G9 shield, with the small line "Kitchen 5-yr wood · other units 2-yr wood".
11.5-16.0 TIER 2 · SIGNATURE COMFORT · MOST CHOSEN (step 2)
  - G7: "+ Sainik 710 BWP kitchen" · "+ HDHMR 16 mm units" · "+ Hettich".
  - G5 "₹5,29,000 + GST" · G13 "Save ₹15,140 vs buying separately".
  - The mosaic re-lights in warmer light.
  - Shield 5 YR: "5-year wood · 1-year accessories".
16.0-20.5 TIER 3 · FORMA LUXE (step 3)
  - G7: "+ Archidply BWP kitchen" · "+ HDHMR 18 mm units" · "+ Blum".
  - G5 "₹8,59,000 + GST" · G13 "Save ₹21,560 vs buying separately".
  - G19 sweep across the mosaic. Shield 5 YR.
20.5-23.0 PICK YOUR LEVEL (paper)
  - 3 cards slide up in the tier colours: SMART ₹3,19,000 · SIGNATURE ₹5,29,000 (MOST CHOSEN, raised
    20 px, gold glow) · LUXE ₹8,59,000.
  - They hold still 2.5 s. G21 save cue.
23.0-25.5 TRUST (night), G17
  ✓ 45-day target delivery*
  ✓ Fitting, edge-finish & cleaning included
  ✓ Up to 5-year wood warranty
  Footnote: "*From drawing approval and site readiness"
25.5-26.5 G20: "Which one fits your home?" 1 / 2 / 3
26.5-29.5 END CARD. NEXT = "Wardrobe". Then the loop.
Footer on price screens: "Prices + 18% GST · Transport ₹2,000 · Lighting extra"
```

### VIDEO 4 · WARDROBE (≈ 23 s) · series 4/8 · next: "3BHK home"

```
VIDEO: WARDROBE. Sample size 6 x 7 ft (72" x 84").
Assets: wardrobe_smart.jpg, wardrobe_signature.jpg, wardrobe_luxe.jpg, logo.png
Same structure and timing as KITCHEN, with these changes:
HOOK:
  - "DON'T BUY A" / "WARDROBE" / "until you see what ₹1,300 a sq ft gets you."
  - Frame 0 shows wardrobe_luxe with its S2 code-built doors CLOSED and dark.
  - 0.4-1.2 s: the doors swing open and the interior lights up. This is the before -> after.
  - Series pill "4 / 8".
2.0-4.0  S2 on wardrobe_smart (paper): G2 lines, then the doors, then the photo.
  - G3 glow-trace pills "6 ft" and "7 ft".
  - Text: "6 x 7 ft wardrobe. 3 budgets."
TIER 1 SMART: ₹1,300 / sq ft · "= ₹54,600 for 6 x 7 ft + GST" · "Pre-laminated MDF · Ebco"
  - Pins: Hanging rods + shelves · 1 drawer · Mirror on one shutter.
  - Shield "2 YR wood", with "1-year accessories".
TIER 2 SIGNATURE (MOST CHOSEN): ₹2,300 / sq ft · "= ₹96,600" · "HDHMR 16 mm · Hettich"
  - G7: + HDHMR 16 mm · + Tie & belt organiser · + Aluminium profile handles.
  - G6 HDHMR stack.
  - Pins: 2 drawers + tie & belt organiser · Mirror on one shutter · Aluminium profile handles.
  - Shield 5 YR.
TIER 3 LUXE: ₹4,000 / sq ft · "= ₹1,68,000" · "HDHMR 18 mm · Blum"
  - G7: + HDHMR 18 mm · + Mirror pull-out · + Blum Tandembox drawers.
  - The mirror pull-out slides out 60 px (a cropped slice of the photo), then G19 shine on the mirror.
  - Pins: Mirror pull-out · Jewellery / watch tray · 2 Blum Tandembox drawers. Shield 5 YR.
COMPARE slider ₹1,300 <-> ₹4,000 + G21 · CTA 1/2/3 · END CARD (NEXT = "3BHK home") · loop.
Footer: "Prices + 18% GST"
```

### VIDEO 5 · 3BHK WHOLE HOME (≈ 31 s) · series 5/8 · next: "TV unit"

```
VIDEO: 3BHK WHOLE-HOME WOODWORK PACKAGE. Same structure and graphics as 2BHK, with these changes:
HOOK:
  - "DON'T BUY A" / "3BHK INTERIOR" / "until you see what ₹3.79 lakh gets you."
  - Frame 0 shows the home_bedroom card, dark. 0.4-1.2 s: G1 lights-on.
  - Series pill "5 / 8".
2.5-8.0 S7 ONE MORE ROOM:
  - The 2BHK isometric model builds fast (1.5 s).
  - Zoom punch, then gold "One more room." while BED 3 extrudes beside it.
  - Items drop in. Counter 1 -> 7: "7 ITEMS. ONE PACKAGE."
    Kitchen 80 sq ft · Wardrobe x3 (6x7 ft each) · Study 4x6 ft · TV unit + wall panel ·
    Crockery 4x6 ft
TIER 1 SMART:
  - ₹3,79,000 + GST · Save ₹12,050 vs buying separately · HDHMR kitchen + pre-lam MDF units · Ebco
  - Shield text: "Kitchen 5-yr wood · other units 2-yr wood"
TIER 2 SIGNATURE (MOST CHOSEN):
  - ₹6,29,000 + GST · Save ₹25,740 · Sainik 710 BWP kitchen + HDHMR 16 mm · Hettich · Shield 5 YR
TIER 3 LUXE:
  - ₹10,39,000 + GST · Save ₹28,560 · Archidply BWP kitchen + HDHMR 18 mm · Blum · Shield 5 YR
PICK YOUR LEVEL cards · TRUST ticks (same 3 lines and footnote) · CTA "Which one fits your home?"
· END CARD (NEXT = "TV unit") · loop.
Footer: "Prices + 18% GST · Transport ₹2,000 · Lighting extra"
```

### VIDEO 6 · TV UNIT (≈ 23 s) · series 6/8 · next: "Study unit"

```
VIDEO: TV UNIT. The rate is for the 6 x 1.5 ft base unit; the photo shows the full 72" x 60" wall.
Assets: tv_smart.jpg, tv_signature.jpg, tv_luxe.jpg, logo.png
Same structure and timing as KITCHEN, with these changes:
HOOK:
  - "DON'T BUY A" / "TV UNIT" / "until you see what ₹1,300 a sq ft gets you."
  - Frame 0: tv_luxe, dark, with the screen off.
  - 0.4-1.2 s: S3 the screen powers on and the shelf LEDs bloom.
  - Series pill "6 / 8".
2.0-4.0 SKETCH-TO-REAL on tv_smart:
  - G3 pills "6 ft" and "5 ft high".
  - A gold dashed box draws around the base: "6 x 1.5 ft base".
  - Text: "One wall. 3 budgets."
EVERY TIER: S3. The price appears ON the TV screen first, then flies up into the price position.
TIER 1 SMART: ₹1,300 / sq ft · "= ₹11,700 for 6 x 1.5 ft base + GST" · "Pre-laminated MDF · Ebco"
  - Pins: Closed storage · Cable holes · Basic handles.
  - Tier chip: "Wall panel extra ₹500 / sq ft". Shield 2 YR.
TIER 2 SIGNATURE (MOST CHOSEN): ₹2,300 / sq ft · "= ₹20,700" · "HDHMR 16 mm · Hettich"
  - G7: + Open niche · + Wall-hung option · + Aluminium profile handles.
  - Pins: Closed storage + open niche · Floor or wall-hung · Aluminium profile handles.
  - Chip "Wall panel extra ₹800 / sq ft". Shield 5 YR.
TIER 3 LUXE: ₹4,000 / sq ft · "= ₹36,000" · "HDHMR 18 mm · Blum"
  - G7: + Floating unit · + Glass display · + Hidden cables.
  - Pins: Wall-hung floating unit · Glass display niche · Concealed cable channel.
  - Chip "Wall panel extra ₹1,200 / sq ft". Shield 5 YR.
COMPARE slider ₹1,300 <-> ₹4,000 + G21 · CTA 1/2/3 · END CARD (NEXT = "Study unit") · loop.
Footer: "Prices + 18% GST"
```

### VIDEO 7 · STUDY UNIT (≈ 23 s) · series 7/8 · next: "Crockery unit"

```
VIDEO: STUDY UNIT. Sample size 4 x 6 ft (48" x 72").
Assets: study_smart.jpg, study_signature.jpg, study_luxe.jpg, logo.png
Same structure and timing as KITCHEN, with these changes:
HOOK:
  - "DON'T BUY A" / "STUDY UNIT" / "until you see what ₹1,300 a sq ft gets you."
  - Frame 0: study_smart, DARK.
  - 0.4-1.2 s: S5. The lamp clicks on and warm light spreads over the desk.
  - Series pill "7 / 8".
2.0-4.0 SKETCH-TO-REAL on study_signature:
  - G3 pills "4 ft", "6 ft", "2 ft desk depth".
  - Text: "4 x 6 ft study. 3 budgets."
TIER 1 SMART: ₹1,300 / sq ft · "= ₹31,200 for 4 x 6 ft + GST" · "Pre-laminated MDF · Ebco"
  - Pins: Worktop + 1 drawer · Open shelves · Basic handles. Shield 2 YR.
TIER 2 SIGNATURE (MOST CHOSEN): ₹1,900 / sq ft · "= ₹45,600" · "HDHMR 16 mm · Hettich"
  - G7: + HDHMR worktop · + Overhead shelf · + Cable grommet.
  - Pins: HDHMR worktop · Open + overhead shelf · Cable grommet. Shield 5 YR.
TIER 3 LUXE: ₹3,800 / sq ft · "= ₹91,200" · "HDHMR 18 mm · Blum"
  - G7: + 36 mm thick-look top · + Lockable drawer · + Glass cabinet.
  - The laptop screen in the photo gets a soft glow.
  - Pins: 36 mm thick-look worktop · 2 Blum drawers, 1 with lock · Glass overhead cabinet (G19 on
    the glass). Shield 5 YR.
COMPARE slider ₹1,300 <-> ₹3,800 + G21 · CTA "Work from home? Pick 1, 2 or 3" ·
END CARD (NEXT = "Crockery unit") · loop.
Footer: "Prices + 18% GST"
```

### VIDEO 8 · CROCKERY UNIT (≈ 23 s) · series 8/8 · last in series

```
VIDEO: CROCKERY UNIT. Sample size 4 x 6 ft (48" x 72").
Assets: crockery_smart.jpg, crockery_signature.jpg, crockery_luxe.jpg, logo.png
Same structure and timing as KITCHEN, with these changes:
HOOK:
  - "DON'T BUY A" / "CROCKERY UNIT" (Playfair 118, fitText) / "until you see what ₹1,300 a sq ft gets
    you."
  - Frame 0: crockery_luxe, DARK.
  - 0.4-1.2 s: S4. The glass shine runs, then the shelves light top to bottom.
  - Series pill "8 / 8".
2.0-4.0 SKETCH-TO-REAL on crockery_smart:
  - G3 pills "4 ft" and "6 ft".
  - Text: "4 x 6 ft crockery unit. 3 budgets."
TIER 1 SMART: ₹1,300 / sq ft · "= ₹31,200 for 4 x 6 ft + GST" · "Pre-laminated MDF · Ebco"
  - Pins on the printed orange dots: Closed storage + open niche · Shelves · 1 drawer. Shield 2 YR.
TIER 2 SIGNATURE (MOST CHOSEN): ₹2,500 / sq ft · "= ₹60,000" · "HDHMR 16 mm · Hettich"
  - G7: + Glass doors · + Contrast niche · + Cutlery tray.
  - S4 on the glass doors.
  - Pins: Glass doors, wooden frame · Contrast niche back · Drawer + cutlery tray. Shield 5 YR.
TIER 3 LUXE: ₹4,600 / sq ft · "= ₹1,10,400" · "HDHMR 18 mm · Blum"
  - G7: + Fluted / tinted glass · + Glass shelves · + Blum Tandembox.
  - S4 again, brighter.
  - Pins: Fluted / tinted glass · Glass shelves · 2 Blum Tandembox drawers. Shield 5 YR.
COMPARE slider ₹1,300 <-> ₹4,600 + G21 · CTA 1/2/3 · loop.
END CARD: instead of "Next in the series", show "All 8 are on our profile". The Follow tap stays.
Footer: "Prices + 18% GST"
```

---

## PART C · COVERS, CAPTIONS, POSTING

**Covers (<Still> 1080×1350, one template for a clean grid):**
- Night background and the lit hero picture.
- Hook in Playfair, centred in the middle 1080×1080 area, because the grid crops to 4:5 / 1:1.
- Gold "from" price chip.
- Small "n / 8" pill.

| # | Cover text | Picture | Price chip |
|---|---|---|---|
| 1 | RENTING? · Furniture that moves with you | 3×3 product grid | from ₹5,999 + GST |
| 2 | DON'T BUY A KITCHEN | kitchen_luxe lit | from ₹1,800 / sq ft |
| 3 | DON'T BUY A 2BHK INTERIOR | 6-photo mosaic | from ₹3.19 lakh + GST |
| 4 | DON'T BUY A WARDROBE | wardrobe_luxe, doors half open | from ₹1,300 / sq ft |
| 5 | DON'T BUY A 3BHK INTERIOR | 3D home, BED 3 glowing | from ₹3.79 lakh + GST |
| 6 | DON'T BUY A TV UNIT | tv_luxe, screen on | from ₹1,300 / sq ft |
| 7 | DON'T BUY A STUDY UNIT | study_smart, lamp on | from ₹1,300 / sq ft |
| 8 | DON'T BUY A CROCKERY UNIT | crockery_luxe lit | from ₹1,300 / sq ft |

**Captions**
- Each caption has one first line, a short body and a single follow ask; three hashtags go at the end.
- Pin the comment "Comment 1, 2 or 3 and we'll reply with what it costs for your size".
- The video already asks for the comment.

1. **Movers**
   - First line: "Renting in Coimbatore? Don't buy furniture you'll leave behind."
   - Body: "9 pieces, fixed prices from ₹5,999 + GST. Comes apart, moves with you, and we buy it back as store credit when you're done.*"
   - Ask: "Follow for the next 7 rooms in the series."
   - Hashtags: #coimbatore #rentalhome #formastudio
2. **Kitchen**
   - First line: "Same 75 sq ft kitchen. Three budgets."
   - Body: "₹1,800, ₹2,800 or ₹3,800 a sq ft. See what changes at each step: board, shutters, hardware."
   - Ask: "Follow for part 3: the full 2BHK."
   - Hashtags: #coimbatoreinteriors #modularkitchen #formastudio
3. **2BHK**
   - First line: "A full 2BHK in woodwork from ₹3.19 lakh + GST."
   - Body: "Kitchen, 2 wardrobes, study, TV unit, crockery. One package, three levels."
   - Ask: "Follow for part 4: wardrobes."
   - Hashtags: #2bhkinterior #coimbatore #formastudio
4. **Wardrobe**
   - First line: "A 6×7 ft wardrobe from ₹54,600 + GST."
   - Body: "Watch what ₹1,300, ₹2,300 and ₹4,000 a sq ft gets you inside."
   - Ask: "Follow for part 5: the 3BHK."
   - Hashtags: #wardrobedesign #coimbatoreinteriors #formastudio
5. **3BHK**
   - First line: "One more room. 3BHK woodwork from ₹3.79 lakh + GST."
   - Body: "7 items, one package, three levels. Pick yours in the comments."
   - Ask: "Follow for part 6: TV units."
   - Hashtags: #3bhkinterior #coimbatore #formastudio
6. **TV unit**
   - First line: "Your TV wall, three budgets."
   - Body: "From ₹11,700 + GST for a 6×1.5 ft base. Wall panel priced separately per sq ft."
   - Ask: "Follow for part 7: study units."
   - Hashtags: #tvunitdesign #coimbatoreinteriors #formastudio
7. **Study**
   - First line: "Working from home? This is what a 4×6 ft study costs."
   - Body: "₹31,200, ₹45,600 or ₹91,200 + GST."
   - Ask: "Follow for the last one: crockery units."
   - Hashtags: #studyroom #coimbatoreinteriors #formastudio
8. **Crockery**
   - First line: "Glass, light and storage. A 4×6 ft crockery unit, three budgets."
   - Body: "From ₹31,200 + GST."
   - Ask: "Follow so you have all 8 when you're ready to build."
   - Hashtags: #crockeryunit #coimbatoreinteriors #formastudio

**Posting**
- Post one video every two to three days, in order, so the "Next in the series" promise is kept.
- In between, post work reels (before → after site videos). They are what grows the account, and the package videos turn that audience into enquiries.
- Add a trending audio track in Instagram at low volume.
- Reply to every 1 / 2 / 3 comment within the first hour.
- Send serious buyers to formastudio.site/estimator or WhatsApp.

---

## PART D · FIX-UP PROMPTS (if a draft comes back wrong)

- **Still looks flat:**
  > Every photo needs a push-in plus drift, a 2-layer parallax, light breathing, and one graphic event every 1-1.5 s. Use the real signature move for this video (Section 6), not a fade. Add motion blur to fast moves and a light-leak on scene cuts.
- **Signature move missing or fake:**
  > Build S<n> exactly as written: code-built doors / drawers / screen / lamp over the photo, using the coordinates in Section 5. No stock icons.
- **Too fast to read:**
  > Hold every price completely still for 3 full seconds after its roll. Every text stays at least 2 s. Don't shorten the end card.
- **Text overlapping:**
  > Remove every cross-fade between text. Old text leaves in 8 frames before new text enters. Use tier-colour wipes.
- **Text cut off on Instagram:**
  > Move all text inside x 80-940 and y 250-1500.
- **Photos blurry or small:**
  > home_* no bigger than 1.4x. Movers products fill about 85% of their card. Tier photos at 85% of the frame width or more.
- **White box around tier photos:**
  > On paper scenes, set mixBlendMode multiply. On night scenes, use the rounded gold-hairline card.
- **Wrong numbers or extra text:**
  > Use only the prices in the block, in Indian format. Footer "Prices + 18% GST". No date. Movers: no fitting or delivery charges and no "Porter".
