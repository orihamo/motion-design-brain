# Matching a reference film: biggest detail to smallest

Use this when the brief is "remake this film" or "make it look like this". It comes from a real failure: a remake that kept the reference's story and timing, changed its whole look, scored well with a craft critic, and was rejected by the client as "not even close to the film style".

First complete [Full review](full-review.md). The evidence gate there governs the rest of this file.

## Settle the goal first

Two different jobs share the word "remake":

- **Same film, one thing changed** (a new song, a new product name). Likeness to the reference is the only score. Do not swap motifs, palette or materials.
- **Inspired by.** The story and rhythm carry over and the look is new. See `remake-walkthrough.md`.

If the brief does not say which, ask once. Write the answer at the top of the brief, with the one thing that is allowed to change.

## Work from the biggest level down

Finish a level and check it against the reference before starting the next. Detail built on a wrong shot is wasted.

| Level | Pin down | How |
|---|---|---|
| 1. Structure | Length, sections, every cut, every shot inside each section | Use all available frame times and full playback. Make a row per shot and mark every internal change. Sheets are an index. |
| 2. Each shot | Framing, camera angle, camera move, what moves and when it stops | Sizes in percent of frame. Start and end time of each move. |
| 3. Transitions | The mechanism that turns one scene into the next | Step through frame by frame and name it in one sentence. |
| 4. Look | Background, palette, light, material, contrast, glow | Sample colours from the frames, write hex values per scene. |
| 5. Objects | Parts, proportions, drawing style | Ratios between parts, measured. |
| 6. Screens and type | Every text, its size on screen, weight, position, what shows in each state | Pixels on the reference frame. |
| 7. Motion detail | Easing, overshoot, blur, stagger, how words appear, how particles behave | Step all source frames around onset, peak, reversal, handoff and rest. |
| 8. Sound | Which events carry a hit, which ride the music | Mark hits in the shot table. |

## Rules

1. Write the shot table before building. A reference shot with no row will be missing from the remake.
2. Account for every interval. The close-up near 15.5 s was visible on an earlier sheet yet never made it into the plan. Explicitly check unflagged intervals. Thirty stills over 28 seconds missed a whole close-up. For indexing, use at least five frames per second across the film, ten through fast passages and two or more samples per half-second shot. Check the full sequence even when the index looks complete.
3. Block out first: every shot in plain shapes with the right framing and timing, compared to the reference contact sheet. Colour and detail come after.
4. Compare side by side every round: reference left, remake right. Anchor the pairs on the cuts of each section and spread them evenly inside it. A guessed time map makes right shots look wrong.
5. Look at pairs full size. Thumbnails hide colour and proportion errors.
6. Brief the critic on likeness: "list every way the right frame differs from the left, biggest first". A craft score answers a different question.
7. Measure. Sizes in percent of frame, colours as sampled values, curves as radii.
8. Before delivery, list what still differs. A level 1 to 3 item on that list means the film is not ready.

## What a thin teardown misses

From the case above, in the order of size:

- A whole shot: a half-second close-up between two sampled stills.
- Shot order inside a section: the same shots, close and far swapped.
- A transition mechanism: dust gathering into a picture where the reference opens a glowing ring and burns the picture in.
- Material and palette: pale ink where the reference is dark cobalt on bright silver.
- Proportion: a record 12 percent too small for its platter changed the whole top view.
- Type: one row of a composer hidden in a state where the reference always shows it.

## What still slipped through after the side-by-side

The remake then matched on a sheet of 48 paired stills. A second model, briefed only to list differences, still found 25. Almost all of them live between the stills:

- A camera that circles an object in one move, where the remake held an angle and then jumped to the next.
- A camera that stays on an object through an impact, where the remake cut wide one frame before it.
- A pause of 1.4 seconds before typing, where the reference waits 0.1. Every frame of the pause looked right.
- An object that left the frame for a quarter of a second while its parts lifted.
- A card that turned edge-on, where the reference keeps its face to the camera, stretches it and wipes the picture off.
- Title rows that changed colour on every beat, where the reference does one cycle and then holds.
- Sizes judged by eye and wrong by 5 to 20 percent: a poster, a panel, an end title.

## Rules added after that review

