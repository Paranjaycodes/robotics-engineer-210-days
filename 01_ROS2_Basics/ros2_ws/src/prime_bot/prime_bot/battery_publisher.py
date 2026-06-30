#!/usr/bin/env python3

# Import the main ROS 2 Python library
import rclpy

# Import the Node class (every ROS 2 publisher/subscriber is a Node)
from rclpy.node import Node

# Import the Int32 message type (used to send integer values)
from std_msgs.msg import Int32


# Create a class that inherits from the ROS 2 Node class
class BatteryPublisher(Node):

    # Constructor - runs automatically when the object is created
    def __init__(self):

        # Initialize this node with the name "battery_publisher"
        super().__init__('battery_publisher')

        # Create a publisher
        # Syntax:
        # create_publisher(MessageType, TopicName, QueueSize)
        self.publisher_ = self.create_publisher(
            Int32,         # Message type
            '/battery',    # Topic name
            10             # Queue size
        )

        # Initial battery percentage
        self.battery = 100

        # Create a timer
        # Every 1 second ROS 2 will call publish_battery()
        self.timer = self.create_timer(
            1.0,
            self.publish_battery
        )


    # This function is called automatically every second
    def publish_battery(self):

        # Create a new Int32 message object
        msg = Int32()

        # Store the battery value inside the message
        msg.data = self.battery

        # Publish the message to the /battery topic
        self.publisher_.publish(msg)

        # Print the published value in the terminal
        self.get_logger().info(
            f'Published Battery: {msg.data}%'
        )

        # Reduce battery by 1%
        self.battery -= 1

        # If battery goes below 0,
        # start again from 100%
        if self.battery < 0:
            self.battery = 100


# Main function
def main(args=None):

    # Initialize ROS 2 communication
    rclpy.init(args=args)

    # Create an object of BatteryPublisher
    battery_publisher = BatteryPublisher()

    # Keep the node alive
    # It waits and executes callbacks (like the timer)
    rclpy.spin(battery_publisher)

    # Destroy the node before exiting
    battery_publisher.destroy_node()

    # Shut down ROS 2
    rclpy.shutdown()


# This makes sure main() runs only when this file
# is executed directly.
if __name__ == '__main__':
    main()