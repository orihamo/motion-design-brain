# Short-form sales edits

Study [@edita.visuals](https://www.instagram.com/edita.visuals/) for vertical edits that sell an offer while a demo runs inside them. This file condenses a frame-level teardown of 15 reels, R01 to R15, listed as videos 43-57 in `videos.md` (R01 is 43, R15 is 57). Three are pinned posts from November and December 2026 (R01-R03). The other twelve were posted on 24-26 December 2026.

All 15 are 1080 x 1920. Pixel values below use a 270 x 480 inspection raster. Multiply by four for the full frame. Colors, spans and times describe the exported picture. The software, the keyframes and the amount of manual work are unknown.

Start with R04 for command to result, R09 for type and diagrams, R11 for a numbered reel, R13 for raw against processed footage and R15 for montage pacing.

## What the page does

- **The sales message stays outside the demo.** A claim, a count or a keyword prompt holds in the output frame while the example changes underneath it. R04 opens on an attached clip instead and shows its request late.
- **The demo gets a bounded stage.** A monitor, phone or split panel holds it: about 110 x 171 in R01, 119 x 211 in R11.
- **Timelines are nested.** The output frame, the demo plane and the overlays move on separate clocks. In R09 the player grows about 47% under a plaque that does not move.
- **Progress steps while the footage keeps moving.** The badge in R05 and R11 jumps from slot to slot. The clip beside it never waits.
- **The subject hides and reveals graphics.** R04 puts a glowing title behind the presenter. R12 routes a ribbon behind and then in front.
- **The offer has its own ending.** R04-R15 share a three-second card. R01-R03 end on the work.

R01 and R10 are the closest pair. They share seven change frames and the same 8.1s body, with a different grade, copy and opening sound, and R10 adds the closing card. That shows a reused template. The pins have far more likes and comments than the newer posts, but age, placement, audience and distribution are uncontrolled. The difference proves nothing about the edits.

## Working defaults

| Part | Observed | Start with |
|---|---|---|
| Hook | Empty stages fill at 0.233s (R07), 0.467s (R15) and 0.600s (R06). First large change at 1.133s (R03), 1.567s (R08), 2.067s (R01) | Wrapper on frame 0, payoff by 0.6s, new composition around 1.5-2.2s |
| Caption block | 1.0-2.2s in R07, 0.4-2.6s in R13, 0.1-2.0s in R11 | 1.2-2.2s for 1-4 words, 0.2-0.5s per incoming word |
| Punch or reveal | +7% in R03, +47% over 1.67s in R09, +65% in 1.55s in R08 | 1.07x for a speech accent, 1.47-1.65x for a display reveal |
| Overlay entrance | 133ms in R04 and R11, 400ms in R02, 500ms in R05 | 130-200ms for a small update, 400-500ms for an object that stays |
| Exit | 167ms defocus in R01, 200ms wipe in R11, 267ms iris in R14. Many resets are cuts | 0ms for a reset, 165-270ms to cover a replacement |
| Stagger | 33-100ms for widgets in R04, 200-267ms for large words in R07, 1.1-1.3s for ideas in R09 | 60ms inside one card, 200ms for words, one spoken clause per idea |
| List step | 20 steps in R05 and R11, 0.50-2.40s, median 1.80s | Ten unequal slots, then a 3.3s recap |
| Shot rhythm | 128 changes in 282.8s, pooled mean segment 1.98s | About 2s between major picture changes, with the wrapper continuous |
| Impact sound | Within about 35ms of the arrow, sphere and room changes in R01 and R10 | Hard contact within 35ms. A sweep can come later |

## Captions

Keep three times for every emphasised word: first pixel, readable, removal. In R03 the letters of one word begin 127ms before the spoken word and finish 7ms after its estimated start. In R05 they begin 87ms early and finish 47ms after. Speech estimates carry roughly 0.1-0.2s of uncertainty, so check the result by ear.

Raise the holder before the word. In R13 a dark disk rises 335ms before its qualifier is heard. Tiny labels inside the demo can act as texture. Test anything the viewer must read at 270 x 480.

## The three-second close

Let T be the end of the body, 3.000s before the end of the file.

1. Keep the last picture as a blurred plate and tint it wine red. The tint reads by about T + 0.1-0.17s. One sample is #36090F.
2. Center five rows with no panel border: logo, two white lines, a mixed red and white line, a larger red link instruction. White is near #FDF8F7, the red near #E0131A.
3. Raise the rows 8-13 px with ease-out over 200-233ms. They reach 55% of final contrast at T + 350-375, 400-433, 458-483, 533-567 and 567-600ms.
4. Start one original short sweep at T + 420ms. In 11 of the 12 files it peaks at +680ms, and the mix is nearly silent after about +1050ms.
5. Hold the finished message for about 2.2s, then stop.

Reserve this only for a second, separate offer. Otherwise end on the work.

## Effect recipes

The numbers are measured on the export unless a line says "try". Keep the call to action on a layer above all of them.

1. **Perspective stage** (R01-R03, R05-R10, R12, R14-R15). Pin the preview to four corners of a monitor, about x94-204, y143-314 in R01. Put timeline strips and reflected light on the same camera. Clip overflow before warping.
2. **Empty to populated** (R04, R06, R07, R15). Show an idle editor, then snap timeline, curves and preview on together at 233-600ms. Keep a foreground hand above the screen plane.
3. **Title weight handoff** (R01, R07, R10, R11, R13, R15). Measure the last word at its final weight and reserve that width. R11 spreads from 27 to 60 px in 133ms, then drifts down about 7 px over 670ms. The heavy line in R01 starts about 300ms after the first small word.
4. **Matte pulse or scan** (R01, R03, R10, R14). R03 flashes a white silhouette 2 frames on, 2 off, three times at 60fps. R01 runs one soft mask downward over about 400ms. Prefer the single sweep where flashing is a concern.
5. **Orbit stroke to arrow** (R01, R10). A bright dash leaves the top pill at 1.33s and curves down the left side. Defocus the plate for 5 frames at 30fps and swap at 2.067s. Carry the path direction into an arrow that turns clockwise.
6. **Glass panes and widgets** (R02, R04, R13). Try a 3-6 px background blur, a neutral fill, a 1 px light edge and a 4-8 px shadow. Space widgets 33-100ms apart. A pane in R02 drops 109 px in 700ms. Keep type out of the blur.
7. **Tile overshoot** (R02, R04). Part a line at its glyph bounds and grow a tile through heights 9, 24, 33 and 25 px in 400ms, a 32% overshoot. Bring the pointer to the rim as it settles. This is a marketing accent. Do not copy it into a live control.
8. **Device wipe** (R02). Fly four angled phones in from the edges at 5.2s and send them out near 6.9s. Rotate the bottom one into the foreground over 0.5s and let it cover the next board. Start the counter behind it at 7.9s.
9. **Progress bar and dial** (R02, R04, R09). Animate the digits and the bar edge on separate curves. R02 moves the edge 142 px in 1.2s, fast out. R09 adds about one count every 4 frames at 60fps while the dial rises 28 px. Reserve the digit width.
10. **Particle reveal and promotion** (R04). Threshold the new clip through an orange noise field in a fixed box over 34 frames at 60fps. The stipple peaks after 26. Then widen the preview through 160, 166, 208, 260 and 270 px in 8 frames. Reuse the same move for each result.
11. **Type behind the subject** (R01, R04, R06-R08, R10-R11, R13). Stack an uncut plate, the type, then a tracked subject matte, with separate labels in front. Darken only the background. Avoid covering the letters that identify the word.
12. **Orbiting cards** (R01, R03-R05, R10-R11). Split the cards into a rear pass and a front pass around the subject. R01 fills labels around a core from 4.8 to 6.0s. R11 ends its card section on a 3 x 2 mosaic at 11.2s.
13. **Ten-slot index** (R05, R11). Fix ten numbered rows, about 22 px apart in R11. Color the current badge, dim finished labels and show only numbers for the rest. Drive the steps from a table of frames. Animate the demo separately.
14. **Tracker marks, cursors and wipe dot** (R05, R06, R11, R14). Put corner marks around a cutout once it settles, 0.5s in R05. R06 flashes cursor tags at 33ms intervals. R11 ties a dot to a wipe edge that crosses 113 px in 200ms and lights the next badge 33ms later.
15. **Paper collage** (R05, R08, R11, R14-R15). Separate the shadow, cutout, torn lower mask, corner marks and type. R05 raises the cutout 60 px in 400ms out of a blur. R14 moves its board vertically in 167ms. A photo can fill the letters of one word.
16. **Numbered diagram and checklist** (R03, R04, R09). Draw the icon, then its bent leader, then the label, one cell per spoken item. R09 grows a cell from 7 to 24 px and settles at 21 in 400ms. R04 completes a row every 300ms, changing color, count and check together.
17. **Split frame and graph** (R04, R05, R13). Run both views from one source clock. In R13 the raw view stays wide while the processed crop pulls back from 1.00x to 0.54x in 24 frames at 24fps. This sells a transformation. It cannot isolate a grade, because the crop changes too.
18. **Pocket video, ribbon and ticker** (R03, R12). Shrink a clipped copy of the footage from 219 to 138 px in 500ms. Send a thick curve behind the subject, then in front with type on its path. Grow a strip from 20 to 219 px in 467ms, scroll the sentence through it and close it to the last word.
19. **Second pass** (R05, R06, R11, R15). Recap with two rows of three live clips around the prompt for 3.3s. R06 flips before and after every 16-18 frames at 60fps near its end. R15 previews its boards in 112 frames at 30fps, then replays them over about 13.1s.
20. **Flash, smear and aperture** (R01, R04, R06, R10-R14). Choose one cover per edit. For a whiteout, raise exposure for 2 frames and release for 4 at 30fps (R11). Swap at the frame with the least edge detail or the most light. The irregular hole in R12 opens over 0.5s, the iris in R14 over 267ms.
21. **Sliding tasks and chips** (R07, R09, R14). Set each item at its final text width. In R14 the existing card lifts 17 px over 933ms before the next row settles. R09 brings in six chips from the sides over about 7s, alternating fill and outline.
22. **Offer card** (R04-R15). Use the three-second close above as a separate reusable sequence.

## Nest the timing

Try three parents in the composition, each with its own keys:

1. **Output frame.** Claim, guide prompt, call to action. These stay in delivery coordinates.
2. **Demo plane.** The monitor or panel transform, with the clip, crop and cuts inside it.
3. **Overlay track.** Badges, captions, cursor and sound cues, each on its own frames.

Check each one alone, then the whole 9:16 frame at phone size. For a depth effect, render background graphics, subject and front details as three passes.

## What did not hold

- **Cuts do not follow the beat grid.** Only 38 of 128 changes fall within 50ms of a tracked beat. The median gap is 111.5ms to a beat and 61.5ms to an audio attack. Some reels are speech or designed sound with no steady pulse, so treat the grid as advisory. Log both gaps per change and mark a grid you do not trust.
- **Full-frame scene detection misses the edit.** At the same threshold it catches 30 of 128 changes. Measured inside the action region it catches 102. All seven changes in R01 pass inside the player and none pass across the frame. Test each region, and still review by eye.
- **None of the reels has a frame-matched loop.** The twelve newer ones end on the red card and the pins do not return to their first picture. A one-way finish is fine if it is deliberate. Compare the last and first frames and decide.
- **There is no common length.** Bodies run from 8.1 to 33.3s, and mean segments from 0.58 to 6.66s.
- **Caption offsets vary.** In R14 three stills land 117ms early, 293ms early and 60ms late against their spoken nouns. Set each cue on its own.

## Exercise

Suggested: build a 12s vertical edit from one original clip. Fix a claim and a prompt in the output frame. Inside a 110 x 171 stage, show the raw clip, one replacement hidden at peak brightness and one 1.47x reveal. Log three times per emphasised word and two audio gaps per change. Then mute it and check that the claim and the change both read at 270 x 480.
