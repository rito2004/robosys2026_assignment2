#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Rihito Sakai
# SPDX-License-Identifier: BSD-3-Clause

import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class CactusThrowingGorilla(Node):

    def __init__(self):
        super().__init__('cactus_throwing_gorilla')

        self.publisher = self.create_publisher(
            Int32,
            '/map_data',
            10
        )

        self.remaining_time = random.uniform(1.2, 2.5)
        self.timer = self.create_timer(0.1, self.publish_cactus)

        self.get_logger().info('Cactus Throwing Gorilla started.')

    def publish_cactus(self):
        self.remaining_time -= 0.1

        if self.remaining_time <= 0:
            msg = Int32()
            msg.data = random.randint(0, 1)

            self.publisher.publish(msg)

            if msg.data == 0:
                self.get_logger().info('Small cactus!')
            else:
                self.get_logger().info('Large cactus!')

            self.remaining_time = random.uniform(1.2, 2.5)


def main(args=None):
    rclpy.init(args=args)

    node = CactusThrowingGorilla()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
