---
name: xqc-checkpoint
description: Consolidate ongoing work into a runnable xqc-stack checkpoint, pause at a consistent boundary or resume from a verified snapshot.
---

# Show me where we are

Interpret “checkpoint” as a request to inspect the current combined result. A local preview is sufficient unless the user asks for a particular destination.

- Identify the current revision, dirty paths and active work. A commit hash alone omits uncommitted edits. Use the host's task state to distinguish running, ready and blocked work.
- For a requested pause, let safe in-flight units finish unless the user asks for an immediate stop. For a live preview, isolate unfinished writes from the snapshot and list what it excludes.
- Combine compatible outputs into one local test surface. Keep the user's working changes intact. Avoid automatic commits, pushes, resets or publishing.
- Walk the shortest cross-feature path. Give a launch command or location, the expected visible result, what you verified and what remains outside the build.
- On resume, compare the snapshot with the current tree and worker state. Continue only missing work. Do not replay completed side effects.

## Example

A new cart view and pricing table are ready. The discount importer is still writing. Preview the cart against the last complete table, label the discount data stale, and try changing quantity. Resume with the import check before recalculating prices.
