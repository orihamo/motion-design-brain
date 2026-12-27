# Rebuilding a reference film on a different song

One worked case. The reference is [video 33](https://www.instagram.com/reel/DhPbzqhhFd4/) from `product-films.md`, a 27.9s model-launch concept by [@itswylvo](https://www.instagram.com/itswylvo/) cut to an 86 BPM track. The remake keeps its story and rebuilds everything in code on a new track at 129 BPM, with a different hero object. It is a private study. A remake that copies the shots is a tracing exercise, so the point here is the translation: what stays, what the new song changes, and how the result gets checked.

The steps are in the order they were done. The mistakes are real and are listed in step 8.

A warning from this case: the client had asked for the same film on a new song, and this version changed the look and a motif. He rejected it. This walkthrough fits an "inspired by" brief. For a like-for-like remake, start with `reference-match.md`.

## 1. Tear the reference down first

Do this before any design work. For the reference, write down:

- Frame count, fps and length (837 frames, 30 fps, 27.9s).
- Every hard cut. The reference has two, at 4.53s and 16.03s. Everything else is a carry: something on screen in the old shot becomes the new shot.
- The carry in each transition. Name the object, for example "the selected symbol survives the cut" or "the square cover grows into the poster".
- How long each key word stays complete and sharp. A typed request needs about 800ms after the last character.
- The beat of the song under each event, and whether the sound sits on the beat or on the picture. In this reference the effects sit on picture events and the music carries the beat.

The result is a table of about a dozen rows: time, beat, what happens, what carries. That table is the script for the remake.

## 2. Map the tempo before choosing anything else

Divide the two tempos. 129 / 86 is exactly 1.5, so one reference beat is one and a half new beats and the whole film lands on 60 new beats. Round up to whole bars (64 beats, 16 bars, 29.77s) and spend the extra on the end card.

When the ratio is not clean, keep the reference's order and proportions and move each event to the nearest strong beat of the new song. Never stretch the song.

Pick the stretch of the song by its shape, not by its start. Listen for four things and line them up with the script:

| The film needs | Look for in the song |
|---|---|
| A hook in the first second | A clear first beat, no fade in |
| Calm under the typing | A thinner passage of 6 to 8 beats |
| A landing for the hero object | The beat coming back in full |
| A breath before the last act | A short drop of about 4 beats |

## 3. Put every cue in one beat table

One file holds every event as a beat number. Picture, pointer, typing and sound all read from it.

```js
export const BEAT = 60 / 129, FPS = 30;
export const T = { WORD: 1.4, PICK: 6, DROP: 12, TYPE1: 12.35, SEND1: 16,
  DECK: 20, LIFT: 23, SEAT: 28, TOUCH: 34, TYPE2: 40.3, SEND2: 44,
  FAN: 48, SWEEP: 52, ASTRA: 56, END: 64 };
export const beat = f => f / FPS / BEAT;
```

Moving an event is then one number, and the sound follows without a second edit. When a cue needs to change by a few frames, change the table, not the scene.

## 4. Translate the motifs

List each thing in the reference with the job it does, then choose a replacement that does the same job for the new song. Keep the job, change the thing.

| In the reference | Its job | In the remake |
|---|---|---|
| Butterfly on the poster | A living thing that opens, poses, and wipes the frame at the end | A folding hand fan: opens with a snap on a downbeat, changes pose each beat, sweeps across the lens as the wipe |
| The built 3D object | Proof that the request produced something with real parts | A turntable shown whole, exploded, then seated layer by layer |
| File chip and analysis card | Tie the dropped file to the result | Same card, with the new track's name and tempo |
| Record sleeve art | A square that can grow into the poster | An original sleeve design. No real cover art |
| Accent colour | Brand recall | Same family, with one warm part (the copper motor) as the only contrast |

If a replacement cannot do the job, pick another one. A prop that only looks good in a still will fail at the transition.

## 5. Draw the UI in code and place it in 3D

Screen recordings cannot be relit, pushed into or orbited. Draw each card per frame on a 2D canvas and put the canvas on a plane in the scene.

- Fix one scale for the whole film (here 120 canvas px to 1 scene unit) so every card can be placed in screen coordinates.
- The pointer is its own plane in front of the cards. Give it positions per beat and one curve between them.
- Flat scenes get a camera with a look-at point and a zoom per beat, plus a slow orbit. A push into a typed line is then a real camera move with real blur.
- Size type for the phone. The film is watched at about 400 px wide. Three large rows read; five small ones turn into stripes. If a card has more on it than the viewer can read in its time on screen, remove rows until it does.
- Keep the whole card in frame while its key line is being typed. Hold the finished line for a full beat before the pointer moves to send.

## 6. Build the hero object so it survives a close shot

The object gets the longest stretch of the film, so it gets the detail.

- Model holes as holes. A disc with a real bore reads as a part; a disc with a dark circle painted on reads as a sticker.
- Separate stacked layers by value. Two dark discs on top of each other read as one. A pale mat between platter and record makes three.
- In the exploded view, leave clear air between every layer and keep the whole stack inside the frame.
- Light the small parts less. A bright emissive motor floods into a blue blob at phone size.
- Add one contact detail at the moment of touch: a shadow under the tip that closes as it lands.
- Average several renders per frame across the shutter for motion blur and depth of field (20 for normal frames, up to 50 for the fastest move).

## 7. Take the sound from the same table

Every effect is placed from a beat in the table plus a small offset, so the mix is rebuilt by one command when the picture moves.

- Effects go on picture events: each typed character, each click, each landing, each camera move.
- Leave room for the two or three clicks that matter by ducking the music 2 to 3 dB for about 80ms.
- A swish starts before its move and peaks on it. A hit lands on its frame.
- Measure after mixing. Aim near -14 LUFS with a true peak under -1.5 dBTP.
- Print how loud each effect is against the song at its own moment. An effect 20 dB under the music is not in the film.

## 8. Check in four passes, and expect to be wrong

1. A check sheet: a dozen frames at chosen beats, rendered at low quality in a few seconds. Use it after every edit.
2. A full render, then contact sheets of the whole film at 6 frames a second. Look at every sheet.
3. Single frames around each transition and each fast move.
4. A separate critic who has not seen the work, given the reference, the film and the brief, asked for a score, a verdict and an ordered fix list with frame numbers.

What went wrong in this build, and how it was found:

| Symptom | Cause | Fix |
|---|---|---|
| Exported film had no sound | The mux used `-shortest` with a raw H.264 stream, which has no reliable length, so the audio was dropped | Remove the flag. After every export, read the streams back and fail if there is no audio |
| A new material on the platter never showed | A leftover cap mesh sat a hair above it | Remove dead geometry before judging a material |
| A vertical spike at the needle | The spindle stood exactly behind the tip from the macro camera | Move the camera a few degrees. Check close shots for objects lined up behind the subject |
| The fan lost its left side for a second | The prop crossed the poster plane as the poster turned | Stand the prop in front of the sheet and make it follow the sheet's rotation |
| The typed request could not be read | The line was complete for about three frames before the camera moved | Finish typing a beat earlier and hold |
| Two labels on top of each other | One cross-fade used a single alpha for both | Fade the old label out before the new one comes in |
| A black wedge in a ring of light | An arc was drawn short of a full turn and left open | Close the path |
| Half the frame empty for a second | A card was placed high to leave room for an element that arrived later | Centre the card with the camera and move when the second element arrives |

The first critic scored the cut 5.5 out of 10 and held it. Almost nothing on the list was about technique. It was staging: what the viewer can read, for how long, and whether the next thing is already hidden by something else.

## 9. Before it goes out

- Both the master and the compressed copy have a sound stream of the full length.
- Frame count matches the beat table.
- Every key word is complete and sharp for at least 800ms.
- No more than three flashes in any second, and none fills the frame.
- Watch the compressed copy once at 400 px wide with the sound on.
- Say what was not checked. A build that renders without a listener has measured levels and cue times, not a heard mix.
