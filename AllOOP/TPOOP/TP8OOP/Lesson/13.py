""" Example: Vehicle System """

class Vehicle:
    def start(self):
        return "Vehicle is starting"

class Car(Vehicle):
    def start(self):
        return "Car engine is starting"

class Motorcycle(Vehicle):
    def start(self):
        return "Motorcycle engine is starting"

car = Car()
motorcycle = Motorcycle()

print(car.start())
print(motorcycle.start())