9. Review motion from consecutive frames. A ten-frame-per-second comparison can locate a move. Step through every source frame of the move on both sides, including the last still frame before it and the first stable frames after it. Play the interval at normal speed as well.
10. Read the time map for holds. List the cut times of both films side by side. A stretch where your clock runs slower than the reference is a hold that no single frame will show.
11. Use a second reviewer who only lists differences. Give it both films and the level table and ask for every difference with times, sizes in percent of frame and sampled colours, ranked by level. No score, no praise. The builder checks what he just changed; the reviewer finds what he never noticed.
12. Measure sizes in a unit that travels with the object, for example body lengths of a flying thing or record widths of a deck part. Pixels stop being true the moment the camera changes.
13. When the new song or the new content forces a different length, decide where the extra time goes before building: into moving shots or the end hold, never into a pause between two actions.
14. Keep one clock for picture and sound. An event moved in one and not in the other is a bug.
15. Keep a step log: what was compared, what it showed, what was changed, what it teaches. The next project starts from that log.

## Two traps in the tools

- State that leaks between frames. A value set in only one branch keeps its last value when frames are rendered out of order, so a test frame shows something the film never will, or the other way round. Set every value on every frame.
- A stale file. A render that fails late can leave the previous film on disk under the same name. Read the last line of the render and the file time before looking at a single frame.

## What a second outside review added

The remake went to a second reviewer after the first list was worked through. It came back as 4 fixed, 13 partly, 7 not fixed and 1 worse.

16. A fix that moves the camera changes the size of every effect in the shot. The one item that got worse was a breakup effect whose grain was fine in the wide shot and 40 to 80 pixels wide in the new close-up. After a camera fix, look again at every effect in that shot.
17. Ask each reviewer to say first how it looked and whether it heard anything: native video or decoded frames, at what rate, with or without the soundtrack. That line tells you what the review can have caught.
18. Measure the holds as well as the cuts. The remake was 1.87 s longer than the reference, and one hold on a finished line of text was half of that (1.37 s against 0.48 s). Nothing looked wrong in any single frame.
19. If the remake has to be shortened late, keep the story clock and add one mapping from story time to film time. Moving sixty beat numbers by hand is sixty chances to miss one.
20. Look at the frame before a cut before adding a transition on top of it. A white fade over a cut that came out of an all-blue frame was a whole-frame flash, and it was removed.

## Review the moments the viewer remembers

21. A six-frame impact can look like a cut on a contact sheet. Agree on a short list of signature moments and their order with the viewer. For each one, write a sentence explaining how it happens. Track position, scale and rotation on every frame from approach to rest. Mark folds, occlusions and changes of direction. Compare the two strips, then watch the move at speed. If playback is unavailable, record that gap.
22. Before each render, revisit the whole difference list in the agreed order. Mark every item done, not done or cannot do. Attach evidence for a fix and a reason for anything open. Carry unresolved items into the next round. Finish one moment at a time and recheck both joins. A long list of small fixes can still leave the main action missing.
23. Give the viewer a private side-by-side video early, with the reference on the left and the current version on the right. Show both on the same clock at normal speed, then replay each numbered moment slowly with source times and frame numbers. Label which audio is playing. Use a separate cut-aligned view for diagnosis so the original timing errors remain visible. Ask what to change or reorder before the next build.

## Sound is part of the match

The picture can be two frames accurate and the film still sounds wrong. In this case every cue was within about two frames, and both the client and the reviewer rejected the sound: synthesized pops, noise sweeps and chimes where the reference has mechanical clacks, textured keys, metal impacts and a tearing crackle.

- List the reference's sounds by kind and material (key, click, metal, cloth, air, sub) before choosing any. Timing is the easy half.
- Use recordings for anything a real object would make. Free sets with a clear licence exist (for example SoundKit, CC0). Write the licence next to the files.
- Place a recording by its loudest moment, not by its start. Some files have their loud part 100 ms in, which is three frames late.
- Match each recording's loudness to the cue it replaces, then cap its peaks. Recordings are spikier than tones. Matched on loudness alone, the effects in this film peaked 6 dB over full scale.
- A sub hit is silent on a phone speaker. Layer a thump with mid content on it.
- One keyboard for all keys, with small pitch changes, and a space bar for spaces.
- Measure each file before use: length, where the loud part sits, how bright it is. A name and a description are not enough for a builder who cannot listen.
- Say plainly who has heard the mix. If nobody has, the person who asked is the first listener and should be told.

## Why a "full review" was not enough

Asked by the client after the rejected version. The honest list:

1. The review was of the reference alone, and then of the remake's craft. Neither puts one frame next to the other.
2. The reference was sampled about once a second. Shorter shots and all motion between samples did not exist at that rate.
3. The build went from a description in words. "Silver deck, blue ink" fits both films. Only a measurement separates them.
4. After a fix, the builder looks for the thing he fixed.
5. The builder in this review saw stills and had no audio. Record what each reviewer could play and hear. Get a listening pass on each changed mix, including quiet passages and tails, before sending it to the viewer. Keep unverified listening or playback on the open list.

Before any of this, run the interview in the `motion-brief` skill. Most of these failures start as a question nobody asked.
