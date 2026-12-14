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

    def test_summarizes_by_lane_and_background(self) -> None:
        records = [
            {"lane": "lane_a", "background": "walls", "outcome": "success", "return": 80.0},
            {"lane": "lane_a", "background": "open", "outcome": "time_limit", "return": -90.0},
            {"lane": "lane_b", "background": "open", "outcome": "success", "return": 70.0},
        ]

        summary = _summarize(records)

        self.assertAlmostEqual(summary["by_lane"]["lane_a"]["success_rate"], 0.5)
        self.assertAlmostEqual(summary["by_lane"]["lane_b"]["success_rate"], 1.0)
        self.assertAlmostEqual(summary["by_background"]["walls"]["success_rate"], 1.0)
        self.assertAlmostEqual(summary["by_background"]["open"]["success_rate"], 0.5)


if __name__ == "__main__":
    unittest.main()
