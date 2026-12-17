import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {p.parent.name: p.parent for p in (ROOT / "skills").glob("*/SKILL.md")}


class StackTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name) / "home with spaces"
        self.env = dict(os.environ, CODEX_HOME=str(self.home / "codex"),
                        CLAUDE_CONFIG_DIR=str(self.home / "claude"))

    def setup_command(self, *args, host="both", success=True):
        result = subprocess.run([ROOT / "setup", "--host", host, *args],
                                env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result

    def copy_library(self):
        (self.home / "docs").mkdir(parents=True)
        for index in ("library.json", "sources.json"):
            shutil.copy2(ROOT / "docs" / index, self.home / "docs")
        shutil.copytree(ROOT / "skills", self.home / "skills")
        shutil.copy2(ROOT / "prompt", self.home)
        return self.home / "docs/library.json"

    def test_dry_run(self):
        self.setup_command("--dry-run")
        self.assertFalse(self.home.exists())

    def test_installed_router_and_uninstall(self):
        self.setup_command()
        self.setup_command()
        for host in ["codex", "claude"]:
            dest = self.home / host / "skills"
            self.assertEqual(set(p.name for p in dest.iterdir()), set(SKILLS))
            router = dest / "xqc-stack"
            links = re.findall(r'\]\((\.\./[^)]+)\)', (router / "SKILL.md").read_text())
            self.assertEqual({(router / p).resolve() for p in links},
                             {v / "SKILL.md" for k, v in SKILLS.items() if k != "xqc-stack"})
            for name in SKILLS:
                self.assertTrue((dest / name / "references/prompts.md").is_file())
                self.assertIn(f"\nname: {name}\n", (dest / name / "SKILL.md").read_text())
        self.setup_command("--uninstall", host="claude")
        self.assertTrue((self.home / "codex/skills/xqc-stack").is_dir())
        self.setup_command("--uninstall")
        self.setup_command("--uninstall")
        self.assertEqual(list(self.home.glob("*/skills/*")), [])

    def test_conflict_preflight(self):
        owned = self.home / "codex/skills/xqc-swarm"
        owned.mkdir(parents=True)
        self.setup_command(success=False)
        self.assertEqual(list(self.home.glob("*/skills/*")), [owned])
        self.setup_command("--uninstall")
        self.assertTrue(owned.is_dir())

    def test_foreign_link(self):
        target = self.home / "sandbox"
        target.mkdir(parents=True)
        other = target / "xqc-brief"
        other.symlink_to(target / "missing")
        self.setup_command("--target", target, host="claude", success=False)
        self.setup_command("--target", target, "--uninstall", host="claude")
        self.assertTrue(other.is_symlink())

    def test_source_index(self):
        rows = re.findall(r'^\| (\d+)–(\d+) \| [^|]+ \| (\S+) \|$',
                          (ROOT / "docs/field-notes.md").read_text(), re.M)
        self.assertEqual([i for a, b, _ in rows for i in range(int(a), int(b)+1)],
                         list(range(1, 213)))
        self.assertEqual({"xqc-" + name for _, _, name in rows}, set(SKILLS) - {"xqc-stack", "xqc-board", "xqc-gauntlet", "xqc-hq"})

    def test_prompts(self):
        results = subprocess.check_output([ROOT / "prompt", "--list"], text=True)
        self.assertEqual({"xqc-" + row.split()[0] for row in results.splitlines()}, set(SKILLS))
        result = subprocess.check_output([ROOT / "prompt", "xqc-juice", "4"], text=True)
        self.assertEqual(result, "A gunshot as it would sound in an office. High reverb, high powered, loud ass bang.\n")
        hq_count = sum(row.startswith("hq ") for row in results.splitlines())
        for number in ("0", "-1", str(hq_count + 1)):
            bad = subprocess.run([ROOT / "prompt", "hq", number], capture_output=True)
            self.assertNotEqual(bad.returncode, 0)
            self.assertFalse(bad.stdout)

    def test_full_library(self):
        output = subprocess.check_output([ROOT / "prompt", "--all", "--list"], text=True)
        entries = [line.split() for line in output.splitlines()]
        self.assertGreaterEqual(len(entries), 515, "Keep all original IDs 001–515")
        self.assertEqual([int(row[0]) for row in entries], list(range(1, len(entries) + 1)))
        self.assertEqual({"xqc-" + row[1] for row in entries}, set(SKILLS))
        self.assertEqual(len({row[2] for row in entries}), len(entries))
        excerpt = subprocess.check_output([ROOT / "prompt", "--id", "230"], text=True)
        self.assertIn("when I say when I say", excerpt)
        skill = next(row[1] for row in entries if row[0] == "230")
        matches = subprocess.check_output(
            [ROOT / "prompt", skill, "--search", "ZERG", "--list"], text=True)
        self.assertIn(f"230 {skill} ", matches)
        self.assertTrue(all(line.split()[1] == skill for line in matches.splitlines()))
        for name, folder in SKILLS.items():
            self.assertIn("](references/prompts.md)", (folder / "SKILL.md").read_text())

    def test_append_vod(self):
        index = self.copy_library()
        library = json.loads(index.read_text())
        number = len(library) + 1
        vod = str(max(int(row["vod"]) for row in library) + 1)
        quote = "Start, start with a café."
        library.append({"id": number, "skill": "brief", "vod": vod, "seconds": 3723,
                        "sha256": hashlib.sha256(quote.encode()).hexdigest()})
        index.write_text(json.dumps(library))
        path = self.home / "skills/xqc-brief/references/prompts.md"
        with path.open("a") as collection:
            collection.write(f"\n### {number:03} · [{vod} · 01:02:03]"
                             f"(https://www.twitch.tv/videos/{vod}?t=01h02m03s)\n\n> {quote}\n")
        result = subprocess.check_output([self.home / "prompt", "--id", str(number)], text=True)
        self.assertEqual(result, quote + "\n")

    def test_invalid_library_index(self):
        index = self.copy_library()
        library = json.loads(index.read_text())
        first = library[0]
        for change, message in [
            ({"id": len(library) + 1}, "library ID"),
            ({"id": len(library) - 1}, "library ID"),
            ({"vod": first["vod"], "seconds": first["seconds"]}, "Duplicate source"),
            ({"seconds": -1}, "Invalid VOD or timestamp"),
            ({"seconds": 1.5}, "Invalid VOD or timestamp"),
            ({"vod": "unknown"}, "Invalid VOD or timestamp"),
        ]:
            with self.subTest(change=change):
                index.write_text(json.dumps(library[:-1] + [dict(library[-1], **change)]))
                result = subprocess.run([self.home / "prompt", "--id", "1"],
                                        capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(result.stdout)
                self.assertIn(message, result.stderr)

    def test_library_tampering(self):
        index = self.copy_library()
        skill = next(row["skill"] for row in json.loads(index.read_text()) if row["id"] == 230)
        path = self.home / f"skills/xqc-{skill}/references/prompts.md"
        before, heading, after = path.read_text().partition("### 230 · ")
        path.write_text(before + heading + after.replace("when I say when I say", "when I say", 1))
        result = subprocess.run([self.home / "prompt", "--all"], capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(result.stdout)
        self.assertIn(b"excerpt 230", result.stderr)

    def test_lesson_sources(self):
        for name in SKILLS:
            text = (ROOT / "skills" / name / "SKILL.md").read_text()
            sources = re.findall(r'^\[\d+ · (.*?)\]\((.*?)\)', text, re.M)
            notes = re.findall(r'\[Prompt (\d+) · (.*?)\]\((.*?)\)', text)
            self.assertTrue(notes, name)
            for number, stamp, url in notes:
                self.assertGreater(int(number), 0)
                self.assertEqual(sources[int(number)-1], (stamp, url), name)

    def test_changed_quote_rejected(self):
        self.copy_library()
        skill = self.home / "skills/xqc-swarm/SKILL.md"
        skill.write_text(skill.read_text().replace("mega swarm this", "swarm this"))
        result = subprocess.run([self.home / "prompt", "swarm", "--list"], capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"Check the original source", result.stderr)
