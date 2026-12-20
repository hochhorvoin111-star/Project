""" Method Overriding """
class Car:
    def model(self):
        return "General Car Model"


class Ford(Car):
    def model(self):
        return "Ford Raptor"


class Lexus(Car):
    def model(self):
        return "Lexus LX 570"


ford = Ford()
lexus = Lexus()

print(ford.model())    # Ford Raptor
print(lexus.model())   # Lexus LX 570