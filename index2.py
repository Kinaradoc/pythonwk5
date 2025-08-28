# Base class
class Vehicle:
    def move(self):
        print("The vehicle is moving.")

# Car class
class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

# Plane class
class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

# Boat class
class Boat(Vehicle):
    def move(self):
        print("Sailing on the water 🚢")

# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()  # Each one responds differently
