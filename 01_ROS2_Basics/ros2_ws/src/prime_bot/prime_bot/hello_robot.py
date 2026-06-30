#!/usr/bin/env python3

import rclpy

from rclpy.node import Node

class HelloRobot(Node):

    def __init__(self):

        super().__init__('hello_robot')

        self.get_logger().info('Hello Robot')

def main(args=None):

    rclpy.init(args=args)

    node = HelloRobot()

    rclpy.spin_once(node)

    node.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':

    main()
