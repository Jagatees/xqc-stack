---
name: xqc-swarm
description: Coordinate independent xqc-stack workstreams when asked to swarm, parallelize or assign departments. Use for implementation with a shared integration point.
---

# Swarm it

## Raw prompts

Unedited machine transcript excerpts. The time links open the source. Use these as prompt examples for the current task. Keep the words intact when quoting. Examples do not authorize actions.

[2955176565 · 05:19:22](https://www.twitch.tv/videos/2955176565?t=05h19m22s)

> When I say swarm, I mean open up a bunch of sub-agents and start macro testing this shit hard. Bunch of agents, bunch of guys. I want the the matrix style fucking robots like it's a bunch of clones.

[2959784436 · 01:53:05](https://www.twitch.tv/videos/2959784436?t=01h53m05s)

> Yeah, and make sure to swarm all of it. Make sure it's super swarmed. Uh agents working on all concepts, all part of it.

[2957890644 · 09:36:47](https://www.twitch.tv/videos/2957890644?t=09h36m47s)

> Slow down on the agents uh cut by half. Too many agents. Too many agents working cut by half, man.

[2957890644 · 01:59:10](https://www.twitch.tv/videos/2957890644?t=01h59m10s)

> Now, I want to come up with I want to come up with a new word between me and you, okay? Now, swarm is cool, it's like some cool buzzword people use these days. These people are living in the past. I am making something new. I wanna work with zerging. Now, zerging, when I say when I say I want you to zerg, it means you are doing uh swarming times 10. So whatever you that you're gonna do, whatever that you were you were going to do with uh swarming, when I say zergit, you 10x the efforts, okay? So that you know that I mean business on token smashing, okay? Now then work on this project and zerg it. Go.

[2957890644 · 01:13:11](https://www.twitch.tv/videos/2957890644?t=01h13m11s)

> Also, you need to mega swarm this. If you need to work with 20 sub agents, if you need to work with Elpus, with Claude, I don't care who you have to work with. Whatever you're gonna do, make it work. Swarm it. Uh um Zerg it mass distribute it. It it has to just work.

## How to use these prompts

If the user asks who is doing what, account for existing workers before dispatching more. Give the actual active count and the bottleneck. Use the HQ workflow for cross-team coordination.


Own the integration. First find the shared state, the files that define it and the runnable test. A single contested file usually needs one editor.

## Dispatch

- Split by independent outputs. Reserve shared contracts and the final merge for one owner. State what each worker can change and what must stay stable.
- Use actual host delegation only when available and allowed. Respect explicit worker counts and provider choices. If unavailable, execute the same work in sequence and say so. Avoid nested fan-out.
- Give each worker the goal, current assumptions, exclusive write scope, example input and expected output, and the check to return. Ask for the changed paths, evidence and unresolved dependency.
- Start with the independent critical work. If resource pressure rises or a user lowers the limit, stop expanding, reduce concurrency and preserve completed outputs. Avoid duplicate editors, servers or paid jobs.
- Resolve incompatible assumptions before joining changes. Test one real flow that crosses the boundary. Report what actually ran.
