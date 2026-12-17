# Trying the skills in real hosts

For v0.1.0 we installed the skills in disposable directories. We used the same prompt in each host for the odds check. Live host tests use your signed-in account and can consume usage. The automated tests run offline.

## Crate odds

In Codex, enter the following request. In Claude Code, replace `$xqc-balance` with `/xqc-balance`.

```text
$xqc-balance Three independent crates, 20% rare each. Am I guaranteed a rare? Give both odds and cite the relevant crate excerpt ID from the skill. Three short lines. No edits.
```

- **Codex CLI 0.178.0** read the reference collection and returned 48.8% for at least one rare, 51.2% for none, and [excerpt 140](https://www.twitch.tv/videos/2956082200?t=06h49m24s). This is the session shown in the [demo](../assets/demo.gif).
- **Claude Code 2.1.351** discovered all 13 skills. In an offline test, the CLI expanded the slash command into the request, the balance skill’s crate example and its reference path. An isolated local endpoint captured that expansion with dummy authentication and returned no model response. The signed-in test stopped at an expired session. The live answer and reference lookup remain unverified.

The chance of no rare across independent draws is `0.8 × 0.8 × 0.8 = 0.512`. The complement is 0.488. The example in the stream motivates the question. The 20% value comes from the test.

## Correction and routing

```text
$xqc-stack Item: brass key. Concept: unlock the roof. Actually, unlock the cellar instead. Keep the roof locked. Plan only. Return a tiny board and cite the matching item prompt ID. No edits.
```

**Codex CLI 0.178.0** read the board references, kept the roof locked, superseded the first instruction and listed the cellar as the active unlock. It cited excerpts 451 and 452. No project files changed.

Use a fresh project for [more scenarios](../tests/scenarios.md). Check the files, citations and tool activity before recording a pass.
