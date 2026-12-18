# LIVED IN v2: Kitchen + Rest of home · "Build to lived in" · editor prompt

No reshoot. Everything here uses footage that already exists:
- **The clean source clips** behind the two LIVED IN videos. Use the clips in the editor project, NOT the exported MP4s: the exports have titles and subtitles burned into every frame.
- **The 30 build photos** in Drive folder `1GZVXgmhHgCsLBNgEUp-1Chm44TCNvxUI`. Photos are named below by the first 8 characters of their file name.

Story idea for both videos: the bare site is the "before", lit cold and raw. The finished home is the "after", lit warm and alive. Each unit shows build, then a light-sweep cut, then the finished clip. That carries the emotion: we planned every inch of a small space.

Paste everything below the line into the editor chat.

---

## A · Global look (both videos)

**Build photos ("before"):**
- Cool and slightly desaturated: saturation −20%, white balance cooler, contrast +5%, light film grain at 4%.
- Fill the 1080×1920 frame (cover-crop, no black bars).
- Each photo gets a slow push-in, 1.00 to 1.08 scale over its time on screen, plus a small 2 to 3% pan.
- Upscale first: the photos are 576 to 720 px wide. Use Upscayl, which is free, or CapCut "Enhance", at 2x.

**Finished clips ("after"):**
- Neutralise the yellow-green cast, then grade warm and rich: contrast +12%, brightness +3%, saturation +8%, gamma 1.05, light sharpen, soft vignette.
  - ffmpeg version: `colortemperature=temperature=5800:mix=0.6,eq=contrast=1.12:brightness=0.03:saturation=1.08:gamma=1.05,curves=preset=medium_contrast,unsharp=5:5:0.6,vignette=PI/5`
  - Remotion version: `filter: contrast(1.12) saturate(1.08) brightness(1.03)` plus a radial-gradient vignette overlay.
- Stabilise, then reframe each clip at 1.10 to 1.35x so heads and backs don't block the product. Crop points are listed per shot below.
- **Keep the slow motion.** Ramp to 0.5x on the key moment (shutter rolling, drawer gliding, door swinging), then back to 1x.

**Transition from build to finished:**
- A diagonal light sweep: a thin warm-white gradient, 0.5 s, crossing at 30°.
- At the same moment, the frame shifts from the cool grade to the warm grade.
- Where the angles line up, use a match-cut zoom.
- No spins and no glitch effects.

**Text:**
- Same fonts as the series: Playfair Display for the big lines, Montserrat for small text, gold accent.
- Unit numbers 01 to 0X in gold. Keep the "FORMA STUDIO · LIVED IN" kicker.
- A small "BUILD" tag (Montserrat 22 px, letter-spaced, 60% white) on the photos, and a "LIVED IN" tag on the finished clips.
- Text sits in the upper third, never over a hand or a mechanism. Max 2 lines.

**Sound:**
- Leave the music track EMPTY. The owner adds a fast-beat trending song in Instagram.
- Cut on a 120 BPM grid (one cut every 2 beats).
- Voiceover in the owner's voice, cleaned and normalised to −14 LUFS. English subtitles on screen.
- Sound effects at low level:
  - A soft camera shutter on each build photo
  - A whoosh on each light sweep
  - Real mechanism sounds: shutter roll, drawer glide plus soft-close, door swing, bed lift
  - A low hit on the end card

## B · KITCHEN v2 (about 26 s) · `Forma-LivedIn-Kitchen-v2.mp4`

| Time | Picture | On-screen text | Tanglish voiceover (say it naturally) |
|---|---|---|---|
| 0.0–2.5 | Photo **379cdd4b** (bare U-shaped base, red floor), cool grade, slow push-in | **A small U-shaped kitchen.** Where does everything go? | Chinna kitchen. Ellaam enga vaikradhu? |
| 2.5–4.5 | Fast build montage, 0.6 s each: **6835c8b9**, **583aa37c**, **b7efe3ed**. Shutter SFX on each. | **We didn't add space. We planned it.** | Space add pannala. Plan pannom. |
| 4.5–8.0 | **01** Photo **25f23bb6** (0.9 s), light sweep, then the appliance-unit clip with the shutter rolling at 0.5x | **01 · Appliance unit** Mixer and grinder behind a rolling shutter. | Mixer, grinder, ellaam rolling shutter-kulla. |
| 8.0–11.0 | **02** Photo **66f0b346** (0.9 s), sweep, then the pantry clip with the door swing at 0.6x | **02 · Tall pantry** Every jar, one unit. | Ella groceries-um oru tall pantry-la. |
| 11.0–14.5 | **03** Photo **98168e31** (0.9 s), sweep, then the plate-rack clip cropped 1.35x to the upper-right (plates only, no head); then photo **379cdd4b**, sweep, and the plate-drawer clip cropped 1.25x to the drawer | **03 · Plates** Built-in rack. Pull-out drawer. | Plates-ku built-in rack, pull-out drawer. |
| 14.5–17.5 | **04** Photo **fdf5c72a** (empty cutlery tray, 0.9 s), sweep, then the top-down drawer clip with the glide at 0.5x and soft-close SFX | **04 · Tandem drawers** Every vessel, its own place. | Ovvoru paathiramum athoda idathula. |
| 17.5–20.0 | **05** Photo **252e1a44** (empty loft carcass, 0.9 s), sweep, then the loft clip | **05 · Loft** Storage up to the ceiling. | Ceiling varaikkum storage. |
| 20.0–23.0 | Photo **b7efe3ed** (bare wall units, 1 s), long sweep, then the wide kitchen clip stabilised, slow push-in, warmest grade | **Same small kitchen.** Nothing on the counter. | Adhe chinna kitchen. Counter-la onnum illa. |
| 23.0–26.0 | End card | **Space doesn't matter.** Plan your space. Plan your kitchen. · FORMA STUDIO · formastudio.site | Space mukkiyam illa. Plan your space, plan your kitchen. |

