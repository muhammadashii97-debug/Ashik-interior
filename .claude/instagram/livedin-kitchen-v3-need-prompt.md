# LIVED IN Kitchen v3 · "Every need has a place" · animated + information version
Built on v2 (Forma-LivedIn-Kitchen-v2.mp4, checked Dec 18). Keep v2's grade, clips C1 to C7, light sweeps and end card.

**What's new in v3**
- **A problem:** the viewer's own counter, overcrowded.
- **A need, then its answer**, for every unit.
- **Information people save:**
  - Feature callouts on each finished clip
  - A "Forma tip" card for each unit
  - A small-kitchen checklist recap at the end
- **More animation:**
  - Line-art clutter in the hook
  - A gold blueprint that draws itself over each build photo
  - Callout pins on each finished clip
  - A ticking checklist
  - A before/after slider in the payoff

About 34 s. Paste everything below the line into the editor.

**Owner, confirm two things before export:**
1. Are the tandem drawers **soft-close** and **full-extension**? If not, delete those two pins in beat 04.
2. Optional: the kitchen size (for example "8 × 7 ft") for the hook. Without it, the hook says "Small kitchen."

---

```
Duplicate "Forma-LivedIn-Kitchen-v2" as "Forma-LivedIn-Kitchen-v3". Keep grade, clips C1–C7, light
sweeps, fonts (Playfair Display / Montserrat), gold #C9A46A, kicker, end card. 1080x1920, 30 fps, ~34 s.
Use Remotion spring() for every pop/slide (damping 14, stiffness 120) and SVG strokeDashoffset for
every line that "draws". No element may sit on a hand or a moving mechanism.

=== REUSABLE ANIMATED PIECES (build once as components) ===
A) <LineArtItem>: gold 3px line icons (mixer, grinder, pressure cooker, kettle, rice tin, spice jar,
   plate stack, steel vessel stack, box). Pop in: scale 0.6→1 spring + 4° wobble settle.
B) <Blueprint>: gold 2px lines that DRAW ON over a build photo in 0.6 s, tracing the main cabinet
   outlines (simple rectangles over the carcass openings + 2–3 dimension ticks with tiny arrow heads,
   no numbers). Then it glows once (opacity 0.6→1→0.6) right before the light sweep. Message: "the plan".
C) <CalloutPin>: a 14px gold dot that pops in on the feature, a 1.5px gold leader line draws out
   (0.25 s) to a label chip (Montserrat 26px, white text on 55% dark-brown glass, 10px radius).
   Pins stagger 0.25 s apart. Pin position follows the feature: keyframe its x/y at start/middle/end
   of the clip so it stays on the object as the camera moves. Max 3 pins per clip.
D) <TipCard>: card 920x170, dark-brown glass (rgba(28,20,14,0.72)), 1px gold border, 16px radius.
   Top line gold Montserrat 22px letter-spaced "FORMA TIP"; body Playfair 34px white, max 2 lines.
   Slides up 40px + fades in over 10 frames, holds ≥1.8 s, fades out. Place at y 1290–1460 unless a
   hand/mechanism is there — then put it at y 300–470 and move the answer text below the kicker.
E) <NeedsChecklist>: top-right under the kicker, 5 small line icons (mixer · jar · plate · vessel ·
   box) at 40% opacity. When each answer starts: that icon fills gold, scales 1→1.25→1, a ✓ draws
   on, soft "tick" SFX.

=== TIMELINE ===
0.0–3.4  HOOK — dark-brown background, the gold line-art counter from the old LIVED IN intro.
         <LineArtItem>s drop onto the counter every 0.18 s with a "pop": mixer, grinder, cooker,
         kettle, rice tin, 6 jars, plate stack, vessel stack. They overlap; the vessel stack wobbles.
         Kinetic text, word by word (each word springs up 30px):
         "Small kitchen." → gold "Too many things." → at 2.4 s replace with "Where does it all go?"
         Fast camera push 1.00→1.06 on the whole hook for energy.
3.4–5.0  Hard cut (white flash 2 frames) to K01-clean, FIT WIDTH with blurred-dark fill above/below.
         <Blueprint> draws the U outline of the base cabinets. Text: "We planned a place for each one."
         <NeedsChecklist> slides in from the right.

NEED → ANSWER BEATS (each: build photo FIT WIDTH + <Blueprint> + QUESTION → light sweep →
finished clip + ANSWER + <CalloutPin>s + <TipCard>; checklist ticks at the sweep)

5.0–10.0  K05 + Blueprint (tall unit outline)            Q: "The mixer lives on the counter?"
          → C1. A: gold "01 · APPLIANCE UNIT" / "Not here. It rolls behind a shutter."
          Pins: "Rolling shutter" (on the shutter) · "Pull-out shelf" (on the shelf)
          Tip: "Plan a plug point inside the unit, so the mixer works without coming out."  ✓ mixer
10.0–15.2 K06 → K07 + Blueprint (shelf lines draw)       Q: "Masala, dal, rice… where do the jars go?"
          → C2. A: "02 · TALL PANTRY" / "One tall unit. Every jar in sight."
          Pins: "Tall pantry" · "Jars at eye level"
          Tip: "Shallow shelves keep every jar visible. Nothing hides at the back."          ✓ jar
15.2–20.4 K08 + Blueprint (rack outline)                 Q: "Wet plates piling up near the sink?"
          → C4 then C3 (C3 cropped 1.3x to the LEFT, no back/head in frame).
          A: "03 · PLATES" / "A built-in rack to dry. A pull-out drawer to store."
          Pins: "Steel plate rack" (C4) · "Pull-out drawer" (C3)
          Tip: "Keep the plate rack close to the sink, so wet plates go straight in."       ✓ plate
20.4–25.6 K09 + Blueprint (drawer box)                    Q: "Vessels stacked and falling over?"
          → C5. A: "04 · TANDEM DRAWERS" / "Every vessel, its own place."
          Pins: "Soft-close" · "Full extension" · "Cutlery tray"   (owner to confirm first two)
          Tip: "Drawers beat shelves for vessels: you see everything, you lift nothing."   ✓ vessel
25.6–29.6 K10 (FIT WIDTH — v2 showed a blank wall here) + Blueprint (loft boxes)
                                                          Q: "Things you use once a month?"
          → C6. A: "05 · LOFT" / "Up in the loft, out of the way."
          Pins: "Loft up to the ceiling"
          Tip: "Use the loft for festival vessels and extra stock."                          ✓ box

29.6–32.6 PAYOFF — BEFORE/AFTER SLIDER: K01-clean (left) and C7 (right) in one frame, a thin gold
          vertical divider with a round handle slides from right to left (1.2 s, ease-in-out),
          revealing the finished kitchen over the bare one. Then the hook's line-art items appear
          over C7 at 60% and fly UP out of frame one by one (0.07 s apart, whoosh). All 5 checklist
          icons glow together. Text: "Same small kitchen." / gold "Everything has a place."
32.6–35.6 SAVE CARD (dark-brown) — title gold "SMALL KITCHEN PLAN" + "Save this ↓" (bounces once).
          5 lines appear 0.25 s apart, each with its gold icon and a ✓ that draws on:
          1 Appliances behind a shutter   2 One tall pantry for jars   3 Plate rack near the sink
          4 Drawers, not shelves, for vessels   5 Loft for once-a-month things
35.6–38.6 END CARD (v2's): "Space doesn't matter." / "Plan your space. Plan your kitchen." + logo +
          formastudio.site + Follow @forma_studio_7.

=== RULES ===
- Max 2 lines of text per element; question/answer in the upper third (y 260–560).
- Titles fade/slide in within 10 frames (no half-typed titles — v2 showed "05 | L").
- Everything on any cover frame stays inside the centre 1080x1440.
- SOUND: no music (added in Instagram). SFX: pops, ticks, whooshes, line "draw" shimmer, slider
  swipe, real mechanism sounds. Mix SFX to about -16 LUFS (v2 was too quiet at ~-27 dB mean).
- EXPORTS: "Forma-LivedIn-Kitchen-v3.mp4";
  "Story-LivedIn-Kitchen-v3.mp4" = 0–10.0 s + "5 storage ideas inside · Watch the full reel" card,
  y 1250–1600 empty;
  "Cover-LivedIn-Kitchen-v3.jpg" = the payoff slider frame at 50% with "Same small kitchen." on top;
  "Save-Card-Kitchen.jpg" = the SMALL KITCHEN PLAN card as a still (for a Story / carousel later).
```

## Caption for v3
> Small kitchen storage ideas from a real South Indian home in Coimbatore, Tamil Nadu.
>
> Small kitchen, too many things? Mixer, grinder, jars, plates, vessels. In this U-shaped kitchen we planned a place for each one: appliances behind a rolling shutter, a tall pantry for every jar, a built-in plate rack and pull-out plate drawer, tandem drawers for every vessel and loft storage up to the ceiling. Nothing left on the counter.
>
> Save the small kitchen checklist at the end for your own plan.
> Space doesn't matter. Plan your space, plan your kitchen.
>
> Next Friday: the rest of this home.
>
> #modularkitchen #smallkitchen #southindianhomes #keralahomes #coimbatoreinteriors

- **Alt text:** Small modular kitchen in a South Indian home in Coimbatore, Tamil Nadu, by Forma Studio, from bare site to finished: rolling shutter appliance unit, tall pantry, plate rack, pull-out plate drawer, tandem drawers, loft storage, and a small kitchen planning checklist.
- **Story:** after the Story cut, post Save-Card-Kitchen.jpg as a second Story with a link sticker to the reel.
