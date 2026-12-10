"""Map semantic policy actions to safe CARLA vehicle controls."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, IntEnum
import math
from typing import TYPE_CHECKING, Iterable

import numpy as np

if TYPE_CHECKING:
    import carla


class InvalidActionError(ValueError):
    """Raised when a policy action cannot safely be sent to CARLA."""


class Direction(IntEnum):
    """Direction encoded in observations and CARLA's ``reverse`` flag."""

    REVERSE = -1
    FORWARD = 1


class AdapterPhase(Enum):
    """Externally observable phase of the direction adapter."""

    DRIVING_FORWARD = "driving_forward"
    BRAKING_FOR_REVERSE = "braking_for_reverse"
    DRIVING_REVERSE = "driving_reverse"
    BRAKING_FOR_FORWARD = "braking_for_forward"


@dataclass(frozen=True, slots=True)
class SemanticAction:
    """Action selected by the policy before adapter intervention."""

    signed_throttle: float
    brake: float
    steer: float

    @classmethod
    def parse(cls, values: SemanticAction | Iterable[float]) -> SemanticAction:
        """Validate and return an action in the public three-value contract."""
        if isinstance(values, cls):
            action = values
        else:
            try:
                raw = tuple(values)
            except TypeError as error:
                raise InvalidActionError("Action must be an iterable of three numbers") from error
            if len(raw) != 3:
                raise InvalidActionError(f"Action must have shape (3,), got {len(raw)} values")
            try:
                action = cls(*(float(value) for value in raw))
            except (TypeError, ValueError) as error:
                raise InvalidActionError("Action values must be real numbers") from error

        values_and_names = (
            (action.signed_throttle, "signed_throttle"),
            (action.brake, "brake"),
            (action.steer, "steer"),
        )
        for value, name in values_and_names:
            if not math.isfinite(value):
                raise InvalidActionError(f"{name} must be finite, got {value!r}")
        if not -1.0 <= action.signed_throttle <= 1.0:
            raise InvalidActionError("signed_throttle must be in [-1, 1]")
        if not 0.0 <= action.brake <= 1.0:
            raise InvalidActionError("brake must be in [0, 1]")
        if not -1.0 <= action.steer <= 1.0:
            raise InvalidActionError("steer must be in [-1, 1]")
        return action


@dataclass(frozen=True, slots=True)
class ControlConfig:
    """Calibratable thresholds used by :class:`DirectionAdapter`."""

    throttle_deadzone: float = 0.05
    direction_switch_threshold: float = 0.15
    brake_deadzone: float = 0.25
    brake_priority_threshold: float = 0.25
    stop_speed_mps: float = 0.05
    switching_brake: float = 1.0

    def __post_init__(self) -> None:
        values = (
            self.throttle_deadzone,
            self.direction_switch_threshold,
            self.brake_deadzone,
            self.brake_priority_threshold,
            self.stop_speed_mps,
            self.switching_brake,
        )
        if not all(math.isfinite(value) for value in values):
            raise ValueError("Control thresholds must be finite")
        if not 0.0 <= self.throttle_deadzone < self.direction_switch_threshold <= 1.0:
            raise ValueError(
                "Expected 0 <= throttle_deadzone < direction_switch_threshold <= 1"
            )
        if not 0.0 <= self.brake_deadzone <= 1.0:
            raise ValueError("brake_deadzone must be in [0, 1]")
        if not 0.0 <= self.brake_priority_threshold <= 1.0:
            raise ValueError("brake_priority_threshold must be in [0, 1]")
        if self.stop_speed_mps < 0.0:
            raise ValueError("stop_speed_mps must be non-negative")
        if not 0.0 <= self.switching_brake <= 1.0:
            raise ValueError("switching_brake must be in [0, 1]")


@dataclass(frozen=True, slots=True)
class ExecutedControl:
    """Control actually executed after adapter intervention."""

    throttle: float
    brake: float
    steer: float
    reverse: bool

    def as_carla(self) -> carla.VehicleControl:
        """Create the corresponding CARLA command without hiding gear logic."""
        import carla

        return carla.VehicleControl(
            throttle=self.throttle,
            brake=self.brake,
            steer=self.steer,
            hand_brake=False,
            reverse=self.reverse,
            manual_gear_shift=False,
        )


@dataclass(frozen=True, slots=True)
class AdapterSnapshot:
    """All adapter memory that may affect future controls."""

    phase: AdapterPhase
    current_direction: Direction
    pending_direction: Direction | None
    last_control: ExecutedControl

    def as_observation(self) -> np.ndarray:
        """Encode the adapter state without exposing hidden scene information."""
        pending = 0 if self.pending_direction is None else int(self.pending_direction)
        switching = float(self.pending_direction is not None)
        return np.asarray(
            (
                int(self.current_direction),
                pending,
                switching,
                self.last_control.throttle,
                self.last_control.brake,
                self.last_control.steer,
            ),
            dtype=np.float32,
        )


