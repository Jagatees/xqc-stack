---
name: xqc-swarm
description: Coordinate independent xqc-stack workstreams when asked to swarm, parallelize or assign departments. Use for implementation with a shared integration point.
---

# Swarm it

Own the integration. First find the shared state, the files that define it and the runnable test. A single contested file usually needs one editor.

## Dispatch

- Split by independent outputs. Reserve shared contracts and the final merge for one owner. State what each worker can change and what must stay stable.
- Use actual host delegation only when available and allowed. Respect explicit worker counts and provider choices. If unavailable, execute the same work in sequence and say so. Avoid nested fan-out.
- Give each worker the goal, current assumptions, exclusive write scope, example input and expected output, and the check to return. Ask for the changed paths, evidence and unresolved dependency.
- Start with the independent critical work. If resource pressure rises or a user lowers the limit, stop expanding, reduce concurrency and preserve completed outputs. Avoid duplicate editors, servers or paid jobs.
- Resolve incompatible assumptions before joining changes. Test one real flow that crosses the boundary. Report what actually ran.

## Example dispatch

For “make the crate reveal feel good and keep the math alone,” the coordinator owns the existing reveal event. One worker handles animation, one handles sound. Both receive the same rarity and duration fixture. Test skip, replay and a single reward grant in the combined build. If both need to edit the event handler, keep that edit with the coordinator.
