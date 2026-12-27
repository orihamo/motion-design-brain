![Motion Design Brain](assets/banner.png)

# Motion Design Brain

A skill that teaches your coding agent how to do motion and design work: UI animation, launch and explainer videos, and AI-generated video.

I went through 57 public Instagram reels about motion and design in December 2026 and wrote down what each one teaches. This skill is those notes, sorted into checklists, one working method and a checked list of tools the creators mention or show.

It works in Claude Code, Codex, Cursor and any other agent that reads `SKILL.md` files.

## What it does and what it doesn't

It gives the agent knowledge. It does not render anything by itself.

| It does | It doesn't |
|---|---|
| Give the agent design and motion checklists to work from | Make a video or an animation without other tools |
| Push the agent to work from references and check its own frames | Replace taste. You still pick the reference |
| Point to 54 tools, each with a link and a note on how it was checked | Install those tools for you |

## Install

**Claude Code.** Type these two lines inside Claude Code:

```
/plugin marketplace add orihamo/motion-design-brain
/plugin install motion-design-brain@officialoriai
```

**Any agent, with the skills CLI.** Run this in a terminal. It needs Node.js:

```
npx skills add orihamo/motion-design-brain
```

**By hand.** Copy the folders `skills/motion-design-brain` and `skills/motion-brief` into `~/.claude/skills/`.

Start a new session after installing.

## Use it

Ask in your own words. The agent picks the skill up when the request is about motion or design. For example:

- "Make the pricing page feel less static. Use the motion design brain."
- "Plan a 40-second launch video for this app before you build anything."
- "Which tools should I use for word-synced captions and beat-synced cuts?"
- "Review this screen against the design polish checklist."
- "I want a video like this reference. Run the motion brief first."

The plugin holds a second skill, `motion-brief`. It interviews you before a video project starts: what kind of job it is, what may change from the reference, the look, the content, the tools, and what done and failed mean. It measures what it can from the reference by itself and ends with a written brief. It exists because a remake that was built without those answers was rejected in five words.

## What is inside

| File | What it holds |
|---|---|
| `SKILL.md` | The checklists and the method. This is what the agent reads first. |
| `references/videos.md` | All 57 reels: creator, link, date, and what each one teaches. |
| `references/tools-and-links.md` | The 54 tools, plus six products shown in videos 33-38, with links and verification notes. |
| `references/product-films.md` | Ten @itswylvo examples, a timed shot breakdown, timings measured across nine of the films and a 12-second exercise. |
| `references/short-form-edits.md` | Fifteen @edita.visuals vertical edits: timing defaults, a three-second close and 22 effect recipes. |
| `references/remake-walkthrough.md` | A full teardown-to-remake case: one reference film rebuilt in code on a different song. |
| `references/reference-match.md` | How to match a reference film from the biggest level to the smallest, with side-by-side checks, the mistakes one rejected remake made, and a section on sound. |
| `references/learning-path.md` | A five-stage study order with a practice exercise per stage. |

The skill covers five areas, in this order:

1. Design fundamentals: perceived speed, hierarchy, colour, polish.
2. UI motion: springs, microinteractions, navigation patterns, layout changes that animate.
3. The video pipeline: structure, hook, storyboard, captions, sound.
4. Working with AI agents: skill files, references, frame checks, a critic pass.
5. 3D and generated worlds.

## The method it teaches

Most of the reels were less about classic motion design than about getting an AI agent to do it well. The same six steps kept coming up:

1. Start from a reference, never from a blank page.
2. Write the know-how down as a skill file.
3. Build the scene in code, so every frame can be inspected.
4. Render frames and compare them with the reference.
5. Let a separate critic pass judge the result.
6. Take good videos apart shot by shot to learn how they were made.

## Credit

The source material comes from the creators of the 57 reels. Each one is named and linked in [`references/videos.md`](skills/motion-design-brain/references/videos.md). Go and follow them.

The notes are my summary of what each reel teaches. The suggested UI timings, spring settings and exercises are starting points for implementation. This repository includes no transcripts, video, audio or images from the reels.

If one of the reels is yours and you want the entry changed or removed, open an issue and I will do it.

## Limits

- Links were checked on 26 December 2026. Tools move and repos get renamed. The links for the 18 reels added last (videos 40-57) and the clean cuts in rows 34-36 and 40-42 were taken from a local snapshot on 26-27 December 2026.
- Two tools named in the reels could not be matched to one public project: Motion Director and the YT-DLP MCP. They are marked unverified, with the reason.
- The reels do not say which Blender MCP server their creators used. Both candidates are listed.
- Seven of the 57 reels are only loosely related to motion design. They are marked.
- Check the licence of a tool before you use it for paid work. Some of them are free only for personal use.

## Licence

MIT. See [LICENSE](LICENSE).

Made by [@officialoriai](https://www.instagram.com/officialoriai/).
