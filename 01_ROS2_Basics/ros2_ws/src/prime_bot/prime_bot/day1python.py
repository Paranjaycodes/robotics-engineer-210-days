import random

robot_name = "PRIME"
battery = random.randint(25, 100)

print(f"battery level: {battery}%")

if battery > 50:
    print ("Battery okay")
    print (robot_name + " is working fine")
else:
    print ("Battery low")
    print (robot_name + " is critical")