## C · REST OF HOME v2 (about 26 s) · `Forma-LivedIn-Home-v2.mp4`

| Time | Picture | On-screen text | Tanglish voiceover |
|---|---|---|---|
| 0.0–2.5 | Photo **10f6149e** (bare navy wall, only a zigzag ledge and a socket), cool grade, push-in | **Small rooms. Bare walls.** | Chinna rooms. Verum suvaru. |
| 2.5–4.5 | Build montage, 0.6 s each: **c7c552a5**, **6e688e7c**, **d318a7ea** | **So every wall got a job.** | Adhaan ovvoru suvarukkum oru velai kuduthom. |
| 4.5–8.0 | **01** Photo **10f6149e**, sweep, then the TV-wall clip, ending on the showcase shelf (lamp, plant, toys) | **01 · TV wall** TV, showcase and display, one wall. | TV, showcase, display, ellaam oru suvarula. |
| 8.0–11.0 | **02** Photo **c7c552a5** (empty niches), sweep, then the bookshelf clip | **02 · Bookshelf** Built into the wall. Zero floor space. | Suvarukkulla shelf. Floor space waste illa. |
| 11.0–14.0 | **03** Photo **6e688e7c** (bed-wall frame), sweep, then the bed-wall clip with a slow push-in | **03 · Bed wall** Upholstered, wall to wall. | Full upholstered bed wall. |
| 14.0–16.5 | **04** Photos **d318a7ea**, then **65f0cdd2** (bed lifted, storage open): slow push-in, bed-lift SFX, warm grade on these two (they show the finished bed) | **04 · Storage bed** Lift it. Storage underneath. | Bed-a thooki paarunga. Keezha full storage. |
| 16.5–19.0 | **05** The wardrobe clip, with photos **b1385fd4** / **ec51b78f** (inside: drawer, shelves, hanging) as a 0.8 s insert | **05 · Wardrobe** Sliding. No door swing in a small room. | Sliding wardrobe. Door thirakka idam thevai illa. |
| 19.0–21.5 | **06** Photo **3f8c16fc**, sweep, then the vanity clip | **06 · Vanity** Storage under the basin. | Basin keezha storage. |
| 21.5–23.0 | A 4-way split of the finished TV wall, bookshelf, bed wall and vanity, using the clean clips with the warm grade | **Small home. Nothing left out.** | Chinna veedu. Edhuvum miss aagala. |
| 23.0–26.0 | End card | **Space doesn't matter.** Plan your space. Plan your home. · FORMA STUDIO · formastudio.site | Plan your space, plan your home. |

## D · AI: what to use and what not
**Use AI only to clean, never to change the work:**
- Upscale and denoise the build photos (Upscayl, CapCut Enhance or Remini) and the video (CapCut "Enhance quality", or Topaz Video AI if available).
- Auto-captions in Tamil and English (CapCut).
- Remove small static clutter in the build photos with CapCut "Remove object" or a similar tool: a loose wire, debris, a cardboard sheet on the floor.

**Don't:**
- Don't generate a fake "cluttered before" of this client's kitchen. The real build photos are a stronger, honest before, and Instagram labels AI-made content "AI info", which costs trust.
- Don't use image-to-video AI that animates or redraws the cabinets.
- Don't change finishes, colours or hardware.

## E · Export and QA
- 1080×1920, 30 fps, H.264, about 26 s each. Save to Drive > Work Videos > December. Keep the old versions.
- Also export a Story cut of each: 0 to 8 s, plus a 3 s card "See the full reel", with y 1250 to 1600 left empty for the link sticker.
- **QA checklist:**
  - No burned-in old titles anywhere.
  - No head or back blocking a product.
  - Every claim on screen is visible in the shot.
  - Text sits inside the middle 1080×1440 on the cover frame.
  - The first frame is the bare-site photo, with no logo first.
- **Cover:**
  - Kitchen: a split frame, the bare U-shape on the left and the finished kitchen on the right, with "Same small kitchen."
  - Home: the bare navy wall and the finished TV wall, with "Every wall got a job."

## F · Owner to-do (better quality, optional)
- The build photos in Drive are WhatsApp-compressed (576 to 720 px). If the phone still has the originals, upload them from the Gallery straight to that Drive folder (or send them on WhatsApp as a "Document"). That will be the biggest quality jump.
- Please confirm that the wardrobe photos (b1385fd4, ec51b78f) and the vanity photo (3f8c16fc) are from this same home. The vanity basin in the photo looks different from the finished one. If either is from another home, drop it.
