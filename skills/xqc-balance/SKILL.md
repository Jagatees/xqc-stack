---
name: xqc-balance
description: Check xqc-stack progression, economy, rarity, pacing or difficulty using measured values and explicit assumptions.
---

# Fix the math

Translate “too grindy” into a target a player can experience. Examples include time to first upgrade, chance of a worthwhile find per trip and the cost of one failure.

1. Locate the real tables and code. Trace units, rounding, caps, rerolls, cooldowns and whether draws are independent. Separate displayed numbers from behavior such as movement speed.
2. Walk a new, middle and advanced player through the same action. Show the current result before tuning. Include an unlucky run as well as the average.
3. Identify the smallest lever that changes the complaint. Protect meaningful early surprises and keep higher tiers worthwhile. If the goal is ambiguous, propose a target and label it as a hypothesis.
4. Recompute after the change. Check boundaries, zero income, duplicate awards and whether a player can afford the next required step. Use a seeded simulation for dependent outcomes when an exact calculation is impractical.
5. Return the before and after, assumptions and a short playtest. Distinguish estimates from observed sessions.

## Example

Three independent crates at 20% each yield a 48.8% chance of at least one hit per trip, from 1 − 0.8³. A guaranteed hit every fourth trip changes the model. Test that counter explicitly, including reconnects.
