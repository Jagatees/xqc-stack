# xqc-stack

A fan project for making things the way xQc prompts on stream. The 13 skills for Codex and Claude Code include 48 spoken excerpts from six Twitch recordings.

Each skill opens with unedited machine transcripts. Our short notes link back to the exact prompts behind them. The stack borrows its layout from pstack and gstack. The examples and lessons come from the streams.

## Read the original prompts

Run these from the checkout with Python 3. No installation needed.

```sh
./prompt --list
./prompt swarm 3
./prompt gauntlet
```

The first command lists timestamps and short previews. The second prints one excerpt. The third prints all excerpts for that skill. For example, `./prompt gauntlet 1` prints

> Okay, in another chat, um, I want you to work on a uh the tennis uh paddles themselves. One red, one blue. Gauntlet loop uh until as close to reference model as possible in blender.

We keep repetitions, profanity, false starts and recognition errors. Timestamps are approximate. Use the audio to check uncertain words. The [source manifest](docs/sources.json) records each excerpt’s timestamp and SHA-256 digest so the command can detect accidental edits.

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

| Command | Task | What you get |
| --- | --- | --- |
| [xqc-stack](skills/xqc-stack/SKILL.md) | Choose a starting point | The next relevant workflow |
| [xqc-brief](skills/xqc-brief/SKILL.md) | Scope a brief | A sequence, corrections and first test |
| [xqc-cook](skills/xqc-cook/SKILL.md) | Build a prototype | A working path and replay check |
| [xqc-swarm](skills/xqc-swarm/SKILL.md) | Split independent work | Independent tasks and one integrated result |
| [xqc-lineup](skills/xqc-lineup/SKILL.md) | Compare versions | Comparable candidates with stable IDs |
| [xqc-checkpoint](skills/xqc-checkpoint/SKILL.md) | Combine work | A testable snapshot and outstanding work |
| [xqc-playtest](skills/xqc-playtest/SKILL.md) | Narrate a walkthrough | Reproduction steps and a replay of fixes |
| [xqc-juice](skills/xqc-juice/SKILL.md) | Tune game feel | A focused pass on cues and timing |
| [xqc-balance](skills/xqc-balance/SKILL.md) | Tune progression | A checked progression model |
| [xqc-handoff](skills/xqc-handoff/SKILL.md) | Transfer a project | Current ownership and a verified next step |
| [xqc-board](skills/xqc-board/SKILL.md) | Dictate items and events | A board with links and branching consequences |
| [xqc-hq](skills/xqc-hq/SKILL.md) | Check who is working | Active tasks, dependencies and verified results |
| [xqc-gauntlet](skills/xqc-gauntlet/SKILL.md) | Iterate toward a reference | Comparable attempts and a tested winner |

These are instructions for an existing coding assistant. They do not supply an agent runtime, connect external accounts or install game tooling. A checkpoint stays local unless you request publication.

## Development

Run `python3 -m unittest discover -s tests -v` for installer and package tests. See [field notes and the source index](docs/field-notes.md) and [behavior checks](tests/scenarios.md).

The layout draws on [pstack](https://github.com/cursor/plugins/tree/main/pstack) for focused skills and [gstack](https://github.com/garrytan/gstack) for routing and setup. This independent project is unaffiliated with xQc or either stack. The recordings and source transcript stay outside the repository.
