"""Focused regression tests for traceability input recognition."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class TraceabilityValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        source = Path(__file__).with_name("validate_traceability.py")
        self.validator = root / "09_quality" / "traceability" / source.name
        self.validator.parent.mkdir(parents=True)
        shutil.copyfile(source, self.validator)

        product = root / "01_product_requirements"
        product.mkdir()
        (product / "prd.md").write_text("# PRD-001 Example\n", encoding="utf-8")
        self.requirements = root / "02_system_requirements"
        self.requirements.mkdir()
        for name in ("nonfunctional_requirements.md", "interface_requirements.md"):
            (self.requirements / name).write_text("", encoding="utf-8")

    def run_validator(self, functional_requirements: str, matrix: str = "") -> subprocess.CompletedProcess[str]:
        (self.requirements / "functional_requirements.md").write_text(functional_requirements, encoding="utf-8")
        (self.requirements / "requirements_traceability.md").write_text(matrix, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(self.validator)], capture_output=True, text=True, check=False
        )

    def test_no_recognized_requirements_fails(self) -> None:
        for text in ("", "### SYS-001 Example\n- Traces-From: PRD-001\n"):
            with self.subTest(requirement_text=text):
                result = self.run_validator(text)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("No SYS, NFR, or IF requirement IDs recognized", result.stdout)
                self.assertIn("RESULT: FAIL", result.stdout)

    def test_recognized_requirements_still_require_matching_edges(self) -> None:
        requirement = "## SYS-001 Example\n- Traces-From: PRD-001\n"
        for matrix, code in (("", 1), ("| PRD-001 | SYS-001 |\n", 0)):
            with self.subTest(matrix=matrix):
                result = self.run_validator(requirement, matrix)
                self.assertEqual(result.returncode, code, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
