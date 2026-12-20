""" Multiple Inheritance """
class Flyer:
    def __init__(self, fly_capacity):
        self.fly_capacity = fly_capacity

    def fly(self):
        return "I can fly"


class Swimmer:
    def __init__(self, swim_capacity):
        self.swim_capacity = swim_capacity

    def swim(self):
        return "I can swim"


class Duck(Flyer, Swimmer):
    def __init__(self, fly_capacity, swim_capacity):
        Flyer.__init__(self, fly_capacity)
        Swimmer.__init__(self, swim_capacity)

    def speak(self):
        return "Quack! Quack!"


duck = Duck(15, 10)

print(duck.fly())             # I can fly
print(duck.swim())            # I can swim
print(duck.speak())           # Quack! Quack!
print(duck.fly_capacity)      # 15
print(duck.swim_capacity)     # 10