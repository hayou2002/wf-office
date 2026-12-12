from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class PptWorkflowContractTest(unittest.TestCase):
    def test_skill_points_to_oil_slide_and_ppt_reference(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("oil-slide", skill)
        self.assertIn("references/ppt.md", skill)
        self.assertIn("verification_ok", skill)
        self.assertIn("presentations", skill)

    def test_ppt_reference_keeps_the_main_gates(self) -> None:
        ppt = (ROOT / "references" / "ppt.md").read_text(encoding="utf-8")
        for required in (
            "extract_pptx.py",
            "measure_slide_layout.py",
            "deck_shell.py",
            "verify_deck.py",
            "verification_ok",
            "3:4",
            "9:16",
            "1:1",
            "presentations",
            "oil-ppt",
        ):
            self.assertIn(required, ppt)

    def test_sources_record_oil_slide_as_upstream_github_skill(self) -> None:
        sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
        entry = next(
            (item for item in sources["sources"] if item.get("name") == "oil-slide"),
            None,
        )
        self.assertIsNotNone(entry)
        assert entry is not None
        self.assertEqual(entry["mode"], "reference")
        self.assertEqual(entry["source"]["kind"], "github")
        self.assertEqual(entry["source"]["repo"], "oil-oil/oil-slide")
        self.assertEqual(entry["source"]["subpath"], "oil-slide")
        revision = entry["source"].get("commit") or entry["source"].get("version")
        self.assertTrue(revision, "oil-slide 需要登记提交号或上游版本")
        self.assertIn("PPT", sources["route"])
        self.assertTrue(any(item.get("name") == "LibreOffice" for item in sources["system"]))

    def test_word_centric_ppt_guidance_is_not_left_in_charts(self) -> None:
        charts = (ROOT / "references" / "charts.md").read_text(encoding="utf-8")
        self.assertNotIn("后续用 `presentations` 创建原生图表", charts)
        self.assertIn("oil-slide", charts)

    def test_readme_and_acceptance_cover_ppt(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        acceptance = (ROOT / "references" / "acceptance.md").read_text(encoding="utf-8")
        self.assertIn("references/ppt.md", readme)
        self.assertIn("oil-slide", readme)
        self.assertIn("## PPT / PPTX", acceptance)
        self.assertIn("verification_ok", acceptance)

    def test_environment_records_ppt_system_dependency(self) -> None:
        environment = (ROOT / "references" / "environment.md").read_text(encoding="utf-8")
        self.assertIn("## 系统依赖", environment)
        self.assertIn("LibreOffice", environment)

    def test_ppt_env_checker_emits_valid_json(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "check_ppt_env.py"), "--json"],
            check=False,
            capture_output=True,
            text=True,
        )
        report = json.loads(result.stdout)
        for key in ("ok", "oil_slide", "python", "python_deps", "node", "libreoffice", "warnings"):
            self.assertIn(key, report)


if __name__ == "__main__":
    unittest.main()
