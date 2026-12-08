"""Tests for evaluation aggregation without CARLA."""

import unittest

from autonomous_parking_agent.evaluate import _summarize


class EvaluationSummaryTests(unittest.TestCase):
    def test_summarizes_outcomes_and_returns(self) -> None:
        records = [
            {"outcome": "success", "return": 10.0},
            {"outcome": "collision", "return": -5.0},
            {"outcome": "time_limit", "return": 1.0},
            {"outcome": "success", "return": 6.0},
        ]

        summary = _summarize(records)

        self.assertEqual(summary["episodes"], 4)
        self.assertEqual(summary["success"], 2)
        self.assertEqual(summary["collision"], 1)
        self.assertAlmostEqual(summary["success_rate"], 0.5)
        self.assertAlmostEqual(summary["mean_return"], 3.0)


if __name__ == "__main__":
    unittest.main()
