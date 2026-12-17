# xqc-stack

A fan project for making things the way xQc prompts on stream. The 13 skills for Codex and Claude Code use 515 spoken excerpts from six Twitch recordings.

Each skill opens with unedited machine transcripts. Our short notes link back to the exact prompts behind them. The stack borrows its layout from pstack and gstack. The examples and lessons come from the streams.

> [!WARNING]
> **Swarm at your own risk.** If you tell 20 agents to cook and they burn through your entire token budget, that’s between you and the swarm. I’m not responsible for what happens when you use these skills. Back up your work, set spending limits, and review changes before you run them.

## Source VODs

We built xqc-stack from these six xQc streams. Each link opens the full VOD on Twitch. For a specific prompt, follow the timestamp in the [skill collections](#browse-all-515-excerpts).

| Twitch VOD | Excerpt IDs | Spoken excerpts |
| --- | --- | ---: |
| [xQc · 2955176565](https://www.twitch.tv/videos/2955176565) | 001–025 | 25 |
| [xQc · 2956082200](https://www.twitch.tv/videos/2956082200) | 026–154 | 129 |
| [xQc · 2954257006](https://www.twitch.tv/videos/2954257006) | 155–190 | 36 |
| [xQc · 2953199074](https://www.twitch.tv/videos/2953199074) | 191–212 | 22 |
| [xQc · 2957890644](https://www.twitch.tv/videos/2957890644) | 213–401 | 189 |
| [xQc · 2959784436](https://www.twitch.tv/videos/2959784436) | 402–515 | 114 |
| **Total** | | **515** |

Twitch recordings can expire. The VOD IDs and timestamps remain in the [library index](docs/library.json).

## Read the original prompts

All 515 excerpts are available inside the 13 skills. Each has one primary skill and a global ID. The 48 highlights at the top of the skill files are shorter selections from this collection. If a prompt covers several tasks, search across skills.

Run these from the checkout with Python 3. No installation needed.

```sh
./prompt --all --list             # Browse IDs 001–515
./prompt --id 230                 # Print only the original excerpt
./prompt swarm --all              # Read the full swarm collection
./prompt --search "zerg" --list   # Find a phrase across skills
./prompt --list                   # Browse the 48 highlights
./prompt swarm 3                  # Third swarm highlight
```

For example, `./prompt gauntlet 1` prints

> Okay, in another chat, um, I want you to work on a uh the tennis uh paddles themselves. One red, one blue. Gauntlet loop uh until as close to reference model as possible in blender.

We keep repetitions, profanity, false starts and recognition errors. Timestamps are approximate. Use the audio to check uncertain words. The [library index](docs/library.json) and [highlight index](docs/sources.json) record each excerpt’s timestamp and SHA-256 digest so the command can detect accidental edits.

## Browse all 515 excerpts

| Skill | Excerpts |
| --- | ---: |
| [xqc-balance](skills/xqc-balance/references/prompts.md) | 19 |
| [xqc-board](skills/xqc-board/references/prompts.md) | 11 |
| [xqc-brief](skills/xqc-brief/references/prompts.md) | 46 |
| [xqc-checkpoint](skills/xqc-checkpoint/references/prompts.md) | 67 |
| [xqc-cook](skills/xqc-cook/references/prompts.md) | 71 |
| [xqc-gauntlet](skills/xqc-gauntlet/references/prompts.md) | 19 |
| [xqc-handoff](skills/xqc-handoff/references/prompts.md) | 23 |
| [xqc-hq](skills/xqc-hq/references/prompts.md) | 16 |
| [xqc-juice](skills/xqc-juice/references/prompts.md) | 49 |
| [xqc-lineup](skills/xqc-lineup/references/prompts.md) | 34 |
| [xqc-playtest](skills/xqc-playtest/references/prompts.md) | 83 |
| [xqc-stack](skills/xqc-stack/references/prompts.md) | 7 |
| [xqc-swarm](skills/xqc-swarm/references/prompts.md) | 70 |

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
