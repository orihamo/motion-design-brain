# Full review before a close match

## Name the evidence

Record the goal, allowed differences, rights, source version, dimensions, display rate or variable frame rate, picture start and end, audio tracks and end, and the exact means of access. Mark the evidence as local decode, continuous player review, excerpts, stills or caption only. A player can skip updates even when the clock reaches the end. Never report a player pass as every source frame. A timestamp from a proxy stays approximate. Do not fetch private endpoints, send material to external services, or infer a creator's software from a look.

For playback only, watch from the first shown frame, listen through the final tail, and log what was actually visible. Replay a stalled part and note gaps, jumps, loops, unverified speech or inaccessible tracks. Do not stretch a partial analysis into a match claim. A collection may contain duplicates, carousels or remixes. Keep source order and cite each one. Read all cards, including closing and animated cards.

## On a local video

Use Python 3.11+ and installed FFmpeg and FFprobe on PATH. Work from a copy of scripts/film_ledger.py in a writable review folder. The script creates a **new label beside itself**. No package installation, download or rendering is required.

```powershell
$python = uv python find 3.12 --no-python-downloads
& $python -B .\film_ledger.py 'D:\Review\clip.mp4' pass01
& $python -B .\film_ledger.py --check pass01
```

Replace the example path with an approved local file. If uv is absent use the installed Python executable. Read review.md and summary.json. Verify the file identity, number and timing of streams. frames.csv lists every decoded picture with source timestamps, motion and scene measures. audio.csv lists approximately 20 ms blocks of level, timing and candidate rises. Warnings need inspection even for deliberately silent clips. Never equate a peak with a particular sound or a large image delta with a cut.

Open watch.csv. The three editable fields are seen, heard and match_or_action. Preserve the other fields. Frame indices start at zero, include the last frame of a row, and end times are exclusive. Each row covers about half a second or less at common rates. Look across the complete timeline with sound, replay muted for visual dependencies, then listen without relying on captions. Check quiet and both tails. Log any time after the last picture in the last row. State if the source has no audio. Add a separate event list for changes within a row. Use source time, not frame number divided by guessed fps.

Run --check again. Exit 2 means warnings or open rows. Exit 1 means invalid evidence or an execution error. Zero only verifies the text and structural checks. It cannot establish truthful listening, viewing, relevance, rights or likeness. Keep the interval log, plus independent observations for the most important events. Never auto-fill an unreviewed stretch.

## Describe every event

- Record time in and out, frame or approximation, shot scale, lens or perspective evidence, position relative to frame, path, acceleration, pause, reversal and actual rest. In a continuous camera move, log each new composition even when the cut detector is silent.
- Track the outer composition, embedded screen and text/cursor separately. For a nearly static frame, zoom into the active region. Mark onset, readable state and disappearance of every consequential line. Compare the last outgoing frame and first incoming one and their neighbors. Name what carries and what changes. Specify direction, silhouette, size, mask edge and occlusion.
- Describe palette, material, surface reflections, shadows, depth and key proportions at native size. Mark observations, estimates, reported claims and hypotheses separately. Never call a blur a match because the color happens to agree.
- For each voice segment, summarize the point and where the demonstration supports or contradicts it. Flag tool names for first-party verification. Locate the transient, tail, ambient layer, music changes, gaps and sync point. Name overlaps rather than forcing one cue per cut. Do not copy lyrics, scores or sound packs.
- For a close match, connect each source event to a result event. Use shared contact points to map time across retimed shots. Include missing, added, displaced, changed and unresolved events. Compare the actual export full-size and at phone width, muted then with sound. Revisit the worst mismatch first, then check its neighbors. Keep both the technical pass and the creative verdict.

## Stop conditions

No complete-match claim while a source interval, transition direction, meaningful stop, sound layer, final hold, tail or required permission is unresolved. A creative deviation can be valid when listed as authorized. A different score may require retiming, which needs an explicit map. Always keep public-use approval separate from technical completion.

Regression checks for a fresh reviewer
1. A smooth lens approach reveals a new close-up around 15.5 s. Does it get its own note even without a hard cut?
2. A two-frame inversion occurs only inside a monitor. Does it get identified as a temporary change inside the same scene?
3. The label stops spinning while the camera still moves. Did the report separate those stops and time readability?
4. The recording goes quiet before the end card ends. Did the listener record the actual tail and avoid counting a loop as the ending?
5. If the same still could be made two ways, state the visual result and propose a test. Leave the original method unknown.
