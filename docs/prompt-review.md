# Prompt review · v0.1.0

We reviewed the primary skill for all 515 entries and moved 169 to a more relevant collection. For example, 154 concerns loot probabilities, 235 asks for a view of active work and 374 cuts the number of workers. The review kept all original IDs, timestamps, quote text and SHA-256 digests. One prompt can inform several skills.

## What we checked

We ran a second, local transcription of audio windows around every selection using Whisper base.en. We split long windows into overlapping pieces, producing 1,355 pieces across the six recordings. We compared the output with the original machine text, examined context around potential errors, and repeated selected checks with Whisper small.en. For the last two recordings we also consulted visible prompt text where available.

These are automated audio checks and editorial judgments. They cannot identify every speaker, recover muted passages or certify a word-for-word transcript. Adjacent windows sometimes include other speech. We kept screen text out of the library. The notes below flag cases that can change what a reader takes away.

## Read these with context

| IDs | Finding |
| --- | --- |
| 014, 026 | The opening line recurs across two recordings. The six-second audio windows align closely. Count them as two recorded excerpts of a likely repeated moment. |
| 055, 066, 158, 160, 185, 245, 261 | Large time gaps separate parts of the text. Avoid reading the entire entry as one uninterrupted instruction. |
| 068, 155, 174, 398, 418, 475, 479 | Commentary, a possible mock prompt, another voice or a retracted idea may be mixed in. Check the source before attributing a specific instruction. |
| 145 | The demand for collisions conflicts with the closing line about moving through objects. The audio passes did not resolve the negation. |
| 154 | A later pass picks up RNG in the discussion of crate rarity and pity rules. The original recognition is unreliable here. |
| 193, 214, 219, 243 | Split words and misheard terms affect the descriptions of coding, swarming, a model name and tile sizing. In 219 a second pass suggests Opus. |
| 267, 350, 453, 496 | Parts of the request are clipped or broken by a gap. For example, the audio after 267 continues the warning about displaying private details on stream. |
| 339 | The earlier instruction discourages repeated attacks. The machine text later permits them, while the visible prompt restricts them. Check the intended rule before implementing it. |
| 347 | The follow-up transcription suggests a swarm request. The agent count is unclear. Never infer a worker limit from this line. |
| 473, 474 | Recognition obscures frame rate, resolution and the requested scene. Use the recording to check technical specifications. |

## Check an entry

Run `./prompt --id 339 --list` to get the source URL and `./prompt --id 339` to read the original selection. The first timestamp can precede the passage in question. Listen beyond the excerpt if the sentence sounds incomplete.

See the [source list](../README.md#source-vods), [original grouping](field-notes.md), [contribution instructions](adding-vods.md) and [rights notice](../NOTICE.md).
