#!/usr/bin/env python3

import math

from ackermann_msgs.msg import AckermannDriveStamped
import rclpy
from rclpy.node import Node


class AckermannCommandNode(Node):
    def __init__(self):
        super().__init__('ackermann_command_node')
        self._publisher = self.create_publisher(
            AckermannDriveStamped, '/ackermann_cmd', 10)


def _read_float(prompt, allow_quit=False):
    while True:
        value = input(prompt).strip()
        if allow_quit and value.lower() in ('q', 'quit'):
            return None

        try:
            number = float(value)
        except ValueError:
            print('Please enter a number.')
            continue

        if not math.isfinite(number):
            print('Please enter a finite number.')
            continue
        return number


def main(args=None):
    rclpy.init(args=args)
    node = AckermannCommandNode()

    try:
        node.get_logger().info(
            'Enter drive commands; enter q at any prompt to quit.')
        while rclpy.ok():
            speed = _read_float('Speed (m/s): ', allow_quit=True)
            if speed is None:
                break

            steering_angle = _read_float('Steering angle (rad): ', allow_quit=True)
            if steering_angle is None:
                break

            acceleration = _read_float('Acceleration (m/s^2): ', allow_quit=True)
            if acceleration is None:
                break

            jerk = _read_float('Jerk (m/s^3): ', allow_quit=True)
            if jerk is None:
                break

            message = AckermannDriveStamped()
            message.header.stamp = node.get_clock().now().to_msg()
            message.drive.speed = speed
            message.drive.steering_angle = steering_angle
            message.drive.acceleration = acceleration
            message.drive.jerk = jerk
            node._publisher.publish(message)
            node.get_logger().info(
                f'Published speed={speed} m/s, '
                f'steering_angle={steering_angle} rad, '
                f'acceleration={acceleration} m/s^2, '
                f'jerk={jerk} m/s^3')
    except (EOFError, KeyboardInterrupt):
        node.get_logger().info('Stopping command input.')
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
