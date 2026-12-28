""" Gets the user to start stop or quit the roadtrip then tracks the distance based on the speed the car
was going at
"""

# Constants / variables
distance = 0
speed = 0
time = 0
total_distance = 0
total_time = 0

# Data input/processing

while True:
    choice = input("Would you like to start stop or quit the roadtrip? ")
    while choice  not in ["start", "stop", "quit"]:
        print("Please enter either 'start' or 'stop' or 'quit'")
        choice = input("Would you like to start stop or quit the roadtrip? ")
    if choice == "quit":
        print(f"you travelled {round(total_distance,3)} meters in {round(total_time,3)} seconds")
        break

    elif choice == "start":
        speed = int(input("Enter the speed of the car you wish to go at in km/h: "))
        time = int(input("Enter the time you wish of travelling for in hours: "))
        distance = speed * time
        total_time += time
        total_distance += distance
        print(f"You travelled {round(total_distance, 3)} kilometers in {round(total_time,3)} hours")

    elif choice == "stop" and distance == 0:
        print("The car hasn't started")
        choice2 = input("would you like to continue? ")
        if  choice2 != "yes" and choice2 != "no":
            print("Please enter either yes or no")
        elif choice2 == "yes":
            continue
        else :
            print(f"You travelled {round(total_distance, 3)} kilometers in {round(total_time, 3)} hours")
            break
    elif choice == "stop" and distance > 0:
        print("The car stopped")
        choice2 = input("would you like to continue? ")
        if choice2 != "yes" and choice2 != "no":
            print("Please enter either yes or no")
        elif choice2 == "yes":
            continue
        else:
            print(f"You travelled {round(total_distance, 3)} kilometers in {round(total_time, 3)} hours")
            break

print("Thank you for using this program")


