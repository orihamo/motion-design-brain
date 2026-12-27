---
name: motion-design-brain
description: Direct, build and review motion design, animated UI, launch films, explainers, vertical edits and 3D scenes. Use for full video and audio analysis, authorized reference matching, shot timing, hooks, storyboards, carousels, design prompts, AI-assisted animation, tool selection and quality checks.
---

# Motion Design Brain

## Start here

For a reference, remake, critique or tutorial, **open [Full review](references/full-review.md) before planning a shot**. A reference may be a URL, local video, recording or series of slides. Cover picture, motion, voice, effects and quiet from the beginning through the end. Treat the older library of 57 reels as examples. The newer study overlaps with it. Never add the totals as if all clips were different.

1. Establish the job. For an authorized match, lock every attribute except the named changes. For an original work, borrow a mechanism and build new content. For analysis only, return evidence and recommendations. Keep mixed or disputed material private.
2. Establish what is accessible. State the picture interval, audio interval and unreviewed sections. An automatic decode, thumbnail sheet or transcript alone cannot pass a full review. For a local file, run the included ledger in a working directory. For a player, record fidelity limits. Finish the useful analysis if access is partial and label it accurately.
3. Write an uninterrupted timeline before a storyboard. Include unflagged camera moves, every transition mechanism, the first and last readable frame, object stops, audio accents and the last audible tail. If the review is incomplete, identify missing evidence before undertaking a close match.
4. Use [Direction and teaching](references/directing.md) for vocabulary, structure, prompt examples, carousels and tests. For a close match also use [Reference matching](references/reference-match.md). Match evidence outranks the suggested timings, curves and palette recipes below.
5. When production is requested, use approved assets and the existing renderer. Compare every source event with the delivered result in time order. Change one variable at a time and recheck both neighboring intervals. No approval to publish, use private data, buy tools, download, install or generate follows from analysis.

For an original social post, reel, ad or opening revision, read [Hooks, storyboards and proof](references/hooks.md). Start from a recognizable situation and the evidence that will answer the opening. Board the reveal and final hold before rendering. Check the result muted and with sound at phone size.

The original December 2026 library covers 57 public reels. It records how people teach agents to make and review motion through examples, skill files, frame checks and independent critique. Use that workflow by default. The [video index](references/videos.md), [54 tools](references/tools-and-links.md) and [study order](references/learning-path.md) give the source trail.

## How to work
- For live UI, check the static states first, then use the UI motion rules. For a film, work from the storyboard and shot checks. Use the project's existing renderer when it fits.
- For motion or design work, first pick references (from the video list or ones the user gives), then generate toward them, self-check frames/screenshots against the reference, and iterate - never one-shot and ship.
- For agent-built motion, start with editable code (HTML/Canvas, GSAP, Motion, Remotion or HyperFrames) when it fits the shot. Use a 3D tool for geometry, materials or articulation the renderer cannot reproduce. Apply After Effects and Premiere editing principles for the hook, structure and beat sync across renderers.

## Design fundamentals checklist
- Perceived performance: acknowledge input within 100ms. Show a real preview or the current step during a wait. Use a countdown only with a reliable estimate. Give optimistic updates a rollback path.
- Forms: inline validation; Postel's law - accept messy input, normalize it.
- Defaults over choices; progressive disclosure; recognition over recall; minimal UI, toggle-based settings, keyboard-shortcut peek.
- Hierarchy: value proposition + proof first, then main function, then viral feature; short headline copy per screen; brand-color continuity across screens (App Store sequencing).
- Polish: alignment discipline/design systems; same-hue shades, eased gradients, tinted shadows; readable small text, slashed zeros, hanging quotes; visible focus rings; urgency in words, not color alone; no sideways scroll, svh full screens, buttons wrap gracefully.
- Try a golden-ratio palette as an experiment. Rotate the main hue by 137.5 degrees for the accent and vary saturation and brightness for the light and dark tones. Check text contrast before adopting it.
- Anti-generic-AI-look: use premium design themes (Hallmark), real component libraries (see tool selection), and Emil Kowalski's animation judgment; if it looks like a default template, redo the direction before adding motion.

