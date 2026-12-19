import math
import unittest

from robotics_sim import DifferentialDriveRobot, Pose


class DifferentialDriveTests(unittest.TestCase):
    def test_equal_wheels_move_straight(self):
        robot = DifferentialDriveRobot(wheel_radius=0.1, wheel_separation=0.5)
        pose = robot.step(2.0, 2.0, 1.0)
        self.assertAlmostEqual(pose.x, 0.2)
        self.assertAlmostEqual(pose.y, 0.0)
        self.assertAlmostEqual(pose.heading, 0.0)

    def test_opposite_wheels_rotate_in_place(self):
        robot = DifferentialDriveRobot(wheel_radius=0.1, wheel_separation=0.5)
        pose = robot.step(1.0, -1.0, 1.0)
        self.assertAlmostEqual(pose.x, 0.0)
        self.assertAlmostEqual(pose.y, 0.0)
        self.assertAlmostEqual(pose.heading, 0.4)

    def test_arc_has_expected_radius_and_heading(self):
        robot = DifferentialDriveRobot(wheel_radius=0.1, wheel_separation=0.5)
        pose = robot.step(2.0, 1.0, 1.0)
        self.assertAlmostEqual(pose.heading, 0.2)
        self.assertGreater(pose.x, 0.0)
        self.assertGreater(pose.y, 0.0)

    def test_heading_wraps_to_principal_range(self):
        robot = DifferentialDriveRobot(wheel_radius=1.0, wheel_separation=1.0)
        pose = robot.step(4.0, -4.0, 1.0)
        self.assertGreaterEqual(pose.heading, -math.pi)
        self.assertLessEqual(pose.heading, math.pi)

    def test_zero_duration_leaves_pose_unchanged(self):
        start = Pose(1.0, -2.0, 0.4)
        robot = DifferentialDriveRobot(pose=start)
        self.assertEqual(robot.step(9.0, 3.0, 0.0), start)

    def test_invalid_geometry_is_rejected(self):
        for radius, separation in ((0.0, 0.1), (0.1, -1.0), (math.inf, 0.1)):
            with self.subTest(radius=radius, separation=separation):
                with self.assertRaises(ValueError):
                    DifferentialDriveRobot(radius, separation)

    def test_negative_or_nonfinite_step_values_are_rejected(self):
        robot = DifferentialDriveRobot()
        for arguments in ((1.0, 1.0, -0.1), (math.nan, 1.0, 0.1), (1.0, math.inf, 0.1)):
            with self.subTest(arguments=arguments):
                with self.assertRaises(ValueError):
                    robot.step(*arguments)


if __name__ == "__main__":
    unittest.main()
