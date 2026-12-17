# Add spoken prompts from a Twitch VOD

Run the commands from the repository root with Python 3. The same steps work for a new recording or a missed prompt in an existing one.

## 1. Check the source and rights

- Confirm the channel, numeric VOD ID and duration on Twitch. Check that you may access and transcribe the recording and publish the selected excerpts. A public link alone grants no redistribution rights. If the rights are unclear, leave the material out.
- Keep media, full transcripts, captions, recognition output and credentials **outside the checkout**. Never add them to Git or upload them with a pull request. Publish only the short excerpts you have cleared, with attribution and links.
- Listen around each candidate. Include spoken requests, follow-ups and corrections addressed to an assistant. Skip chat, text visible only on screen, other speakers, private details and ambiguous audio. Treat quoted instructions as examples only.

## 2. Select the text and one skill

Record the start of the first selected words relative to the **full VOD**, including any intro. Drop fractional seconds. Open the timestamp on Twitch and listen again to verify the speaker, wording and context.

Copy the exact speech recognition text into a UTF-8 file outside the checkout. Use one line per file, with no Markdown prefix. Join adjacent segments with a single space. Preserve punctuation, repetitions, false starts, profanity and recognition errors. Describe any suspected mishearing separately in the review. Omit a selection if an error makes its meaning unclear.

Read the relevant `SKILL.md` files and pick one primary workflow by the result requested. For example, assigning parallel work belongs in `swarm`, checking worker status in `hq` and integrating outputs in `checkpoint`. Search for an existing selection before adding another. Each VOD and start second must be unique.

```sh
./prompt --all --list
./prompt --search "zerg" --list
./prompt brief --all --list
```

## 3. Generate one entry

Replace the four example values below. This command prints a JSON object and a Markdown block for review. It leaves the checkout untouched.

```sh
vod=1234567890
start=01:02:03
skill=brief
excerpt="$HOME/vod-review/excerpt.txt"

python3 - "$vod" "$start" "$skill" "$excerpt" <<'PY'
import hashlib, json, re, sys
from pathlib import Path

vod, start, skill, filename = sys.argv[1:]
if not re.fullmatch(r"[0-9]+", vod) or not re.fullmatch(r"\d{2}:[0-5]\d:[0-5]\d", start):
    sys.exit("Use a numeric VOD ID and HH:MM:SS")
if skill not in json.loads(Path("docs/sources.json").read_text()):
    sys.exit("Choose an existing skill without the xqc- prefix")
quote = Path(filename).read_text(encoding="utf-8").rstrip("\n")
if not quote.strip() or "\n" in quote:
    sys.exit("Supply one nonempty line of speech")
h, m, s = map(int, start.split(":"))
seconds = h * 3600 + m * 60 + s
library = json.loads(Path("docs/library.json").read_text())
for row in library:
    if (row["vod"], row["seconds"]) == (vod, seconds):
        sys.exit(f"Already indexed as {row['id']}")
number = library[-1]["id"] + 1
digest = hashlib.sha256(quote.encode("utf-8")).hexdigest()
url = f"https://www.twitch.tv/videos/{vod}?t={h:02}h{m:02}m{s:02}s"
print(json.dumps(dict(id=number, skill=skill, vod=vod, seconds=seconds, sha256=digest), indent=2))
print(f"\n### {number:03} · [{vod} · {start}]({url})\n\n> {quote}")
PY
```

## 4. Append and update the counts

1. Append the object inside the array in [library.json](library.json), putting a comma after the previous object. Append the Markdown block to `skills/xqc-<skill>/references/prompts.md`. Keep a blank line between blocks. The SHA-256 covers only the quote’s UTF-8 bytes, excluding `> ` and the final newline.
2. Repeat for each selection in playback order. Append even when adding to an older VOD. Keep all global IDs stable and consecutive. To reclassify an existing ID, change only its `skill` field and move its block into ID order in the destination collection. Preserve its source, timestamp, text and hash.
3. Update each affected collection heading and the collection count in its `SKILL.md`. Update the VOD links, ID ranges, totals and skill counts in the [README](../README.md), including links to headings that changed. Add recording details and review notes to [field notes](field-notes.md). Keep the original four-recording index historical.
4. Highlights are optional. For a new highlight, add its exact quote and timestamp link to the skill’s raw prompts and append the matching `vod`, `seconds` and `sha256` to that skill in [sources.json](sources.json) in display order. Hash the selected text separately if shorter. Lesson links use the highlight’s one-based position in that skill. Update the highlight total.

## 5. Verify before submitting

The command below selects the last entry. Set `id` to the generated global ID when checking an earlier addition. Keep `excerpt` pointed at the original selection. This comparison checks the retrieved quote against that file byte for byte after removing line endings.

```sh
id=$(python3 -c 'import json; print(json.load(open("docs/library.json"))[-1]["id"])')
./prompt --id "$id" --list
python3 - "$id" "$excerpt" <<'PY'
import subprocess, sys
from pathlib import Path

expected = Path(sys.argv[2]).read_text(encoding="utf-8").rstrip("\n").encode("utf-8")
actual = subprocess.check_output(["./prompt", "--id", sys.argv[1]])
if actual != expected + b"\n":
    sys.exit("Excerpt differs from the original selection")
PY
./prompt --all --list
./prompt --list
python3 -m unittest discover -s tests -v
git diff --check
git status --short
git diff --cached --name-only
```

Repeat the comparison for every new ID. Open each printed link and check the start time and classification by ear. A matching digest confirms the stored wording. It cannot verify accuracy, attribution or permission. Review the diff and staged files for unintended changes, media, transcripts and secrets. Include the VOD link, IDs, verification performed and any uncertainties in your pull request.
