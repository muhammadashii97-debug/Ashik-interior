# LIVED IN · Full Home · selects + clean-up pack (Dec 22)

Owner confirmed (Dec 22): **tandem drawers are soft-close and full-extension**; **the bed is a hydraulic lift-up bed**.

Every shot the video will use is now cut out of the raw clips, in story order. Sheet: `livedin-fullhome-selects-sheet.jpg`.
Files sent to the owner:
- `FullHome-selects-clips.zip` = 24 short clips, `clip_<code>.mp4` (H.264, upright, original frame rate: DJI 60 fps, iPhone 30 fps).
- `FullHome-selects-frames.zip` = one full-size still per clip, `frame_<code>.jpg`.

Codes match `livedin-fullhome-clip-guide.md`. (Build photos keep their own names: K01 to K11 for the kitchen, H01 to H08 for the home.)

## What to clean (only these 11; the other 13 are good as they are)

| Code | Shot | Remove | Best method |
|---|---|---|---|
| **K5** | Glide to chimney and hob | Black chimney cable hanging on the tiles (optional) | CapCut AI remove on the clip (cable doesn't move) |
| **K6** | Tandem drawer top-down | Same cable at the top of the frame (optional) | Crop the top 10%, or CapCut AI remove |
| **K9** | Plate rack above the sink | Brown stains on the tiles under the rack, taped tap pipe, water pot and cup, the head at the right | **Crop to the rack** (top 60%, centre-left), then AI clean what is left |
| **K11** | Wide kitchen | Very orange colour (no objects to remove) | Colour only: temperature −25 to −30, tint slightly green, to match K1 to K8 |
| **L2** | Navy TV wall | Set-top box, wires, white cable on the TV unit and floor | CapCut AI remove (3 s clip, slow pan) |
| **L3** | Showcase | Black inverter box and wires on the bottom shelf and floor | Crop the bottom 25%, or AI remove |
| **L4** | Navy wall, zigzag ledge | Hanging wire, white paint patch, bag on the chair | AI remove, or skip this shot (optional) |
| **B3** / **B3b** | Sliding wardrobe | Cardboard boxes on top, clothes pile at the left | Use whichever take is cleaner; crop the top + left, then AI remove what is left |
| **T1** / **T1b** | Vanity + basin | Green printed protective sticker around the basin | AI remove (basin doesn't move: easy) |
| **T2** | Vanity top-down | Same green sticker | AI remove |

Also still to clean if not done yet: build photos **H04, H05** (lift-up bed) and **H07** (wardrobe inside); prompts are in `livedin-fullhome-plan.md`, Step 1. The kitchen build photos K01 to K11 were cleaned for v2; reuse those.

## How to clean (cheapest first)
1. **Crop or trim** it out. Most problems sit at the edge.
2. **Video AI remove** (CapCut: select the clip → Edit → AI remove / Eraser → brush over the item; it tracks it through the clip). Or a text-prompt video tool (Runway): paste the VIDEO prompt below.
3. **If the video result flickers or warps:** clean the `frame_<code>.jpg` still with Gemini / ChatGPT using the PHOTO prompt below, and we use that still with a slow push-in (about 1.5 s) instead of the clip.

After every AI edit, play it full size. If any cabinet, handle, shutter, tile, basin or appliance moved, bent or changed colour, don't use it: go back to cropping.

**VIDEO PROMPT** (base + the line for that clip)
```
Remove only the items described below from this video. Keep every cabinet, shutter, door, handle,
basin, tile, appliance, the person's hands and the camera movement exactly the same. Do not change
colours, add objects, or alter the shape of anything. Natural, photorealistic, no flicker.
```

**PHOTO PROMPT** (for frame_<code>.jpg; base + the same line)
```
Edit this real photo of a finished home interior. Remove only the items described below and fill
the area with the same wall, tile, floor or cabinet surface around it. KEEP EXACTLY THE SAME: every
cabinet, shutter, door, handle, basin, tile pattern, appliance, light, wall colour, window and the
camera angle. Do not move, reshape, recolour, add or remove anything else. Do not add decor, plants
or people. Do not crop or extend. Photorealistic, sharp, same lighting, highest resolution.
```

| Code | Line to add (both prompts) |
|---|---|
| K5 / K6 | `Remove the black power cable hanging down the wall tiles from the chimney.` |
| K9 | `Remove the brown water stains and marks on the white wall tiles below the plate rack, the taped tap pipe on the wall, the steel water pot and the cup beside the sink, and the person's head on the right. The tiles should look clean and continuous.` |
| L2 | `Remove the set-top box, all wires and the white cable on the TV unit and the floor. The TV unit shelves should look empty and clean.` |
| L3 | `Remove the black inverter box and the wires on the bottom shelf and floor.` |
| L4 | `Remove the hanging wire and the white paint patch on the navy wall, and the bag on the chair.` |
| B3 / B3b | `Remove the cardboard boxes on top of the wardrobe and the clothes pile on the left. Keep the wardrobe top edge and wall clean.` |
| T1 / T1b / T2 | `Remove the green printed protective sticker tape wrapped around the basin, so the basin is plain smooth beige.` |

## Send back
Upload the cleaned files to one Drive folder, same names with `-clean` added (for example `clip_K9-clean.mp4`, `frame_T1-clean.jpg`). Untouched clips don't need re-uploading.
Then I check every cleaned file frame by frame and write the final build prompt for the editing bot.

## Note for the build (later)
- DJI clips (K1 to K8, K11, K12) are 816×1920, narrower than 9:16. In the build, scale to fill 1080 wide (about 1.32x) or use a blurred fill; the subject is centred, so fill works.
- B2 is landscape (1920×1080): use as a slow pan across a 1080×1920 crop.
- 60 fps clips: 0.5x slow motion stays smooth. 30 fps clips: use frame blending / optical flow for slow motion.

## DONE Dec 22: cleaned by me (no CapCut needed)
I installed an AI eraser (LaMa) in the work session. For each clip it cleaned one frame, then tracked that clean patch through every frame, so nothing flickers. All clips were also converted from iPhone HDR to standard colour (bt709), so iPhone and DJI shots match.
Final pack sent to the owner: `FullHome-final-clean-pack.zip` (21 clips + 3 photos). Before/after sheet: `livedin-fullhome-cleaned-before-after.jpg`.

| File | What was done | Length |
|---|---|---|
| clip_K5-clean | Chimney cable removed | 5.5 s |
| clip_K9-clean | Stabilised + cropped to the rack, 1080×1350 (pot, stains, tap, head out of frame) | 0.8 s (use 0.5x) |
| clip_K11-clean | Orange cast removed, colours matched to DJI 094 | 13 s |
| clip_L2-clean | Set-top box, wires, cable, wall marks removed | 1.3 s |
| clip_L3-clean | Inverter, tissue box, router, wires removed | 1.1 s |
| clip_L4-clean | Wire, paint patch, bag removed | 1.7 s |
| clip_B3-clean | Boxes on top removed; ends before the clothes pile | 1.9 s |
| clip_T1b-clean | Green sticker, seal and printed film removed | 1.8 s |
| H04 / H05 / H07 -clean.jpg | Leaning plywood + boards (bed photos), bags and cloth (wardrobe) removed | photos |

Dropped: B3b, T1, T2 (B3 and T1b cover them). K6: crop the top 10% in the edit to hide the cable. All other clips unchanged (already clean), in the same pack.

## DONE Dec 23: one premium grade on every shot ("Forma LIVED IN")
Owner ask: every frame of the full reel at the same colour, contrast and vibrance, looking premium.
- **Per clip:** measured white balance (neutral surfaces) and exposure (black/white points, mid-tone), corrected to one target: warm-neutral whites, black 4, white 96, mid 58 (Lab). The fix is baked into a per-clip 3D LUT, so every frame of a clip gets exactly the same correction (no flicker).
- **Same look on all:** filmic S-curve (deeper shadows, brighter upper mids), soft highlight roll-off, rich blacks, vibrance (muted colours lifted more than strong ones), clean cool shadows + warm highlights, clarity + fine sharpen, subtle vignette.
- **Quality:** light denoise on iPhone clips; handheld iPhone clips (L1-L4, B1-B3, T1b, K10) stabilised (vidstab, auto zoom, no black edges).
- Sent: `FullHome-graded-pack.zip` (21 graded clips `clip_<code>-graded.mp4`, 3 graded photos, `Forma-LIVED-IN.cube`), `FullHome-grade-preview.mp4` (all shots back to back), before/after sheet `livedin-fullhome-grade-before-after.jpg`.
- **Editor rule:** use the -graded files and do NOT add another filter/LUT on them. Apply `Forma-LIVED-IN.cube` only to anything new (extra clips, build photos K01-K11 / H01-H08) so it matches.
- Tools to redo it: `livedin-fullhome-tools/` (render.sh = grade one clip).

## v2 Dec 23: warmer, brighter, punchier + every file 1080×1920 portrait
- Owner: "more warmer, brighter or punchier" and "same portrait, not mixed".
- Grade v2 target: warm whites (a +1.8, b +7.5), mid 62, black 3.5, white 97; stronger S-curve, saturation 1.13 + vibrance 0.42, warmer highlights; more clarity. Measured +4 to +9 brighter than v1.
- All 21 clips are now **1080×1920 full-screen portrait**: DJI clips filled to width and centre-cropped (K4 and K5 framed higher so the wall unit and chimney stay in); K9 re-cut as 9:16 from the stabilised source (0.65 s, use 0.5x); B2 (landscape) turned into a portrait pan from the bed to the headboard (softer, use as a short insert or skip). Photos H04/H05/H07 also 1080×1920.
- Sent: `FullHome-graded-v2-pack.zip`, `FullHome-grade-v2-preview.mp4`. v1 files are replaced by v2.
