---
name: motion-design-brain
description: Motion and design know-how distilled from 39 public Instagram reels (December 2026). Covers design fundamentals, UI motion craft, product film timing, the video pipeline, AI skill-file workflows with reference-driven generation and critic loops, 3D and generated worlds, and tool selection. Use for motion design, animation, UI polish, launch or explainer videos, and AI-generated video or design work.
---

# Motion Design Brain

Checklists and methods taken from 39 public reels about motion and design. Full evidence: `references/videos.md` (39 videos), `references/tools-and-links.md` (54 tools), `references/learning-path.md` (study order). Most of the sources are less about traditional motion design than about **teaching AI agents to do motion and design** through skill files, reference examples, self-checking frames, and critic loops. Default to that workflow.

## How to work
- For live UI, check the static states first, then use the UI motion rules. For a film, work from the storyboard and shot checks. Use the project's existing renderer when it fits.
- For motion or design work, first pick references (from the video list or ones the user gives), then generate toward them, self-check frames/screenshots against the reference, and iterate - never one-shot and ship.
- Prefer code-rendered motion (HTML/Canvas, GSAP, Motion, Remotion, HyperFrames) when an agent is producing it; prefer After Effects/Premiere craft rules (hook, structure, beat sync) for editorial decisions regardless of renderer.

## Design fundamentals checklist
- Perceived performance: acknowledge input within 100ms. Show a real preview or the current step during a wait. Use a countdown only with a reliable estimate. Give optimistic updates a rollback path.
- Forms: inline validation; Postel's law - accept messy input, normalize it.
- Defaults over choices; progressive disclosure; recognition over recall; minimal UI, toggle-based settings, keyboard-shortcut peek.
- Hierarchy: value proposition + proof first, then main function, then viral feature; short headline copy per screen; brand-color continuity across screens (App Store sequencing).
- Polish: alignment discipline/design systems; same-hue shades, eased gradients, tinted shadows; readable small text, slashed zeros, hanging quotes; visible focus rings; urgency in words, not color alone; no sideways scroll, svh full screens, buttons wrap gracefully.
- Color: golden-ratio palette - main color, accent via 137.5 degree hue rotation, light/dark via saturation/brightness scaling.
- Anti-generic-AI-look: use premium design themes (Hallmark), real component libraries (see tool selection), and Emil Kowalski's animation judgment; if it looks like a default template, redo the direction before adding motion.

## UI motion craft rules
Start with one interaction that explains a change. The live UI timings and spring settings below are suggested defaults.
- Write a motion spec per trigger: old state -> new state, moving layer, fixed anchor, duration or spring, interruption and reduced-motion behavior.
- Keep the hit area still. On press, scale the inner face to 0.98 in 80ms. Release or cancel back to 1 in 140ms with ease-out.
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
- Structure first: Intro -> Problem -> Use Case -> CTA for a 40s explainer. For a short demo, pose a question or show the action in the first 3s, then prove what changed.
- In a filmed drag, light the target on entry, keep the grip fixed until release, then settle the item into its slot. Move the pointer clear while the viewer reads (#33).
- Carry one identifiable object from input through processing to result. Reuse that result as the next input before introducing a variation (#33).
- For a recovery feature, show the failure, the intervention and the same task succeeding. Save the montage of other examples until after proof (#34).
- For search, plant a fleeting detail, ask the viewer to find it, then replay the match long enough to verify it (#36).
- Direct like a film: storyboard each shot with its time range, focal object, action and sound cue. Land the visible change on the spoken verb or impact.
- Make counts visible. Tie each increment to one object arriving (#38). For a comparison, hold the crop and remove only the changed layer (#37).
- To show scope, start on the single affected item and pull back to the whole set. Keep the selection color constant across the zoom (#39).
- End on a shape or color from the opening. Let the name settle and hold it still long enough to read at playback size.
- One pipeline: animation + captions + voiceover + sound design together, not bolted on after.
- Sync craft: beat-synced cuts via music analysis (Librosa), millisecond/word-synced captions (WhisperX/Whisper), SFX on visual events (Earshot for agent sound work).
- Formats: set the delivery frame before storyboarding. Use 1080x1920 for vertical shorts. For a 16:9 demo in a vertical cut, reframe each action and check type at phone size.
- Styles seen in the sources: pixel-art explainer, Vox collage from stills, minimal identity/logo kinetic type with measurement grids, surreal VFX/glitch/tracked outlines, circular vignette + fade transitions, type-on text.
- Tools: After Effects/Premiere for manual craft; FFmpeg for processing/frame extraction; OpenCut as open-source editor; ElevenLabs for voice.

## AI skill-file workflow (core method)
1. **Reference first.** Collect reference examples (videos, screenshots, demos). Reference-example-driven generation beats prompting from a blank page.
2. **Encode a skill file.** Write the know-how as a SKILL.md / agent skill (one source describes a 50KB director skill file): structure, style system, timing rules, checks. Reuse existing skills before writing new ones (MengTo Skills, Cinetic, Reanimate, MotionMaxxing, Hallmark, Emil Kowalski, Dream Loop, LumReels, Keyframes, Huashu Motion, Anything2explainer, Lemo Opuscar's 99 code film styles).
3. **Generate in code.** Scenes as HTML/Canvas/React (HyperFrames, Remotion, LumReels) so every frame is inspectable and editable.
4. **Self-check frames.** Compare the start, midpoint and settled state with the reference. At a cut, inspect the last outgoing and first incoming frames. Check the shared object's position, direction and size. Replay muted at 1x and verify the action still reads.
5. **Critic loop.** A separate critic pass/agent scores the output against the target (Dream Loop: generated target image -> build -> critic compares screenshot -> loop until it passes). Do not grade your own homework in the same pass.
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
- Processing: FFmpeg everywhere; yt-dlp for fetching references (the 'YT-DLP MCP' wrapper is unverified - see references).
- 3D: Blender + Blender MCP, Dream Loop, Unreal Engine 5, fal, Higgsfield MCP.
- Design taste: Hallmark (anti-slop themes), Emil Kowalski skills (animation judgment), MengTo Skills (broad demo-driven skills).
- Ambiguous/unverified - do not present as settled: Motion Director, YT-DLP MCP, which Blender MCP. Details in `references/tools-and-links.md`.

## References
- `references/product-films.md` - for a short product demo, use @itswylvo's breakdowns, measured cuts and shot checks.
- `references/videos.md` - all 39 source videos with Instagram links and skills (7 loosely related, flagged).
- `references/tools-and-links.md` - 54 tools with source videos, frequency, link status and aliases.
- `references/learning-path.md` - 5-stage study plan with video/tool links and suggested exercises.
