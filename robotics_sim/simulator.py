"""Deterministic differential-drive kinematics using SI units."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Pose:
    """Robot pose in metres and radians in a world coordinate frame."""

    x: float = 0.0
    y: float = 0.0
    heading: float = 0.0


class DifferentialDriveRobot:
    """Integrate two wheel angular velocities into a planar robot pose."""

    def __init__(
        self,
        wheel_radius: float = 0.02,
        wheel_separation: float = 0.08,
        pose: Pose | None = None,
    ) -> None:
        if not math.isfinite(wheel_radius) or wheel_radius <= 0:
            raise ValueError("wheel_radius must be a finite positive number")
        if not math.isfinite(wheel_separation) or wheel_separation <= 0:
            raise ValueError("wheel_separation must be a finite positive number")
        self.wheel_radius = wheel_radius
        self.wheel_separation = wheel_separation
        self.pose = pose or Pose()

    def step(self, right_rad_s: float, left_rad_s: float, dt: float) -> Pose:
        """Advance pose for one interval using exact constant-twist integration."""
        values = (right_rad_s, left_rad_s, dt)
        if not all(math.isfinite(value) for value in values):
            raise ValueError("wheel speeds and dt must be finite")
        if dt < 0:
            raise ValueError("dt must not be negative")

        linear_speed = self.wheel_radius * (right_rad_s + left_rad_s) / 2
        angular_speed = self.wheel_radius * (right_rad_s - left_rad_s) / self.wheel_separation
        old = self.pose
        next_heading = old.heading + angular_speed * dt

        if math.isclose(angular_speed, 0.0, abs_tol=1e-12):
            next_x = old.x + linear_speed * math.cos(old.heading) * dt
            next_y = old.y + linear_speed * math.sin(old.heading) * dt
        else:
            next_x = old.x + linear_speed / angular_speed * (
                math.sin(next_heading) - math.sin(old.heading)
            )
            next_y = old.y - linear_speed / angular_speed * (
                math.cos(next_heading) - math.cos(old.heading)
            )

        self.pose = Pose(
            x=next_x,
            y=next_y,
            heading=math.atan2(math.sin(next_heading), math.cos(next_heading)),
        )
        return self.pose
