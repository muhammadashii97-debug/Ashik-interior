# LIVED IN · Full Home: raw clip guide and clean-up (Drive folder 1em98pb_mu0C-EWUS-rnqCd8NfXBmYNuF)
I checked all 12 clips frame by frame on Dec 18. Codes (K = kitchen, L = living, B = bedroom, T = bath) are used in the full video plan. The image `livedin-fullhome-selects.jpg` shows one frame of each.

**Main source for the kitchen: DJI_20261113_153609_094 (DJI 094).** Gimbal-steady, 60 fps (smooth 0.5x slow motion), clean, and it shows what's INSIDE every unit. The old phone clip IMG_3457 is used only for the two shots DJI 094 doesn't have: the plate rack above the sink and the loft.

## Clip inventory
| Code | File | Use (seconds) | Shows | Problem | Fix |
|---|---|---|---|---|---|
| **K1** | DJI 094 | 0–3 | Rolling shutter goes up | — | Hero opener for the appliance unit, 0.5x |
| **K2** | DJI 094 | 3–8 | Mixer, grinder, cooker inside; the **mixer pull-out shelf slides out** | — | Best "hidden mixer" shot, 0.5x on the pull-out |
| K2b | DJI 094 | 9–11 | Shutter rolls down | — | Optional "hidden again" |
| **K3** | DJI 094 | 12–15 | Tall pantry doors open to neat rows of jars | — | Hero pantry shot |
| K4 | DJI 094 | 17–24 | Wall unit opens (containers inside) | Arm in frame (fine) | Use 2 s |
| **K5** | DJI 094 | 25–32 | Smooth glide to the chimney and 4-burner hob | Black chimney cable hanging on the tiles | Optional: remove the cable (prompt below) |
| **K6** | DJI 094 | 33–36 | Tandem drawer pulled: vessels + cutlery, top-down | — | Hero drawer shot, 0.5x |
| **K7** | DJI 094 | 47–48 | Pull-out plate basket, top-down | — | Plates shot (replaces the old plate drawer) |
| K8 | DJI 094 | 49–56 | Top-down: drawers stack opening, bottle unit | Rotated view | Rotate to upright in the editor; use 2 s |
| ✗ | DJI 094 | **38–46** | — | Sideways view, body in frame, **gas cylinder, steel pot on the floor, floor stains** | **Don't use** |
| **K9** | IMG_3457 | 37–41 | Plate rack above the sink | **Brown water stains on the wall tiles below the rack, taped tap pipe, water pot and cup by the sink, head in frame** | Crop to the rack (top 60% of frame) **and** clean with AI (prompt below) |
| **K10** | IMG_3457 | 45–53 | Loft doors lifted up to the ceiling | Person reaching (fine, shows the height) | Use 3 s, crop 1.1x |
| **K11** | DJI_20261113_152901_634 | 0–13 | Wide walk-through of the whole kitchen | **Very orange colour** | White balance much cooler (−25 to −30 temp) to match DJI 094. Payoff shot. |
| **K12** | DJI_20261113_153253_593 | 0–2 | Overhead swirl over the hob and chimney | From 2 s: **sink area with stains, pots, wash area** | Use **0–2 s only** (great fast opener/transition) |
| **L1** | IMG_0332 | 5–10 | Built-in bookshelf niches + sofa | — | Good as is |
| **L2** | IMG_0332 | 12–15 | Navy TV wall + TV unit | **Set-top box, wires and a white cable on the TV unit and floor** | AI clean, or crop to the wall + top of the unit |
| **L3** | IMG_0332 | 15–17 | Tall showcase (lamp, plant, toys) next to the TV | **Black inverter box and wires on the bottom shelf** | AI clean, or crop the bottom |
| L4 | IMG_0332 | 0–2 | Navy wall with zigzag ledge, chair | **Hanging wire, white paint patch, bag on the chair** | AI clean, or skip |
| ✗ | IMG_0332 | **10–12** | — | Arch shows a messy next room | **Don't use** |
| **B1** | IMG_0341 | 0–6 | Upholstered bed wall, slow pan | — | Good as is |
| **B2** | IMG_0342 | 0–5 | Bed and bed wall from the side, pouffe (landscape) | Horizontal clip | Crop to vertical, or use as a slow pan |
| **B3** | IMG_0329 / IMG_0330 | 0–4 | White sliding wardrobe | **Cardboard boxes on top of the wardrobe, clothes pile at the left** | AI clean, or crop the top and left |
| **T1** | IMG_0326 / IMG_0327 | 0–5 | Vanity cabinet + vessel basin + mirror | **Green printed protective sticker still on the basin** | AI clean (easy: the basin doesn't move) |
| **T2** | IMG_0328 | 0–5 | Top-down over the vanity and basin to the mirror | Same sticker | AI clean |

**Not in any clip** (use the cleaned build photos): the lift-up storage bed (H04/H05) and the wardrobe interior (H07).

## How to clean the video clips
Use the cheapest method that works, in this order:
1. **Trim/crop it out.** This is the most faithful method. Most problems above sit at the edge of the frame.
2. **AI object removal on video.** In CapCut, use the AI remove/eraser on the clip: brush over the item and it is tracked through the clip. This works best on short clips (2 to 5 s) and on things that don't move (sticker, boxes, cable, stains). If your tool takes text prompts (for example Runway), paste the prompt below.
3. **If the AI result flickers:** take the cleanest frame as a still, clean it with Gemini using the same rules as the photo prompts, and give it a slow push-in in the editor (about 1.5 s).

After every AI edit, play it back at full size. If any cabinet, handle, shutter, tile or appliance moved, warped or changed colour, don't use it. Go back to cropping.

**BASE VIDEO PROMPT** (add the line for that clip)
```
Remove only the items described below from this video. Keep every cabinet, shutter, door, handle,
basin, tile, appliance, the person's hands and the camera movement exactly the same. Do not change
colours, add objects, or alter the shape of anything. Natural, photorealistic, no flicker.
```
| Clip | Line to add |
|---|---|
| K9 plate rack | `Remove the brown water stains and marks on the white wall tiles below the plate rack, the taped tap pipe on the wall, the steel water pot and the cup beside the sink. The tiles should look clean and continuous.` |
| K5 hob | `Remove the black power cable hanging down the wall tiles from the chimney.` |
| L2 TV wall | `Remove the set-top box, all wires and the white cable on the TV unit and the floor. The TV unit shelves should look empty and clean.` |
| L3 showcase | `Remove the black inverter box and the wires on the bottom shelf and floor.` |
| L4 navy wall | `Remove the hanging wire and the white paint patch on the navy wall, and the bag on the chair.` |
| B3 wardrobe | `Remove the cardboard boxes on top of the wardrobe and the clothes pile on the left. Keep the wardrobe top edge and wall clean.` |
| T1 / T2 vanity | `Remove the green printed protective sticker tape wrapped around the basin, so the basin is plain smooth beige.` |

## Technical notes for the editor
- **Rotation:** the DJI files are vertical with rotation metadata (1920×816 shown as 816×1920). Check they import upright.
- **Frame rate:** the DJI clips are 60 fps, so 0.5x slow motion stays smooth. The iPhone clips are 30 fps, so for slow motion use optical flow / "smooth slow-mo".
- **Colour match:** DJI 094 is the reference look (clean, slightly cool). Pull K11 (DJI 634) out of orange to match. Then apply the warm LIVED IN grade to everything at the end, the same as v2.
- **Kitchen order** in DJI 094 already follows a natural walk: shutter, pantry, wall units, hob, drawers. Keep that flow.

Once these are cleaned, the full video plan gets rewritten from the start around these exact clips.
