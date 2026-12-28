"""Check skill frontmatter and every relative link. Standard library only."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted((ROOT / "Skills").glob("*/SKILL.md"))


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(line.split(": ", 1) for line in match[1].splitlines()) if match else {}


class SkillFormat(unittest.TestCase):
    def test_every_skill_folder_has_valid_frontmatter(self):
        folders = [path for path in (ROOT / "Skills").iterdir() if path.is_dir()]
        self.assertEqual({path.parent for path in SKILLS}, set(folders))
        for path in SKILLS:
            fields = frontmatter(path.read_text(encoding="utf-8"))
            self.assertRegex(fields.get("name", ""), r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertLessEqual(len(fields["name"]), 64)
            self.assertTrue(0 < len(fields.get("description", "")) <= 1024)

    def test_relative_links_and_named_folders_exist(self):
        for path in ROOT.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)#]+)", text):
                if "://" not in target:
                    self.assertTrue((path.parent / target).exists(), f"{path.name}: {target}")
        for folder in re.findall(r"`(Skills/[^`]+/)`", (ROOT / "README.md").read_text(encoding="utf-8")):
            if "MySkill" not in folder:
                self.assertTrue((ROOT / folder).is_dir(), folder)

    def test_references_are_linked_from_the_skill(self):
        for path in SKILLS:
            text = path.read_text(encoding="utf-8")
            for reference in (path.parent / "reference").glob("*.md"):
                self.assertIn(f"(reference/{reference.name})", text)


if __name__ == "__main__":
    unittest.main()
