# Two games from four skills

Run either game from the repository root with Python 3. Both work offline with the standard library. Each file stands alone.

```sh
python3 examples/night_watch.py
python3 examples/fog_post.py
```

Press Enter after each choice. Add `--help` for the rules or pass a sequence of choices to replay a game. Each run starts fresh.

## [Night Watch](night_watch.py)

Keep Ada and Bo at a weather station for three nights. Use `1` and `2` for Ada’s food and water, `3` and `4` for Bo’s. Try pressing `1` and Enter three times. Only Ada’s food should change, from half to full to zero. Type `1234a` to draft half of everything with Ada on guard. Type `n` to commit or `q` to leave.

**The budget is exact.** Two people each need half a portion of both supplies per night. Two cold watches add one food in total. One dry watch adds half a water ration. That makes 4 food and 3.5 water. Ada already has half a food ration and Bo has half a water ration, leaving 3.5 food and 3 water to draw from stores.

```sh
python3 examples/night_watch.py 1234an 1234bn 11234an  # Survive all three nights
python3 examples/night_watch.py 1234an 1234n           # Leave night two unguarded
```

## [Fog Post](fog_post.py)

Get the mail from the wharf to the island in six moves. Follow the printed map by typing a neighboring place. A blocked action explains what you need and costs no time. Type `quit` to leave.

The [board](../skills/xqc-board/SKILL.md) links each item to a decision at the pier.

- **Chart** from the loft
  - Keep the mill’s cell to power the mail boat and use `launch`.
  - Without both items the boat stays moored.
- **Cell** from the mill
  - Use `tune` at the tower to spend the cell and call the ferry.
  - Return to the pier and use `ferry`. The ferry can sail without a chart.

```sh
python3 examples/fog_post.py loft wharf mill pier launch  # Boat, one move left
python3 examples/fog_post.py mill pier tower tune pier ferry  # Ferry, last move
python3 examples/fog_post.py loft pier tower pier mill pier  # Miss the tide
```

## Reproduce the workflow

1. Read the linked skills and look up the original excerpts by global ID, for example `./prompt --id 408`. The prompts below are new examples. The setting, costs and routes are design choices for these games.
2. In a fresh project, use the prompts for one game in order. With the [skills installed](../README.md#install-from-this-checkout), use `$xqc-…` in Codex or `/xqc-…` in Claude Code. You can also give a coding assistant the linked skill files and excerpts directly.
3. Compare the result with the replay commands above. To check the included games, run `python3 -m unittest discover -s tests -p 'test_examples.py' -v` from this checkout.

### Night Watch prompts

[Cook](../skills/xqc-cook/SKILL.md) · [408](../skills/xqc-cook/references/prompts.md) covers the ration controls.

> $xqc-cook Build Night Watch as one offline Python file. Start at the ration sheet. Keys 1 through 4 cycle food and water independently for Ada and Bo through half, full and zero. Show the draft and reserves. Use a or b to choose a guard, n to commit and q to quit. Accept the same keys as replay arguments.

[Balance](../skills/xqc-balance/SKILL.md) · [421](../skills/xqc-balance/references/prompts.md) gives the unguarded attack rule.

> $xqc-balance Run cold, dry and cold watches. Each person uses half of each supply nightly. The guard needs an extra half food in the cold or half water in the dry. Carry over leftovers. Ada starts with half food and Bo with half water. Set the smallest winning stock, allow edits on overspend and test a guaranteed attack on any unguarded night.

### Fog Post prompts

[Board](../skills/xqc-board/SKILL.md) · [451, 452 and 454](../skills/xqc-board/references/prompts.md) cover item branches, radio power and alternate endings.

> $xqc-board Sketch Fog Post. The wharf and pier each connect to the loft and mill. Only the pier connects to the tower. Item chart at the loft. Item cell at the mill. To deliver the mail, launch at the pier with both items or spend the cell to tune the tower radio and take the ferry from the pier. Show what happens when an item is missing.

[Checkpoint](../skills/xqc-checkpoint/SKILL.md) · [020 and 495](../skills/xqc-checkpoint/references/prompts.md) ask for a combined playable build.

> $xqc-checkpoint Turn the board into one offline Python game. Start at the wharf and show the map. Pick up each item once. Allow six moves including delivery. Charge only successful actions. Accept place names and action words interactively or as replay arguments. Run both endings and a missed tide, then show the commands.
