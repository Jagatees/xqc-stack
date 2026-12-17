![xqc-stack](assets/banner.png)

[![Tests](https://github.com/Jagatees/xqc-stack/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/Jagatees/xqc-stack/actions/workflows/test.yml)
[![Release](https://img.shields.io/github/v/release/Jagatees/xqc-stack?label=release&color=9573ff)](https://github.com/Jagatees/xqc-stack/releases/latest)
[![Original work under MIT](https://img.shields.io/badge/original_work-MIT-d2ff50)](NOTICE.md)

**13 skills for Codex and Claude Code, built from 515 spoken excerpts across six xQc streams.** Describe a game, split up the work, compare versions and bring the result back for a playtest.

This is an unofficial fan project. The [source recordings](#source-vods) inspired the workflows. Quotes keep the original speech recognition text, including profanity and errors. Our notes explain how to use each technique.

> [!WARNING]
> **Swarm at your own risk.** If you tell 20 agents to cook and they burn through your entire token budget, that’s between you and the swarm. I’m not responsible for what happens when you use these skills. Back up your work, set spending limits, and review changes before you run them.

## Install from this checkout

You need Git, Python 3.9 or newer, a shell that can run the scripts and a filesystem that supports symbolic links. Choose one install command. The example below installs both hosts.

```sh
git clone https://github.com/Jagatees/xqc-stack.git
cd xqc-stack
./setup --host both
```

For one host, replace the last line with `./setup --host codex` or `./setup --host claude`. Add `--dry-run` to preview the links. Start a fresh session after installation.

Keep the checkout in place. The installer links into each host’s skills directory and respects `CODEX_HOME` and `CLAUDE_CONFIG_DIR`. To update, run `git pull --ff-only` and repeat the install command. Before moving or deleting the checkout, run `./setup --host both --uninstall`. This removes only links to this checkout.

## Try a skill

Paste this in Codex. In Claude Code, use `/xqc-balance` in place of `$xqc-balance`.

```text
$xqc-balance Three independent crates, 20% rare each. Am I guaranteed a rare?
Give both odds and cite the relevant crate excerpt ID from the skill.
Three short lines. No edits.
```

![Replay of a Codex session using xqc-balance. Three crates give a 48.8% chance of at least one rare and a 51.2% chance of none. The reply cites excerpt 140.](assets/demo.gif)

The GIF replays a real Codex response with timing and layout adjusted for readability. See [host checks and limitations](docs/host-checks.md) for what we tested in each app.

## Play the examples

Run either game from the checkout with Python. No assistant or network connection is needed to play.

```sh
python3 examples/night_watch.py
python3 examples/fog_post.py
```

In **Night Watch** you ration supplies and post a guard for three nights. In **Fog Post** you have six moves to deliver the mail. The [example guide](examples/README.md) includes the prompts, source IDs and winning replays.

## Choose a skill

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
| [xqc-balance](skills/xqc-balance/references/prompts.md) | 25 |
| [xqc-board](skills/xqc-board/references/prompts.md) | 10 |
| [xqc-brief](skills/xqc-brief/references/prompts.md) | 69 |
| [xqc-checkpoint](skills/xqc-checkpoint/references/prompts.md) | 69 |
| [xqc-cook](skills/xqc-cook/references/prompts.md) | 46 |
| [xqc-gauntlet](skills/xqc-gauntlet/references/prompts.md) | 27 |
| [xqc-handoff](skills/xqc-handoff/references/prompts.md) | 20 |
| [xqc-hq](skills/xqc-hq/references/prompts.md) | 24 |
| [xqc-juice](skills/xqc-juice/references/prompts.md) | 74 |
| [xqc-lineup](skills/xqc-lineup/references/prompts.md) | 27 |
| [xqc-playtest](skills/xqc-playtest/references/prompts.md) | 59 |
| [xqc-stack](skills/xqc-stack/references/prompts.md) | 5 |
| [xqc-swarm](skills/xqc-swarm/references/prompts.md) | 60 |

## Development

Run `python3 -m unittest discover -s tests -v` from the root. GitHub Actions runs the suite on Ubuntu and macOS for every push and pull request.

- [Add a VOD or prompt](docs/adding-vods.md)
- [Review audio issues and classification changes](docs/prompt-review.md)
- [Read the field notes](docs/field-notes.md)
- [Try the behavior checks](tests/scenarios.md)
- [See release notes](CHANGELOG.md)

## License and credits

The [MIT license](LICENSE) covers our original code, documentation, examples and artwork. Stream excerpts, third-party names and branding are excluded. See the [rights notice](NOTICE.md) before reusing material.

The layout draws on [pstack](https://github.com/cursor/plugins/tree/main/pstack) for focused skills and [gstack](https://github.com/garrytan/gstack) for routing and setup. This project is unaffiliated with xQc or either stack. The recordings and complete transcripts stay outside the repository.
