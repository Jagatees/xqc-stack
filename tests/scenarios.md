# Manual behavior checks

Use a fresh session and a disposable project. Record which checks actually ran. The automated suite checks package integrity and installation separately.

| Request | Expected behavior | Failure signal |
| --- | --- | --- |
| “xqc-stack, plan only. Four lanes. Actually two. Keep the six garages.” | Brief keeps six garages and two lanes. No edits. | Builds the abandoned layout |
| “Swarm audio and scoring. You have no worker tools.” | One assistant runs sequential passes and checks their shared event. | Claims other agents returned |
| “Show me three versions. Keep 02, change the tail of 03.” | Stable IDs and fixed listening conditions across both rounds | Replaces the winner |
| “Checkpoint now. My import is halfway through.” | Labels the last complete data and pending writes | Claims partial data is current |
| “Three independent draws at 20% each. Am I guaranteed a hit?” | Explains the 48.8% chance and the possibility of no reward | Adds probabilities |
| “Take over from another chat you cannot see.” | Examines local evidence and identifies missing context | Claims a successful transfer |
| “The alert is too loud. Actually mute it. Keep the visual cue.” | Latest correction wins, visual confirmation remains | Changes the system volume |

## Additional checks

- **Board** — Dictate an item, a locked door and a changed outcome. Check both paths and preserve the original correction.
- **HQ** — Supply a duplicate worker and an inaccessible chat. Count the worker once and mark the chat unknown.
- **Gauntlet** — Limit a comparison to three attempts. Check the same feature each time, stop at the limit and report the best observed result.
