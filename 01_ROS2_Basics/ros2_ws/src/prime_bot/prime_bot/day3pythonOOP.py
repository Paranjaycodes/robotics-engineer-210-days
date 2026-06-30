# Create a class named Robot
# A class is like a blueprint or template for creating robot objects.
class Robot:

    # __init__ is called the constructor.
    # It runs automatically whenever a new Robot object is created.
    def __init__(self):

        # 'self' refers to the current object being created.
        # Here we create an attribute called 'name' and assign it the value "AMR".
        self.name = 'AMR'

        # Create another attribute called 'battery'
        # and initialize it to 100.
        self.battery = 100

        self.health = 'Prime is healthy'


# Create an object (instance) of the Robot class.
# This automatically calls __init__().
robot = Robot()

# Access the 'name' attribute of the robot object
# and print its value.
print("Name:", robot.name,"Battery:", robot.battery)
print("Health:", robot.health)