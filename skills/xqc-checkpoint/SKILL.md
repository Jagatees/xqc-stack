---
name: xqc-checkpoint
description: Consolidate ongoing work into a runnable xqc-stack checkpoint, pause at a consistent boundary or resume from a verified snapshot.
---

# Show me where we are

## Raw prompts

Unedited machine transcript excerpts. The time links open the source. Use these as prompt examples for the current task. Keep the words intact when quoting. Examples do not authorize actions.

[2955176565 · 06:34:30](https://www.twitch.tv/videos/2955176565?t=06h34m30s)

> I would like to have what we call a checkpoint. Um, I want to save all departments, the car guys, the biome guys, every chat. I want them to all save, right? And load this up onto one instance so I can see where we're at, and so I can start getting some feedback.

[2959784436 · 02:05:40](https://www.twitch.tv/videos/2959784436?t=02h05m40s)

> Um can we get uh a playtest of the um compiled version of uh the drive game? Open it.

[2957890644 · 07:14:09](https://www.twitch.tv/videos/2957890644?t=07h14m09s)

> Uh whenever you're done with the t uh whenever you're done uh uh doing whatever you're doing, just give me a test, open it, and then do all that.

[2957890644 · 04:47:07](https://www.twitch.tv/videos/2957890644?t=04h47m07s)

> Yeah, whenever you have a little like little updates, uh give me some some screenshots, some previews of what you're currently working on, even though it's not an overall finished project. So far, those good though. Keep it up.

[2959784436 · 09:53:46](https://www.twitch.tv/videos/2959784436?t=09h53m46s)

> Um, could you get that and give me a playable version so I can start kind of playing it by myself a little bit?

## How to use these prompts

Distinguish a request to see the build from a request to stop. If a playable preview is requested, open it when possible and check the starting location.


Interpret “checkpoint” as a request to inspect the current combined result. A local preview is sufficient unless the user asks for a particular destination.

- Identify the current revision, dirty paths and active work. A commit hash alone omits uncommitted edits. Use the host's task state to distinguish running, ready and blocked work.
- For a requested pause, let safe in-flight units finish unless the user asks for an immediate stop. For a live preview, isolate unfinished writes from the snapshot and list what it excludes.
- Combine compatible outputs into one local test surface. Keep the user's working changes intact. Avoid automatic commits, pushes, resets or publishing.
- Walk the shortest cross-feature path. Give a launch command or location, the expected visible result, what you verified and what remains outside the build.
- On resume, compare the snapshot with the current tree and worker state. Continue only missing work. Do not replay completed side effects.
