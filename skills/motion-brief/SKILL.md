---
name: motion-brief
description: Interview the user before any video or motion project starts, so the first build is aimed at the right target. Use when someone asks for a video, a launch film, a product promo, an animation, or says "remake this" or "make it like this reference", and before any storyboard, shot list or code. Asks in rounds from the biggest decision to the smallest, measures the facts itself, and ends with a written brief, a shot table and a definition of done that the user confirms.
---

# Motion brief: ask before you build

A film that is built on a wrong guess costs a full round of work to find out. This skill moves the guessing to the start, where a wrong answer costs one message. It comes from a remake that matched its reference in story and timing, changed the whole look, and was rejected in five words.

Run it before `motion-design-brain` or any renderer. Do not storyboard, write code or generate anything until the user has confirmed the brief at the end.

## How to run the interview

- Work in rounds. A round holds the questions that can be answered now, without guessing at an answer you have not heard yet. Five questions a round at most.
- Number each question. Offer choices where the answers are few. Give your own recommended answer under each question, so the user can reply "1 yes, 2 the second, 3 yes".
- Facts are yours to find. If a file, a link or a tool can answer it, look it up and do not ask. Length of the reference, its cuts, its colours, the tempo of the song, the size limit of the place it will be sent to: measure these.
- Decisions are the user's. Put each one to them and wait.
- An answer can open new questions. Ask them in the next round, not in the same one.
- If the user says "just do it" or "no questions", write your assumptions for round 0 and round 5 in one short block, and start. Those two rounds are never skipped silently.

## Round 0: what kind of job is this

Ask these every time. Everything else hangs off them.

1. **Is there a reference?** Three different jobs share the word "remake":
   - Same film, one thing changed. Likeness to the reference is the only score.
   - Inspired by. Story and rhythm carry over, the look is new.
   - Original. No reference, or references for mood only.
2. **If it is the same film: what is the one thing that changes?** And what must not change. Write both down in the user's words.
3. **Who watches it, and where?** Phone in a feed, a site header, a screen in a room. This sets the aspect ratio, the length and how large text must be.
4. **What should the viewer do or feel when it ends?**
5. **How will you judge it?** Ask for the sentence the user would say if it failed. "It looks nothing like the reference" and "it is boring" lead to different films.

## Round 1: structure

- Length, or the range that is acceptable.
- Music: which track, by which artist, which part of it. Repeat the exact title and artist back and get a yes. A song title shared by two artists has sent a whole project the wrong way.
- May the music be used where the film will be shown? Private, licensed, or not yet known.
- Voice-over, on-screen text, or neither. Which language.
- If the new song or the new content forces a different length than the reference: where may the extra time go, and where must the timing stay exact?
- Shots or moments that must be in the film. Shots that must not.
- How it ends: the last frame and how long it holds.

## Round 2: look

Ask only what the reference does not already answer.

- For a same-film job: nothing here is open. The look is the reference's. Say so and move on.
- For the other two: palette, light or dark, flat or 3D, materials, how much glow and blur, the type style.
- Brand assets: logo files, fonts, colours. Where they are.
- What the user does not want to see. One example of a film they dislike is worth ten adjectives.

## Round 3: content

- Every text that appears on screen, exactly as it should read. Names, numbers, dates, claims.
- Product screens: real captures, or redrawn. Which states.
- What may be shown: other companies' marks, people, a real person's name.
- What is true. A claim in a film is still a claim.

## Round 4: production

- Renderer and tools, if the user has a preference. Otherwise pick and say why.
- Budget: time, credits, paid generations. A hard cap.
- Where the film is delivered and in which form. Check the size limit of that place yourself.
- Who approves. How many review rounds they expect.
- What you may do without asking, what needs a yes first (spending, sending, publishing), and what is never allowed.

## Round 5: done and failed

- **Done means:** the checks the film must pass. For a same-film job this includes a side-by-side against the reference with nothing left at the level of structure, shots or transitions.
- **Failed means:** what a bad result looks like, in the user's words from round 0.
- **If blocked:** assume, write the assumption down, continue. Or stop and ask. The user chooses.

## What you do yourself when a reference exists

Do this between round 0 and round 1, so the later rounds are about a film both of you have looked at.

1. Make contact sheets of the whole reference at 5 frames a second, and at 10 a second around every cut and every fast part. A half-second shot must appear in at least two frames.
2. Write the shot table: one row per shot with start, end, what is in frame, how much of the frame it fills, the camera move, and how the shot becomes the next one.
3. Sample the colours of each scene from the frames.
4. Show the user the shot table and six frames, and ask: "Is this the film you mean? Which of these moments matter most to you?"

Details and the order to work in: `../motion-design-brain/references/reference-match.md`.

## What comes out

Write a `BRIEF.md` in the project and ask the user to confirm or correct it:

```
Goal:            one sentence, in the user's words
Job:             same film, one change / inspired by / original
The one change:  (same-film jobs) and what must not change
Format:          aspect ratio, length, where it is shown
Structure:       link to the shot table, the music and the part used
Look:            "as the reference", or the choices from round 2
Content:         every on-screen text, the assets and where they are
Production:      renderer, budget cap, delivery form and size limit
Done means:      the checks
Failed means:    the user's sentence
May do / ask first / never:
Open questions:
```

A later session reads this file and does not ask again.

## Checkpoints during the build

Four moments where a short question saves a long round. Ask at these and not in between.

1. **After the shot table.** "These are the shots I will build. Anything missing?"
2. **After the blockout.** Every shot in plain shapes, right framing and right timing, next to the reference. This is the cheapest point to be wrong.
3. **After one finished frame per scene,** next to the reference frame. The look is agreed before it is applied to the whole film.
4. **Before delivery.** A list of what still differs from the brief or the reference, biggest first. If the list holds a structure, shot or transition item, the film is not ready and the user hears that from you, not from the film.

## The failures this interview is built from

Each row happened. The right column is the question that would have caught it.

| What went wrong | Caught by |
|---|---|
| A "remake" was built as "inspired by": new palette, new materials, one motif replaced | Round 0, question 1 |
| The wrong artist's song with the same title was assumed | Round 1, the exact track repeated back |
| The new song was longer than the reference; the extra seconds landed in a quiet passage and changed its rhythm | Round 1, where extra time may go |
| A half-second close-up was missing, because the reference was sampled once a second | Contact sheets before round 1 |
| The reviewer scored craft, the film scored well and was still a different film | Round 5, done means a side-by-side |
| The film was sent before anyone had put it next to the reference | Checkpoint 4 |
| A whole round was spent on detail of shots that were in the wrong order | Checkpoint 2 |
| The first compare sheet paired frames by a guessed time map, so right shots looked wrong | Shot table with cut times before any comparison |
