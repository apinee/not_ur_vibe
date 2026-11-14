from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from package_skills import discover, package, validate_skill

# Bundled copies that must stay identical to the canonical framework files.
MIRRORS = {
    "learning-first-pair-programmer/references/behavior.md": "skills/learn/behavior.md",
    "learning-first-pair-programmer/references/analogies.md": "skills/learn/analogies.md",
    "learning-first-pair-programmer/references/onboarding.md": "skills/learn/onboarding.md",
    "learning-first-pair-programmer/references/state-templates.md": "skills/learn/state-templates.md",
    "learning-first-pair-programmer/scripts/reset_notes.py": "scripts/reset.py",
    "senior-code-review-gate/references/checklist.md": "skills/review/checklist.md",
    "senior-code-review-gate/references/security.md": "docs/SECURITY_GUIDELINES.md",
    "root-cause-bug-explainer/references/analogies.md": "skills/learn/analogies.md",
    "owasp-security-radar/references/analogies.md": "skills/learn/analogies.md",
    "owasp-security-radar/references/security.md": "docs/SECURITY_GUIDELINES.md",
}


class TestMarketplaceSkills(unittest.TestCase):
    def test_all_skills_valid(self):
        folders = discover()
        self.assertGreaterEqual(len(folders), 4)
        for folder in folders:
            self.assertEqual(validate_skill(folder), [], folder.name)

    def test_bundled_copies_match_source(self):
        for copy, source in MIRRORS.items():
            self.assertEqual(
                (ROOT / "marketplace-skills" / copy).read_bytes(),
                (ROOT / source).read_bytes(),
                f"{copy} drifted from {source}; re-copy it",
            )

    def test_link_escaping_skill_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "bad-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: bad-skill\ndescription: x\n---\nSee [x](../../AGENTS.md)\n",
                encoding="utf-8",
            )
            self.assertTrue(any("links outside" in p for p in validate_skill(skill)))

    def test_package_puts_folder_at_zip_root(self):
        folder = discover()[0]
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(package(folder, Path(tmp))) as zf:
                names = zf.namelist()
        self.assertIn(f"{folder.name}/SKILL.md", names)
        self.assertTrue(all(n.startswith(f"{folder.name}/") for n in names))


if __name__ == "__main__":
    unittest.main()