class DirectionAdapter:
    """Stateful mapping from signed throttle to CARLA's reverse flag.

    An opposite direction request is latched only after it crosses
    ``direction_switch_threshold``. A neutral or weak request then keeps the
    pending change, while a strong request in the current direction cancels it.
    The reverse flag changes only after the measured speed drops below
    ``stop_speed_mps``. The switching call still brakes and applies no throttle;
    propulsion can resume on the following call.
    """

    def __init__(
        self,
        config: ControlConfig | None = None,
        *,
        initial_direction: Direction = Direction.FORWARD,
    ) -> None:
        self.config = config or ControlConfig()
        self.reset(initial_direction)

    def reset(self, direction: Direction = Direction.FORWARD) -> None:
        """Clear pending state and executed-control history."""
        self._current_direction = Direction(direction)
        self._pending_direction: Direction | None = None
        self._last_control = ExecutedControl(
            throttle=0.0,
            brake=0.0,
            steer=0.0,
            reverse=self._current_direction is Direction.REVERSE,
        )

    @property
    def snapshot(self) -> AdapterSnapshot:
        """Return an immutable view suitable for observations and logging."""
        return AdapterSnapshot(
            phase=self._phase(),
            current_direction=self._current_direction,
            pending_direction=self._pending_direction,
            last_control=self._last_control,
        )

    def step(
        self,
        action: SemanticAction | Iterable[float],
        *,
        speed_mps: float,
    ) -> ExecutedControl:
        """Return one executable control for the measured speed magnitude."""
        requested = SemanticAction.parse(action)
        speed = float(speed_mps)
        if not math.isfinite(speed) or speed < 0.0:
            raise ValueError(f"speed_mps must be a finite magnitude, got {speed_mps!r}")

        strong_direction = self._strong_requested_direction(
            requested.signed_throttle
        )
        if self._pending_direction is not None:
            if strong_direction is self._current_direction:
                self._pending_direction = None
            else:
                return self._continue_switch(requested, speed)

        if (
            strong_direction is not None
            and strong_direction is not self._current_direction
        ):
            self._pending_direction = strong_direction
            return self._continue_switch(requested, speed)

        return self._execute_driving(requested)

    def emergency_stop(self) -> ExecutedControl:
        """Return and record a safe command for invalid-action handling."""
        return self._record(
            ExecutedControl(
                throttle=0.0,
                brake=1.0,
                steer=0.0,
                reverse=self._current_direction is Direction.REVERSE,
            )
        )

    def _continue_switch(
        self,
        action: SemanticAction,
        speed_mps: float,
    ) -> ExecutedControl:
        if speed_mps <= self.config.stop_speed_mps:
            if self._pending_direction is None:
                raise RuntimeError("Direction switch lost its pending direction")
            self._current_direction = self._pending_direction
            self._pending_direction = None
        return self._record(
            ExecutedControl(
                throttle=0.0,
                brake=max(action.brake, self.config.switching_brake),
                steer=action.steer,
                reverse=self._current_direction is Direction.REVERSE,
            )
        )

    def _execute_driving(self, action: SemanticAction) -> ExecutedControl:
        signed_throttle = action.signed_throttle
        same_direction = (
            signed_throttle > 0.0
            if self._current_direction is Direction.FORWARD
            else signed_throttle < 0.0
        )
        throttle = (
            abs(signed_throttle)
            if same_direction
            and abs(signed_throttle) > self.config.throttle_deadzone
            else 0.0
        )
        brake = (
            action.brake
            if action.brake > 0.0 and action.brake >= self.config.brake_deadzone
            else 0.0
        )
        if brake > 0.0 and brake >= self.config.brake_priority_threshold:
            throttle = 0.0
        return self._record(
            ExecutedControl(
                throttle=throttle,
                brake=brake,
                steer=action.steer,
                reverse=self._current_direction is Direction.REVERSE,
            )
        )

    def _strong_requested_direction(
        self,
        signed_throttle: float,
    ) -> Direction | None:
        if signed_throttle >= self.config.direction_switch_threshold:
            return Direction.FORWARD
        if signed_throttle <= -self.config.direction_switch_threshold:
            return Direction.REVERSE
        return None

    def _record(self, control: ExecutedControl) -> ExecutedControl:
        self._last_control = control
        return control

    def _phase(self) -> AdapterPhase:
        if self._pending_direction is Direction.REVERSE:
            return AdapterPhase.BRAKING_FOR_REVERSE
        if self._pending_direction is Direction.FORWARD:
            return AdapterPhase.BRAKING_FOR_FORWARD
        if self._current_direction is Direction.REVERSE:
            return AdapterPhase.DRIVING_REVERSE
        return AdapterPhase.DRIVING_FORWARD
