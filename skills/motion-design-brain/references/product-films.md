# Short product films

Study [@itswylvo](https://www.instagram.com/itswylvo/) for launch films built around one product action. See `videos.md` for credits. These are concepts and spec ads. A control on screen does not establish that the feature ships or that the artist used that tool.

## Time a demo from the result back

[Video 33](https://www.instagram.com/reel/DhPbzqhhFd4/) is a 27.9s musician concept. The creator marks nine beats below the picture. Approximate boundaries from the active labels, sampled every 100ms:

| Time (s) | Beat | What to look for |
|---|---|---|
| 0-1.7 | Hook | A light on a curved horizon draws the eye to the name. |
| 1.7-4.5 | Feature | Pointer lands, check appears, slider changes color. The selected symbol survives the cut. |
| 4.5-7.7 | Prompt | The drop target lights before the sleeve lands. The attachment shrinks into place before the request is typed. |
| 7.7-9.7 | Analysis | The sleeve stays visible while a waveform draws and the playhead advances. |
| 9.7-16.4 | Product demo | The disc fills the frame. A wide view separates the parts, a close view shows the spindle, then the layers seat and the arm moves. |
| 16.4-18.9 | Follow-up | The same cover, track and running time tie playback to the second request. |
| 18.9-22.0 | Variation | The square cover grows into a tall poster. Type and wings move inside the frame. |
| 22.0-23.9 | Payoff | The wings cross the poster edge and uncover the opening curve. |
| 23.9-27.9 | Brand recall | The name returns above and below the horizon. Movement settles before the cut. |

Give the result the longest uninterrupted stretch here (about 6.7s). Cut setup first if the film runs long. The track and effects carry the rhythm without spoken instruction. The visible paths, bounds and chapter strip explain the edit. Leave them out of the finished film unless the edit itself is the subject.

## Animate a drop without losing the pointer

In #33 the target lights around 5.1s. The sleeve crosses the field on an arc, the file label appears around 5.6s and typing starts around 5.7s. The first request is readable by about 6.9s. The pointer reaches send around 7.7s. That leaves roughly 800ms to read while the pointer moves.

Suggested implementation for a filmed demo:

1. Record the offset from the pointer tip to the item's top left at pickup. Drive both from one path until release. A second delayed tween makes the item slip.
2. For a 500ms crossing, try a quadratic curve. With start A, end B and a control point C 40px below their midpoint, sample `(1-t)^2 A + 2(1-t)t C + t^2 B` per axis as t runs from 0 to 1. The midpoint bows 20px below the straight line.
3. On entry, highlight the drop zone. On release, detach the item and settle it into the file slot. Let the pointer leave while the label resolves. Keep the pointer clear of the text until the next click.
4. Keep the fixed grip for real drags. On an approach, compute the target after the camera transform and give the pointer its own path. In [40](https://www.instagram.com/reel/DhKmjcThaGS/) the target slides left while the arrow moves right.
5. Check pickup, midpoint and release for a constant grip. In live UI follow the actual pointer and animate only the snap after release.

## Pick the proof the feature needs

- **Recovery** ([34](https://www.instagram.com/reel/DhaHDgWBCXb/)). A running horse becomes the Run action. Processing fails partway through. The backup completes the same shot. Match the crop and direction across the failure. Pair the status code with words and a symbol. The quietest interior stretch of the mix starts at 10.9s, about 4.7s after the failure, while the backup label contracts. No separate stem confirms a full stop, so do not cut the music on the error by default.
- **Localization** ([35](https://www.instagram.com/reel/DhXOwiFhttZ/)). Start tight on a button widening for German. Its face grows about 47% in 267ms. The +63% drawn on screen may use another baseline, so take geometry from measured bounds. Pull back for the Arabic layout switch. Finish on two uses of the same word, one on an action and one on a discount. Show both translations together so the viewer can check the distinction.
- **Retrieval** ([36](https://www.instagram.com/reel/DhUjpyWurWR/)). The rocket appears for three consecutive frames at 24fps (125ms) in the opening montage. A magnifier picks it out of a grid. A spoken search brings it back full size for the countdown. Reserve a glimpse this short for a clue. Always replay the answer.
- **Detection** ([37](https://www.instagram.com/reel/DhYVVAOhRrj/)). Ask the viewer to guess. The fox jumps and lands while the snow gives way to grass, which shows which layer changed. Hold the crop and keep the foreground moving, because a frozen shot loses the proof. The mix falls to about 40 dB below its peak at 20.7s, before the first complete verdict. Use the ad's reveal structure only with evidence for your own claims.
- **Voice assistant** ([38](https://www.instagram.com/reel/DhbMTUmh63t/)). Give each guest one plate. The count advances in twos as plates land in pairs, one step every 3 frames at 24fps. Schedule the group and derive the number from its size. Send the invitation on approval, then pull back to show a longer table. A prop can stand in for a UI counter if every unit maps to one object.
- **Parody** ([39](https://www.instagram.com/reel/DhV8fFzhoVE/)). Repeat one small request with an outsized consequence. Start on one calendar event, then widen to a year with every Monday missing. A final dark-mode request turns out the lights. The product and scores are fictional.
- **Link to result** ([40](https://www.instagram.com/reel/DhKmjcThaGS/)). Shorten the address, then carry its QR code through a ticket, a record sleeve and a poster. A sales dashboard follows, and its graph line bends into the tunnel that opens on the concert.
- **Recognition** ([41](https://www.instagram.com/reel/DhNAEwFBMjN/)). Keep one circle through the question, the touch target and the record. Settle the chosen cover over about 0.8s, then add the byline and controls.
- **Making** ([42](https://www.instagram.com/reel/DhSAfUkRc-d/)). Draw the artwork once and reuse it on the screen, in the thread, on the folded garment and on the model. Match its scale and position at each change.

## Timing across nine films

Frame-level measurements of videos 34-42. Video 33 was not part of this set. Six of the nine have a creator chapter strip (34-36 and 40-42), so the chapter, hook and closing rows come from those six. These are descriptions of a small selected sample.

| Unit | Measured | Use |
|---|---|---|
| Shot group | Median 1.9s, middle half 1.4-2.6s | Set the shot budget first and place inserts inside it. |
| Chapter | 48 labels, median 2.95s, middle half about 2.3-3.6s | Allow several moves per chapter. |
| Hook | 1.9-3.5s, median 2.35s | End on the first identifiable action or problem. |
| Insert train | 2-7 frames, 83-233ms | Keep the shortest for clear silhouettes or a clue that returns. |
| Completed phrase or state | About 0.6s median in 15 short windows, 0.17-0.8s | Leave more time for real reading. |
| Pointer leg | 12 segments, median 400ms, 200-1000ms | Adjust for distance and camera movement. |
| Filmed press and recovery | 6 frames at 30fps, 200ms in 34 and 40 | Keep the larger morph on another track. |
| Wipe or control growth | 267ms for the German button, 333ms for the right-to-left edge and the Dub fill | Put a crisp replacement near peak speed. |
| Object transfer | 667ms card shrink, 800ms sleeve placement, 833ms iris growth | Budget about 0.7-0.85s when the eye follows one form. |
| Stagger | 125ms per pair in 38, 200ms for context controls in 35, 400-467ms for portraits and metadata in 41-42 | Choose by unit of meaning. |
| Type-on | About 10 characters per second in 40, 11.5 with a pause in 36, 25-31 for commands in 39 | Do not average them into one speed. |
| Closing chapter | 2.1-3.9s, median 3.1s | Includes the transformation and the small print. |
| Readable name to end | About 1.6s median across all nine, 1.1-2.6s | Check the last frame separately. |

Of 165 named picture landmarks, 103 have an audio attack within 40ms, with a median gap of 26ms. Of the 163 that fall inside a usable beat run, 54 are within 40ms of a beat, with a median gap of 81ms. Attacks are more numerous than beats, so this does not prove intent. Use beats for phrases and the nearest attack for a single contact. In 36 the rocket insert leads its beat by 138ms and its attack by 10ms. Snapping it to the beat would change the opening.

### Fourteen recurring choices

1. Open on an action before explaining the interface. 34 fits an eye, a car, a horse and a press into 1.9s.
2. Keep one shape from the outgoing frame. In 36 the highlight behind a word becomes the window for the next picture.
3. Change a component's job by scaling it. The button in 40 grows to full width in 333ms.
4. Let the pointer brake for most of its leg. One leg in 40 covers 61 of 77 horizontal pixels in the first 133ms of 333ms.
5. Give a filmed click its own geometry. The face narrows 8.5% in 40 and 15% in 34. Live controls keep the smaller press in `SKILL.md`.
6. Move the target and the pointer on separate paths when the view changes.
7. Delay supporting information until the anchor is found. In 41 the byline follows the title by about 400ms and the transport follows 467ms later.
8. Vary the rate inside one sentence. The query in 36 pauses for about 0.6s after its subject.
9. Run numerals and visible sets on one clock. 39 removes 52 calendar days as their columns vanish. 38 adds two seats every 125ms.
10. Change how a subject is drawn before cutting to a new one. 34 takes one horse through silhouette, stipple and sunset. Match its phase as well as its position.
11. Move into the material where the product works. 42 pushes through embroidery to single threads.
12. Break regular timing on purpose. Insert gaps near the end of 36 shorten from 9 to 8, 6, 5, 4 and 3 frames at 24fps.
13. Save a punctuation mark or small shape for the exit. 34 gathers four squares into its mark.
14. Finish the name before the small print. The footer trails by about 400ms in 38 and 40, and by more than a second in 36.

## Build and check a cut

Suggested exercise: show a photo crop tool in 12s. Use an original photo with a clear landmark.

1. 0-2s: show the wide photo and select a portrait crop. Mark the landmark's center in both frames.
2. 2-5s: dim only the discarded area. Move the crop edges while the landmark stays still. Put the click on release.
3. 5-9s: expand the crop into the final preview. Carry the same landmark into a second aspect ratio. Keep the two results side by side for comparison.
4. 9-12s: use the crop corners to frame the product name. Stop the corners before the final hold.

For a cut at 5s in a 30fps render, compare frames 149 and 150 (zero-based). If the landmark jumps, align the incoming crop to the outgoing center before moving it. Review at 1x without audio, then listen with the picture. If the viewer needs the voice to tell which pixels were kept, simplify the mask before adding effects.
