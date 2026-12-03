import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import global_skills as skills


class GlobalSkillsTests(unittest.TestCase):
    def test_preview_does_not_write(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / "global"
            result = skills.install_plan(dest, include_snapshot=True)
            self.assertEqual(len(result), 78)
            self.assertTrue(all(r["status"] == "WOULD_COPY" for r in result))
            self.assertFalse(dest.exists())

    def test_install_and_preserve_existing(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / "global"
            existing = dest / "frontend-design-master"
            existing.mkdir(parents=True)
            original = existing / "SKILL.md"
            original.write_text("user-owned", encoding="utf-8")
            result = skills.install_plan(dest, apply=True, include_snapshot=True)
            self.assertEqual(sum(r["status"] == "COPIED_FOR_LOCAL_ACTIVATION" for r in result), 77)
            self.assertEqual(original.read_text(encoding="utf-8"), "user-owned")
            self.assertTrue((dest / "frontend-design" / "LICENSE.txt").is_file())
            refs = dest / "frontend-master-orchestrator" / "references"
            self.assertTrue((refs / "SKILLS_REGISTRY.json").is_file())
            again = skills.install_plan(dest, apply=True, include_snapshot=True)
            self.assertTrue(all(r["status"] == "SKIPPED_EXISTING" for r in again))

    def test_manifest_without_approval(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "review.json"
            p.write_text('{"skills":[{"approved_for_local_activation":false}]}', encoding="utf-8")
            self.assertEqual(skills.approved_reviews(p), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
