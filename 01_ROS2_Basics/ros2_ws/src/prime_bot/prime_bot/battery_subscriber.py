#!/usr/bin/env python3

# Import the main ROS 2 Python library
import rclpy

# Import the Node class
from rclpy.node import Node

# Import the Int32 message type
from std_msgs.msg import Int32


# Create a class that inherits from the ROS 2 Node class
class BatterySubscriber(Node):

    # Constructor - runs automatically when the object is created
    def __init__(self):

        # Initialize this node with the name "battery_subscriber"
        super().__init__('battery_subscriber')

        # Create a subscriber
        # Syntax:
        # create_subscription(MessageType, TopicName, CallbackFunction, QueueSize)
        self.subscription = self.create_subscription(
            Int32,                 # Message type
            '/battery',            # Topic name
            self.battery_callback, # Function called when a message is received
            10                     # Queue size
        )

    # Callback function
    # This function is automatically called whenever a new
    # message is received on the /battery topic
    def battery_callback(self, msg):

        # Print the received battery percentage
        self.get_logger().info(
            f'Received Battery: {msg.data}%'
        )


# Main function
def main(args=None):

    # Initialize ROS 2 communication
    rclpy.init(args=args)

    # Create an object of BatterySubscriber
    battery_subscriber = BatterySubscriber()

    # Keep the node alive and wait for incoming messages
    rclpy.spin(battery_subscriber)

    # Destroy the node before exiting
    battery_subscriber.destroy_node()

    # Shut down ROS 2
    rclpy.shutdown()


# This makes sure main() runs only when this file
# is executed directly.
if __name__ == '__main__':
    main()