## UI motion craft rules
Start with one interaction that explains a change. The live UI timings and spring settings below are suggested defaults.
- Write a motion spec per trigger: old state -> new state, moving layer, fixed anchor, duration or spring, interruption and reduced-motion behavior.
- Keep the hit area still. On press, scale the inner face to 0.98 in 80ms. Release or cancel back to 1 in 140ms with ease-out.
- In a filmed demo only, compress the pressed face to 85-92% of its width and recover it, all within 200ms (#34, #40).
- For a tab or billing switch, move one indicator to the selected label's measured bounds in 200ms with cubic-bezier(0.2, 0, 0, 1). Reverse from its current position. Keep focus on the control.
- Microinteraction menu (#32): sliding tab indicator, animated number counter, expanding card, icon morph, magnetic button, mouse spotlight, directional slide, animated sort and drag shift, animated undo.
- Use a spring for a draggable target on release (mass 1, stiffness 400, damping 36). On reversal, retarget from the current position and velocity. Never queue clicks.
- Commit prices and units together. Reserve space for the widest value, use tabular digits and fade the new amount in over 140ms. Keep the card and CTA still.
- For a reorder, record old and new bounds by stable ID. Apply the inverse offset, then animate the transform to zero. For a simple text change, skip the layout animation.
- Test a long translation and a right-to-left layout. Let the button fit the new label, mirror directional controls and keep text upright (#35).
- With prefers-reduced-motion, skip travel, zoom and counting. Show the final value and selected state immediately.
- Navigation: shrink-on-scroll, floating pill, expanding menu, swipe tabs, swipe-back, hold-for-shortcuts, animated tab icons, collapsing titles, bottom search/drawer within thumb reach.
- Test keyboard and touch. Reverse mid-transition, release outside the button and resize. Fail on a jump, stale value, lost focus or clipped label.
- Fade overlapping layers as a group. Use interaction sounds sparingly and keep feedback clear when muted.
- Scroll animation and split-text (GSAP); generative art (p5.js); 3D web scenes/particles (Three.js); animated components (Magic UI, Motion, beUI, Bencho, BoardUI, UIArc, Kobra, EvilCharts for charts, Transitions.dev for transitions, HorizonX/Libraries.dev/MotionSites for backgrounds/effects/inspiration).

## Video / motion-graphics pipeline
- Choose a structure that fits the proof. For a short demo, invite a prediction or show the problem immediately. Give the answer before any optional call to action.
- One possible 40-second explainer runs from introduction to problem, use case and call to action. In a short demo, aim to pose the question or show the action in the first three seconds.
- For a product film, try a 1.9-3.5s hook with the first object already moving (#34-36, #40-42).
- In an editor wrapper, show the prompt on frame 0 and fill the empty stage by 0.6s (edita R06, R07, R15).
- In a filmed drag, light the target on entry, keep the grip fixed until release, then settle the item into its slot. Move the pointer clear while the viewer reads (#33).
- Give a filmed pointer leg about 400ms, most of it braking. Compute the target after the camera transform (#34, #35, #37, #39, #40, #42).
- Carry one identifiable object from input through processing to result. Reuse that result as the next input before introducing a variation (#33).
- For a recovery feature, show the failure, the intervention and the same task succeeding. Save the montage of other examples until after proof (#34).
- For search, plant a fleeting detail, ask the viewer to find it, then replay the match long enough to verify it (#36).
- Direct like a film: storyboard each shot with its time range, focal object, action and sound cue. Land the visible change on the spoken verb or impact.
- Make counts visible. Tie each increment to the group that lands, such as two plates for two seats (#38). For a comparison, hold the crop, change one layer and keep the foreground moving (#37).
- To show scope, start on the single affected item and pull back to the whole set. Keep the selection color constant across the zoom (#39).
- End on a shape or color from the opening, or finish one way with a separate 3.0s offer card (edita R04-R15). Let the name settle and hold it still long enough to read at playback size.
- Give the closing chapter 2.1-3.9s (#34-36, #40-42), with about 1.6s of readable name (#34-42) and the small print about 0.4s after the name (#38, #40).
- Turn an existing control or shape into the next scene. A button fills the frame in 333ms (#40).
- Hide a replacement at a local loss of detail or at peak brightness (edita R01, R11).
- For a ten-item reel, step a fixed index at unequal 0.5-2.4s intervals, then recap for 3.3s (edita R05, R11).
- One pipeline: animation + captions + voiceover + sound design together, not bolted on after.
- Sync craft: beat-synced cuts via music analysis (Librosa) with the grid as advisory, millisecond/word-synced captions (WhisperX/Whisper), SFX on visual events (Earshot for agent sound work).
- Check each cue against both the nearest beat and the nearest audio attack. Picture sat a median 26ms from attacks and 81ms from beats (#34-42).
- Keep three times per emphasised word: first pixel, readable, removal (edita R03, R05).
- Type a short field at about 10-12 characters per second. Pause about 0.6s after the identifying noun (#36, #40).
- Stagger by meaning: 125ms between landing pairs, 200ms between context controls, 400-467ms between a title and its details (#35, #38, #41).
- Formats: set the delivery frame before storyboarding. Use 1080x1920 for vertical shorts. For a 16:9 demo in a vertical cut, reframe each action and check type at phone size.
- Styles seen in the sources: pixel-art explainer, Vox collage from stills, minimal identity/logo kinetic type with measurement grids, surreal VFX/glitch/tracked outlines, circular vignette + fade transitions, type-on text.
- Tools: After Effects/Premiere for manual craft; FFmpeg for processing/frame extraction; OpenCut as open-source editor; ElevenLabs for voice.

## Nested timing: output frame, demo plane, overlay track
- Output frame: in a vertical sales edit, hold the proposition outside the changing image and give the demo a bounded stage (edita R01, R11).
- Demo plane: give the screen its own transform and cut list. One grew 47% in 1.67s under a still offer (edita R09).
- Overlay track: key badges, captions and cursor on their own frames. A badge can step while the clip runs on (edita R05, R11).
- Detect changes per region. A full-frame test caught 30 of 128, the action region 102 (edita R01-R15).

## Evidence before style
- Name the fixed point, movement, timing, material, audio cue, final hold and rejection test. Distinguish facts, reported tools, inference and recommendations.
- Use a fresh evaluation pass with matched source timestamps and an audio check. A polished frame cannot compensate for a missing event. Report differences by time and consequence.
- Treat all tool names below as a catalog. Verify a capability before claiming it. Never infer access, missing project files, a private prompt, an exact model or a license from a post.

## AI skill-file workflow (core method)
1. **Reference first.** Collect reference examples (videos, screenshots, demos). Reference-example-driven generation beats prompting from a blank page.
2. **Encode a skill file.** Write the know-how as a SKILL.md / agent skill (one source describes a 50KB director skill file): structure, style system, timing rules, checks. Reuse existing skills before writing new ones (MengTo Skills, Cinetic, Reanimate, MotionMaxxing, Hallmark, Emil Kowalski, Dream Loop, LumReels, Keyframes, Huashu Motion, Anything2explainer, Lemo Opuscar's 99 code film styles).
3. **Generate in code.** Scenes as HTML/Canvas/React (HyperFrames, Remotion, LumReels) so every frame is inspectable and editable.
4. **Self-check frames.** Compare the start, midpoint and settled state with the reference. At a cut, inspect the last outgoing and first incoming frames. Check the shared object's position, direction and size. Replay muted at 1x and verify the action still reads.
5. **Critic loop.** Use a separate review pass. A workflow like Dream Loop can score a screenshot against a generated target and repeat the build. For a film match, ask for timed differences and evidence for every event. A screenshot score cannot settle a motion or sound question.
6. **Reverse-engineer to learn.** Break reference videos down shot by shot into a remake plan (rea-video / VIDEO.md; ad teardown + hook matrices in machinas-ugc-studio), then adapt style (brand colors, fonts, animations) rather than copying assets.
7. **Prompt checklists.** Give the agent the design-polish checklist before publishing; iterate prompts to tweak animation rather than regenerating blindly.
8. **Agent architecture for 3D video:** script -> scenes, plan animation frequency/density per scene, identify 3D components, model from photo reference (GSAP-driven explainers).

## 3D and generated worlds
- Blender via MCP for agent-built 3D scenes (note: community vs official Blender Lab server - check which is installed); Dream Loop for target-image-driven 3D with critic.
- Higgsfield MCP + vox-motion-graphics skill for collage animation from one photo; layered photo/map/landmark composition.
- Unreal Engine 5 + fal for rapid game/world prototyping: 3D environments, lighting, reflections, AI asset generation.
- Exploded view: establish the assembled product, separate parts along a shared axis, cut close to the working joint, then reassemble from the base out. Check contact before the mechanism moves (#33).
- Hairline for interactive isometric line drawing (plain SVG, pointer-reactive).

## Tool selection (quick map)
- Web animation: GSAP (scroll/split-text/timelines), Motion (React), p5.js (generative), Three.js (3D), Magic UI + the video-9 libraries (components).
- Code video: HyperFrames (HTML to video), Remotion (React to video), LumReels (text to vertical, 160+ styles), Keyframes (paid finished explainers), Anything2explainer (topic to narrated explainer), Huashu Motion (launch film + soundtrack), Lemo Opuscar (99 film styles).
- Matching/reverse: Reanimate (copy an animation), rea-video (shot-by-shot breakdown), Cinetic/MotionMaxxing (launch-video skills).
- Audio/captions: Whisper/WhisperX (transcription/timing), Librosa (beat analysis), Earshot (SFX for agents), ElevenLabs (voice).
- Processing uses FFmpeg and FFprobe on approved local copies. For online sources, prefer the authorized player. The catalog includes yt-dlp for explicitly authorized downloads. Its MCP wrapper is unverified.
- 3D: Blender + Blender MCP, Dream Loop, Unreal Engine 5, fal, Higgsfield MCP.
- Design taste: Hallmark (anti-slop themes), Emil Kowalski skills (animation judgment), MengTo Skills (broad demo-driven skills).
- Ambiguous/unverified - do not present as settled: Motion Director, YT-DLP MCP, which Blender MCP. Details in `references/tools-and-links.md`.

## References
- [Full review](references/full-review.md) covers playback, the [local ledger](scripts/film_ledger.py), its [tests](scripts/test_ledger.py) and limits on what a decode can verify.
- [Direction and teaching](references/directing.md) gives shot instructions and tests for individual changes.
- [Hooks, storyboards and proof](references/hooks.md) covers openings, evidence and the final hold.
- Before a video or motion project starts, run the `motion-brief` skill in this plugin. It asks the questions that decide the look, the length and what done means, and writes the brief.
- `references/product-films.md` - for a short product demo, use @itswylvo's breakdowns, measured cuts and shot checks.
- `references/short-form-edits.md` - for a vertical sales edit, timing defaults, a three-second close and 22 effect recipes from @edita.visuals (R01-R15 are videos 43-57).
- `references/reference-match.md` - when the brief is "remake this" or "make it look like this": settle the goal, then match the reference from the biggest level (shots) down to the smallest (motion detail), with side-by-side checks.
- `references/remake-walkthrough.md` - a teardown-to-remake case in the "inspired by" sense: one reference film's story rebuilt in code on a different song with a new look. For a like-for-like remake read `reference-match.md` first.
- `references/videos.md` - all 57 source videos with Instagram links and skills (7 loosely related, flagged).
- `references/tools-and-links.md` - 54 tools with source videos, frequency, link status and aliases.
- `references/learning-path.md` - 5-stage study plan with video/tool links and suggested exercises.
