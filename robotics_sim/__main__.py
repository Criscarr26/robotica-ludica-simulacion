"""Run a short, deterministic differential-drive demonstration."""

from .simulator import DifferentialDriveRobot


def main() -> None:
    robot = DifferentialDriveRobot()
    robot.step(5.0, 5.0, 2.0)
    robot.step(5.0, -5.0, 0.5)
    robot.step(5.0, 5.0, 1.0)
    pose = robot.pose
    print(f"Final pose: x={pose.x:.3f} m, y={pose.y:.3f} m, heading={pose.heading:.3f} rad")


if __name__ == "__main__":
    main()
