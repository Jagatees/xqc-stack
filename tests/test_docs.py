"""Keep the installation guide, skill collections and citations in sync."""
from collections import Counter
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_collection_totals(self):
        rows = json.loads((ROOT / "docs/library.json").read_text())
        readme = (ROOT / "README.md").read_text()
        by_skill = Counter(row["skill"] for row in rows)
        by_vod = Counter(row["vod"] for row in rows)
        table = re.findall(r'^\| \[xqc-([\w-]+)\]\(skills/[^)]+/references/prompts.md\) \| (\d+) \|$',
                           readme, re.M)
        self.assertEqual({name: int(n) for name, n in table}, dict(by_skill))
        vods = re.findall(r'^\| \[xQc · (\d+)\]\(https://www.twitch.tv/videos/\1\) \| [^|]+ \| (\d+) \|$',
                          readme, re.M)
        self.assertEqual({vod: int(n) for vod, n in vods}, dict(by_vod))
        for name, count in by_skill.items():
            root = ROOT / "skills" / ("xqc-" + name)
            self.assertIn(f"({count} excerpts)", (root / "SKILL.md").read_text())
            self.assertIn(f"· {count} spoken excerpts",
                          (root / "references/prompts.md").read_text().splitlines()[0])

    def test_local_links(self):
        files = [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("examples/*.md"),
                 *ROOT.glob("skills/*/SKILL.md"), *ROOT.glob("skills/*/references/*.md")]
        for doc in files:
            prose = re.sub(r"^```.*?^```", "", doc.read_text(), flags=re.S | re.M)
            for line in prose.splitlines():
                if line.startswith("> "):
                    continue
                for url in re.findall(r'\]\(([^)]+)\)', line):
                    if url.startswith(("https://", "http://", "#")):
                        continue
                    self.assertTrue((doc.parent / url.split("#")[0]).is_file(),
                                    f"{doc.name} links to missing {url}")
