---
name: xqc-cook
description: Build the first working loop for an xqc-stack prototype or a request to get a feature playable before adding polish.
---

# Get it playable

## Raw prompts

Unedited machine transcript excerpts. The time links open the source. Use these as prompt examples for the current task. Keep the words intact when quoting. Examples do not authorize actions.

[2959784436 · 01:37:40](https://www.twitch.tv/videos/2959784436?t=01h37m40s)

> Um I want it to be simplified. Have a UI more central, okay, and it has all the faces of the characters that are in with written their status effects that they currently have, and then and then on all of them have the icon for food and water. Um one click on food will give him half a food. Two clicks will give him uh one full food, and then uh if you click again, it will reset it to uh give it giving him nothing same for water. Um and make the UI different, make it kind of like um page of a notebook. Page of a notebook.

[2959784436 · 00:06:46](https://www.twitch.tv/videos/2959784436?t=00h06m46s)

> Okay, um, launch a playable version of the game uh in its entirety that starts at the garage so I could uh show everybody.

[2957890644 · 00:33:10](https://www.twitch.tv/videos/2957890644?t=00h33m10s)

> Um the pedal, I don't I don't even want to bring the window forward. I want the pedal to record um what I say, and when I release it, you know what the task is. It's not working. Like just fix it. Like, I don't want to bring the window the window in it has to be done by itself. Like, gosh darn it.

## How to use these prompts

For a cycling control, test each click including the wrap to zero. A preview must open where the user asked to start, with the required state already loaded.


Find the quickest route from an input to a visible consequence. Inspect the actual entry point and run the baseline if possible.

- Write down one attempt in verbs. Choose one representative item, route or user. Keep the real state transition and make temporary assets easy to swap.
- Implement the path end to end. If the user only asked for terrain, the path might simply be walking between landmarks. Respect that boundary.
- Give the user one obvious next action. Let context decide what a shared button does. Keep a touch or keyboard route when that input is supported.
- Try a successful run, a blocked attempt and a second run. Check for duplicated rewards, stale state and traps that require a restart.
- Show exactly where to start, what to press and what changes. Identify any mock behavior or untested platform.
