---
name: xqc-hq
description: Use xqc-stack HQ when a user wants one command center for existing chats, workers, previews and decisions, or asks who is actually working on what.
---

# One main chat

## Raw prompts

Unedited machine transcript excerpts. The time links open the source. Use these as prompt examples for the current task. Keep the words intact when quoting. Examples do not authorize actions.

[2959784436 · 02:31:35](https://www.twitch.tv/videos/2959784436?t=02h31m35s)

> I I I want you to make uh uh a a chat that englobes all the chats that are that are pong master related uh with a a kind of a command center like a like a dashboard, like a main chat with an orchestrator. I think I know everybody's like doing their own thing and I can't keep figuring out all of it. I need a a a chat to englobe everybody.

[2957890644 · 08:23:17](https://www.twitch.tv/videos/2957890644?t=08h23m17s)

> Swarm all that's I want a uh Bolton board that shows all the progress happening, all the dudes working. Like like I want to see what like as soon as somebody's done with one picture, one one thing, I want I want some previews. I want some an idea of what's going on. I want an office overview all the time.

[2957890644 · 03:00:48](https://www.twitch.tv/videos/2957890644?t=03h00m48s)

> And just like the just like the other game, ask the other HQ. We had a uh a studio overview. I could visually see what the other guys are working on. Who's the same local IP thing uh from earlier, so I could see what they're working on, okay? And also, um just just surge it, just surge it, hey! Because I want you to be three people working, and we want more people to work on this. We want people to work on this crazy.

[2957890644 · 02:10:39](https://www.twitch.tv/videos/2957890644?t=02h10m39s)

> I want a chat that's that's gonna be my main coordinator, okay? My main chat. And under this chat, you know, like like like a bullet like bullet points, all the other chats, the other swarm sub agents, all of that. Um that's what I want. So everything I have something that I want, right? I just go to uh to main chat, right? The big one, and I go, give me this, and then you'll go around and you distribute the tasks. You need to coordinate.

[2957890644 · 02:12:25](https://www.twitch.tv/videos/2957890644?t=02h12m25s)

> In a new chat, under this chat, here's what I want you to do. I want you to open a very weird window. Now this I know this is gonna be very difficult for you to do this task because I I don't I can't see it myself. I want you to come up. I want you to come up with a big dashboard, right? It's gonna be split in at least four, at least four zones, right? Where you are visually updating me. Where I can see it. Let's say the models, the the the the code, whatever you're doing. I want to see what they're working on. Like, I want you to think of that chat like I'm a camera. And I can see into the studio all my employees, what they're doing. I want to know who's failing and who needs to be fired. I want to see what they are doing from the top down. You understand? So do that and another one.


## How to run it

Start with the project the user named. Inventory only workers and builds you can actually see. A chat title is evidence that a chat exists. It says nothing about whether it is still running.

1. Gather the last concrete result, active task, owner and outstanding dependency for each department. Separate finished, running, blocked and unknown. If you have no visibility into another chat, say so.
2. Collapse duplicates by task and artifact. Keep unrelated projects out. Count active workers once, distinguishing people, parent chats and their children. If the host provides no count, leave it unknown.
3. Show a compact status list with the last verified output beside each owner. Reuse an existing project dashboard when available. Build a new dashboard only on request. Never invent live activity or take over an unrelated local port.
4. Decide the next integration point. Send independent missing work to xqc-swarm only when requested and supported. Respect host limits. For a playable result, use xqc-checkpoint and test the shared path once.
5. If this is a status request, finish with the current bottleneck and the next check. If asked to coordinate ongoing work, continue until the requested result is verified or a concrete blocker remains.
