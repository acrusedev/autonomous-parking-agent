"""Unit tests for semantic action mapping without a running CARLA server."""

import math
import unittest

import numpy as np

from autonomous_parking_agent.control import (
    AdapterPhase,
    ControlConfig,
    Direction,
    DirectionAdapter,
    InvalidActionError,
    SemanticAction,
)


class SemanticActionTests(unittest.TestCase):
    def test_rejects_nan_and_infinity(self) -> None:
        for invalid in (math.nan, math.inf, -math.inf):
            with self.subTest(invalid=invalid):
                with self.assertRaises(InvalidActionError):
                    SemanticAction.parse((invalid, 0.0, 0.0))

    def test_rejects_wrong_shape_and_ranges(self) -> None:
        for action in ((0.0, 0.0), (1.01, 0.0, 0.0), (0.0, -0.01, 0.0)):
            with self.subTest(action=action):
                with self.assertRaises(InvalidActionError):
                    SemanticAction.parse(action)


class DirectionAdapterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.adapter = DirectionAdapter()

    def test_maps_forward_action(self) -> None:
        control = self.adapter.step((0.4, 0.0, -0.2), speed_mps=1.0)

        self.assertEqual(control.throttle, 0.4)
        self.assertEqual(control.brake, 0.0)
        self.assertEqual(control.steer, -0.2)
        self.assertFalse(control.reverse)

    def test_brake_has_priority_over_throttle(self) -> None:
        control = self.adapter.step((0.8, 0.4, 0.1), speed_mps=1.0)

        self.assertEqual(control.throttle, 0.0)
        self.assertEqual(control.brake, 0.4)

    def test_brake_below_deadzone_does_not_suppress_throttle(self) -> None:
        control = self.adapter.step((0.6, 0.24, -0.1), speed_mps=1.0)

        self.assertEqual(control.throttle, 0.6)
        self.assertEqual(control.brake, 0.0)
        self.assertEqual(control.steer, -0.1)

    def test_zero_priority_threshold_does_not_suppress_throttle_without_brake(self) -> None:
        adapter = DirectionAdapter(ControlConfig(brake_priority_threshold=0.0))

        control = adapter.step((0.8, 0.0, 0.0), speed_mps=1.0)

        self.assertEqual(control.throttle, 0.8)

    def test_deadzone_does_not_request_reverse(self) -> None:
        control = self.adapter.step((-0.04, 0.0, 0.0), speed_mps=0.0)

        self.assertEqual(control.throttle, 0.0)
        self.assertFalse(control.reverse)
        self.assertEqual(self.adapter.snapshot.phase, AdapterPhase.DRIVING_FORWARD)

    def test_brakes_before_changing_reverse_flag(self) -> None:
        braking = self.adapter.step((-0.7, 0.0, 0.3), speed_mps=0.5)

        self.assertEqual(braking.throttle, 0.0)
        self.assertEqual(braking.brake, 1.0)
        self.assertFalse(braking.reverse)
        self.assertEqual(
            self.adapter.snapshot.phase,
            AdapterPhase.BRAKING_FOR_REVERSE,
        )

        switched = self.adapter.step((-0.7, 0.0, 0.3), speed_mps=0.04)
        self.assertEqual(switched.throttle, 0.0)
        self.assertEqual(switched.brake, 1.0)
        self.assertTrue(switched.reverse)
        self.assertEqual(self.adapter.snapshot.phase, AdapterPhase.DRIVING_REVERSE)

        moving = self.adapter.step((-0.7, 0.0, 0.3), speed_mps=0.0)
        self.assertEqual(moving.throttle, 0.7)
        self.assertEqual(moving.brake, 0.0)
        self.assertTrue(moving.reverse)

    def test_neutral_action_keeps_latched_switch_request(self) -> None:
        self.adapter.step((-0.7, 0.0, 0.0), speed_mps=0.5)
        control = self.adapter.step((0.0, 0.0, 0.0), speed_mps=0.3)

        self.assertEqual(control.brake, 1.0)
        self.assertEqual(
            self.adapter.snapshot.pending_direction,
            Direction.REVERSE,
        )

    def test_strong_current_direction_cancels_pending_switch(self) -> None:
        self.adapter.step((-0.7, 0.0, 0.0), speed_mps=0.5)
        control = self.adapter.step((0.6, 0.0, 0.0), speed_mps=0.3)

        self.assertEqual(control.throttle, 0.6)
        self.assertFalse(control.reverse)
        self.assertIsNone(self.adapter.snapshot.pending_direction)

    def test_snapshot_contains_all_control_memory(self) -> None:
        self.adapter.step((-0.7, 0.0, 0.2), speed_mps=0.5)

        np.testing.assert_allclose(
            self.adapter.snapshot.as_observation(),
            np.array((1.0, -1.0, 1.0, 0.0, 1.0, 0.2), dtype=np.float32),
        )

    def test_emergency_stop_preserves_current_reverse_flag(self) -> None:
        self.adapter.reset(Direction.REVERSE)
        control = self.adapter.emergency_stop()

        self.assertEqual(control.throttle, 0.0)
        self.assertEqual(control.brake, 1.0)
        self.assertTrue(control.reverse)


if __name__ == "__main__":
    unittest.main()
