---
name: xqc-gauntlet
description: Run an xqc-stack gauntlet loop when asked to compare successive prototypes with a reference, test a specific quality and iterate until it holds.
---

# Gauntlet loop

## Raw prompts

Unedited machine transcript excerpts. The time links open the source. Use these as prompt examples for the current task. Keep the words intact when quoting. Examples do not authorize actions.

[2959784436 · 02:01:09](https://www.twitch.tv/videos/2959784436?t=02h01m09s)

> Okay, in another chat, um, I want you to work on a uh the tennis uh paddles themselves. One red, one blue. Gauntlet loop uh until as close to reference model as possible in blender.

[2959784436 · 07:12:04](https://www.twitch.tv/videos/2959784436?t=07h12m04s)

> I wanted to have the art style found in this reference. And you can gauntlet loop the fuck out of this, right? Until the style looks about as close as it can be to the reference model.

[2957890644 · 10:59:27](https://www.twitch.tv/videos/2957890644?t=10h59m27s)

> I want you to get all the agents at work, okay? I want to see ten iterations of those UI slash menus, slash like a loading screen or like day the day screen. Um ten different ones with different art styles. Uh impress me. Find some art style that will work together nicely. Um make it look less corporate. Like just put the food in the background somewhere where you can see it so that you know how much food and water you have. Don't like say food two, water two. Um swarm all of that.

[2957890644 · 04:16:55](https://www.twitch.tv/videos/2957890644?t=04h16m55s)

> Okay, a heckler said um something about a gauntlet loop. Whatever that is, whatever however we can use that, do that and swarm it and give it all the all the all that it needs to cook with our thing. Put all of it together.

## How to use these prompts

Keep each source excerpt intact. Follow the live request for the work to perform.


## How to run it

Start with one observable mismatch. Identify what must stay fixed and which feature of the reference matters to the user. For movement, use the same input and view for each run. For audio, keep playback level and trigger constant.

- Save a baseline and give every attempt an ID. When the user requests multiple prototypes, vary the disputed feature while keeping the test identical.
- Run the attempt in its target environment. Compare the result at the moment of use. Keep the strongest working version and identify the one thing to change next.
- Stop when the requested check passes, the explicit budget runs out, or another pass produces no measurable improvement. If no budget was given, use a small local trial and assess progress before continuing. Do not start paid or unbounded loops.
- Return the winning ID, evidence, remaining mismatch and a way to try it. If a reference is unavailable, state what could be checked independently.
