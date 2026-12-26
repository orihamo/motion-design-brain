---
name: motion-design-brain
description: Motion and design know-how distilled from 32 public Instagram reels (December 2026). Covers design fundamentals, UI motion craft, the video pipeline, AI skill-file workflows with reference-driven generation and critic loops, 3D and generated worlds, and tool selection. Use for motion design, animation, UI polish, launch or explainer videos, and AI-generated video or design work.
---

# Motion Design Brain

Checklists and methods taken from 32 public reels about motion and design. Full evidence: `references/videos.md` (32 videos), `references/tools-and-links.md` (verified links), `references/learning-path.md` (study order). Most of the sources are less about traditional motion design than about **teaching AI agents to do motion and design** through skill files, reference examples, self-checking frames, and critic loops. Default to that workflow.

## How to work
- Study/apply in this priority order: (1) design fundamentals, (2) UI motion craft, (3) video pipeline, (4) AI skill-file workflows, (5) 3D/generated worlds.
- For motion or design work, first pick references (from the video list or ones the user gives), then generate toward them, self-check frames/screenshots against the reference, and iterate - never one-shot and ship.
- Prefer code-rendered motion (HTML/Canvas, GSAP, Motion, Remotion, HyperFrames) when an agent is producing it; prefer After Effects/Premiere craft rules (hook, structure, beat sync) for editorial decisions regardless of renderer.

## Design fundamentals checklist
- Perceived performance: feedback within ~0.1s, labor illusion for waits, countdowns for uncertain waits, optimistic UI, skeleton screens.
- Forms: inline validation; Postel's law - accept messy input, normalize it.
- Defaults over choices; progressive disclosure; recognition over recall; minimal UI, toggle-based settings, keyboard-shortcut peek.
- Hierarchy: value proposition + proof first, then main function, then viral feature; short headline copy per screen; brand-color continuity across screens (App Store sequencing).
- Polish: alignment discipline/design systems; same-hue shades, eased gradients, tinted shadows; readable small text, slashed zeros, hanging quotes; visible focus rings; urgency in words, not color alone; no sideways scroll, svh full screens, buttons wrap gracefully.
- Color: golden-ratio palette - main color, accent via 137.5 degree hue rotation, light/dark via saturation/brightness scaling.
- Anti-generic-AI-look: use premium design themes (Hallmark), real component libraries (see tool selection), and Emil Kowalski's animation judgment; if it looks like a default template, redo the direction before adding motion.

## UI motion craft rules
- Springs over linear tweens; animation must be interruptible; motion is perceived quality.
- Microinteractions: button press feedback, sliding tab indicators, animated number counters, expanding cards/buttons, icon morphing, magnetic buttons, mouse spotlight, directional slide transitions, animated sorting/drag-and-drop shifting, animated undo.
- Navigation: shrink-on-scroll, floating pill, expanding menu, swipe tabs, swipe-back, hold-for-shortcuts, animated tab icons, collapsing titles, bottom search/drawer within thumb reach.
- Layout changes animate - never instant jumps. Write a motion spec (consistent motion behavior as a design rule) and test it, especially when an agent writes the code.
- Motion at 24fps+; group-fade overlapping elements; interaction sound effects where the component library supports them.
- Scroll animation and split-text (GSAP); generative art (p5.js); 3D web scenes/particles (Three.js); animated components (Magic UI, Motion, beUI, Bencho, BoardUI, UIArc, Kobra, EvilCharts for charts, Transitions.dev for transitions, HorizonX/Libraries.dev/MotionSites for backgrounds/effects/inspiration).

## Video / motion-graphics pipeline
- Structure first: launch/explainer = Intro -> Problem -> Use Case -> CTA (40s SaaS anatomy); hook in the first 3 seconds; story over motion - montage metaphor and narrative before effects.
- Direct like a film: script + storyboard before generating; voiceover script structure drives scene timing.
- One pipeline: animation + captions + voiceover + sound design together, not bolted on after.
- Sync craft: beat-synced cuts via music analysis (Librosa), millisecond/word-synced captions (WhisperX/Whisper), SFX on visual events (Earshot for agent sound work).
- Formats: vertical 1080x1920 for reels/shorts; 9:16 montage for UGC ads; split-screen, animated/kinetic typography, phone mockups, floating icons.
- Styles seen in the sources: pixel-art explainer, Vox collage from stills, minimal identity/logo kinetic type with measurement grids, surreal VFX/glitch/tracked outlines, circular vignette + fade transitions, type-on text.
- Tools: After Effects/Premiere for manual craft; FFmpeg for processing/frame extraction; OpenCut as open-source editor; ElevenLabs for voice.

## AI skill-file workflow (core method)
1. **Reference first.** Collect reference examples (videos, screenshots, demos). Reference-example-driven generation beats prompting from a blank page.
2. **Encode a skill file.** Write the know-how as a SKILL.md / agent skill (one source describes a 50KB director skill file): structure, style system, timing rules, checks. Reuse existing skills before writing new ones (MengTo Skills, Cinetic, Reanimate, MotionMaxxing, Hallmark, Emil Kowalski, Dream Loop, LumReels, Keyframes, Huashu Motion, Anything2explainer, Lemo Opuscar's 99 code film styles).
3. **Generate in code.** Scenes as HTML/Canvas/React (HyperFrames, Remotion, LumReels) so every frame is inspectable and editable.
4. **Self-check frames.** Render preview frames and compare against the reference/target; fix what you see. Frame-by-frame reference copying and iteration (Reanimate) for matching a look.
5. **Critic loop.** A separate critic pass/agent scores the output against the target (Dream Loop: generated target image -> build -> critic compares screenshot -> loop until it passes). Do not grade your own homework in the same pass.
6. **Reverse-engineer to learn.** Break reference videos down shot by shot into a remake plan (rea-video / VIDEO.md; ad teardown + hook matrices in machinas-ugc-studio), then adapt style (brand colors, fonts, animations) rather than copying assets.
7. **Prompt checklists.** Give the agent the design-polish checklist before publishing; iterate prompts to tweak animation rather than regenerating blindly.
8. **Agent architecture for 3D video:** script -> scenes, plan animation frequency/density per scene, identify 3D components, model from photo reference (GSAP-driven explainers).

## 3D and generated worlds
- Blender via MCP for agent-built 3D scenes (note: community vs official Blender Lab server - check which is installed); Dream Loop for target-image-driven 3D with critic.
- Higgsfield MCP + vox-motion-graphics skill for collage animation from one photo; layered photo/map/landmark composition.
- Unreal Engine 5 + fal for rapid game/world prototyping: 3D environments, lighting, reflections, AI asset generation.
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
- `references/videos.md` - all 32 source videos with Instagram links and skills (7 loosely related, flagged).
- `references/tools-and-links.md` - every tool with verified link, videos, frequency, verification status, aliases/ambiguities.
- `references/learning-path.md` - 5-stage study plan with video/tool links and suggested exercises.
