import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from scan_gate import build_summary, load_report


class TestScanGate(unittest.TestCase):

    def test_critical_finding_triggers_gate(self):
        vulnerabilities = [
            {
                "VulnerabilityID": "CVE-TEST-001",
                "Severity": "CRITICAL",
                "FixedVersion": "2.0",
            }
        ]

        counts, gated = build_summary(
            vulnerabilities, "CRITICAL", False
        )

        self.assertEqual(counts["CRITICAL"], 1)
        self.assertEqual(len(gated), 1)

    def test_no_vulnerabilities_passes_gate(self):
        counts, gated = build_summary([], "CRITICAL", False)

        self.assertEqual(len(gated), 0)

    def test_invalid_json_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "invalid.json"
            path.write_text("{invalid json", encoding="utf-8")

            with self.assertRaises(ValueError):
                load_report(path)

    def test_require_fix_only_gates_findings_with_fixed_version(self):
        vulnerabilities = [
            {
                "VulnerabilityID": "CVE-TEST-002",
                "Severity": "CRITICAL",
                "FixedVersion": "2.0",
            },
            {
                "VulnerabilityID": "CVE-TEST-003",
                "Severity": "CRITICAL",
                "FixedVersion": "",
            },
        ]

        counts, gated = build_summary(
            vulnerabilities, "CRITICAL", True
        )

        self.assertEqual(counts["CRITICAL"], 2)
        self.assertEqual(len(gated), 1)
        self.assertEqual(gated[0]["VulnerabilityID"], "CVE-TEST-002")

    def test_high_threshold_includes_high_and_critical(self):
        vulnerabilities = [
            {"Severity": "MEDIUM"},
            {"Severity": "HIGH"},
            {"Severity": "CRITICAL"},
        ]

        counts, gated = build_summary(
            vulnerabilities, "HIGH", False
        )

        self.assertEqual(len(gated), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
