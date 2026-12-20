""" Example: Car Class """

class Car:
    def __init__(self, make, year):
        self.make = make
        self.year = year

    def __str__(self):
        return f"Car(make={self.make}, year={self.year})"

car = Car(make="Ford", year=2025)

print(car)