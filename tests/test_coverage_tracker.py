import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from coverage_tracker import coverage, render, validate

RESULTS = [
    {"technique": "T1059.001", "name": "PowerShell", "status": "detected", "minutes_to_detect": 6},
    {"technique": "T1053.005", "name": "Scheduled Task", "status": "partial", "minutes_to_detect": 42},
    {"technique": "T1048.003", "name": "DNS exfiltration", "status": "missed"},
]


class CoverageTrackerTests(unittest.TestCase):
    def test_coverage_scores_partial_as_half(self):
        self.assertAlmostEqual(coverage(RESULTS), 50.0)

    def test_render_lists_gaps(self):
        out = render(RESULTS)
        self.assertIn("Coverage: 50%", out)
        self.assertIn("Gaps to fix and retest:** T1048.003", out)

    def test_detected_requires_time_to_detect(self):
        with self.assertRaises(ValueError):
            validate([{"technique": "T1110", "status": "detected"}])

    def test_unknown_status_rejected(self):
        with self.assertRaises(ValueError):
            validate([{"technique": "T1110", "status": "probably"}])


if __name__ == "__main__":
    unittest.main()
