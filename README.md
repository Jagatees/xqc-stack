# xqc-stack

**Describe the whole thing. Build one playable loop. Swarm the parts. Bring it back for a test.**

Ten local skills for Codex and Claude Code, distilled from 212 spoken prompt excerpts across four xQc recordings. One router picks the next move. Nine focused commands handle the work. The skills work with a single assistant and can use real parallel workers when the host supports them.

> “I want six garages. Forget the fancy platform. Just park in the square, unload once, and let me try it.”

A useful first build has one working route and a second attempt that proves you cannot unload twice. The rest of the garage can wait.

## Install from this checkout

Requires Python 3 and a filesystem that supports symbolic links. Run from the repository root.

```sh
./setup --host codex --dry-run
./setup --host codex
# Or choose one of these
./setup --host claude
./setup --host both
```

Start a fresh session after installation. The installer links the skill folders into the selected host's skills directory. It respects CODEX_HOME and CLAUDE_CONFIG_DIR. Keep this checkout in place. To remove links made by this checkout, run `./setup --host both --uninstall` before moving it. Existing unrelated skills are left alone.

## Start here

In Codex, type `$xqc-stack` followed by your task. In Claude Code, type `/xqc-stack`. Replace the name with any command below to go directly to that workflow.

```text
$xqc-stack Build the shortest working path from recording a clip to replaying it.
Keep the current editor. No account system. Let me test it locally.
```

| Command | Use it when you say… | What you get |
| --- | --- | --- |
| [xqc-stack](skills/xqc-stack/SKILL.md) | Where do we start? | The next relevant workflow |
| [xqc-brief](skills/xqc-brief/SKILL.md) | Let me give you the context | A sequence, corrections and first test |
| [xqc-cook](skills/xqc-cook/SKILL.md) | Get it playable | A working path and replay check |
| [xqc-swarm](skills/xqc-swarm/SKILL.md) | Put the teams on it | Independent tasks and one integrated result |
| [xqc-lineup](skills/xqc-lineup/SKILL.md) | Show me all the versions | Comparable candidates with stable IDs |
| [xqc-checkpoint](skills/xqc-checkpoint/SKILL.md) | Load it all into one place | A testable snapshot and outstanding work |
| [xqc-playtest](skills/xqc-playtest/SKILL.md) | I'll walk you through the problems | Reproduction steps and a replay of fixes |
| [xqc-juice](skills/xqc-juice/SKILL.md) | It feels flat | A focused pass on cues and timing |
| [xqc-balance](skills/xqc-balance/SKILL.md) | The numbers feel wrong | A checked progression model |
| [xqc-handoff](skills/xqc-handoff/SKILL.md) | Take over from the other chat | Current ownership and a verified next step |

## Try a session

```text
/xqc-brief I want a tiny delivery game. One bike, three stops. Actually,
start with one stop. Plan only. I want to see if returning is satisfying.

/xqc-cook Build that first trip locally. I should see the parcel leave
my basket and get paid once, even if I tap twice.

/xqc-swarm Split the bell sound and arrival animation. Leave payout alone.
Use one shared arrival event. Work sequentially if you are on your own.

/xqc-checkpoint Put both changes in one test build. Tell me where to start.

/xqc-playtest I ride in, the bell rings twice, and the basket still looks
full until I leave. Keep the animation. Fix it and ride the route again.
```

These are instructions for an existing coding assistant. They do not supply an agent runtime, connect external accounts or install game tooling. A checkpoint stays local unless you request publication.

## Development

Run `python3 -m unittest discover -s tests -v` for installer and package tests. See [field notes and the source index](docs/field-notes.md) and [behavior checks](tests/scenarios.md).

The layout draws on [pstack](https://github.com/cursor/plugins/tree/main/pstack) for focused skills and [gstack](https://github.com/garrytan/gstack) for routing and setup. This independent project is unaffiliated with xQc or either stack. The recordings and source transcript stay outside the repository.
