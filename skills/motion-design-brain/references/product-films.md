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
4. Check pickup, midpoint and release for a constant grip. In live UI follow the actual pointer and animate only the snap after release.

## Pick the proof the feature needs

- **Recovery** ([34](https://www.instagram.com/reel/DhaHDgWBCXb/)). A running horse becomes the Run action. Processing fails partway through. The backup completes the same shot. Match the crop and direction across the failure. Pair the status code with words and a symbol. Let the sound drop before recovery.
- **Localization** ([35](https://www.instagram.com/reel/DhXOwiFhttZ/)). Start tight on a button widening for German. Pull back for the Arabic layout switch. Finish on two uses of the same word, one on an action and one on a discount. Show both translations together so the viewer can check the distinction.
- **Retrieval** ([36](https://www.instagram.com/reel/DhUjpyWurWR/)). The rocket appears for three consecutive frames at 24fps (125ms) in the opening montage. A magnifier picks it out of a grid. A spoken search brings it back full size for the countdown. Reserve a glimpse this short for a clue. Always replay the answer.
- **Detection** ([37](https://www.instagram.com/reel/DhYVVAOhRrj/)). Ask the viewer to guess. Keep the fox in place as the snow clears to show which layer changed. Drop the backing track for the answer. Use the ad's reveal structure only with evidence for your own claims.
- **Voice assistant** ([38](https://www.instagram.com/reel/DhbMTUmh63t/)). Give each guest one plate. Time the count to plates landing, send the invitation on approval, then pull back to show a longer table. A prop can stand in for a UI counter if every unit maps to one object.
- **Parody** ([39](https://www.instagram.com/reel/DhV8fFzhoVE/)). Repeat one small request with an outsized consequence. Start on one calendar event, then widen to a year with every Monday missing. A final dark-mode request turns out the lights. The product and scores are fictional.

## Build and check a cut

Suggested exercise: show a photo crop tool in 12s. Use an original photo with a clear landmark.

1. 0-2s: show the wide photo and select a portrait crop. Mark the landmark's center in both frames.
2. 2-5s: dim only the discarded area. Move the crop edges while the landmark stays still. Put the click on release.
3. 5-9s: expand the crop into the final preview. Carry the same landmark into a second aspect ratio. Keep the two results side by side for comparison.
4. 9-12s: use the crop corners to frame the product name. Stop the corners before the final hold.

For a cut at 5s in a 30fps render, compare frames 149 and 150 (zero-based). If the landmark jumps, align the incoming crop to the outgoing center before moving it. Review at 1x without audio, then listen with the picture. If the viewer needs the voice to tell which pixels were kept, simplify the mask before adding effects.
