""" Practice 2: Electronic Device System """
class Device:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def device_info(self):
        print(f"Brand : {self.brand}")
        print(f"Price : {self.price}")


class Computer(Device):
    def __init__(self, brand, price, processor, ram):
        super().__init__(brand, price)       # Device sets brand and price
        self.processor = processor
        self.ram = ram

    def device_info(self):
        super().device_info()                # Device prints brand and price
        print(f"Processor : {self.processor}")
        print(f"RAM : {self.ram}")


class Laptop(Computer):
    def __init__(self, brand, price, processor, ram, battery, weight):
        super().__init__(brand, price, processor, ram)   # Computer sets the first four
        self.battery = battery
        self.weight = weight

    def device_info(self):
        super().device_info()                # Computer prints the first four
        print(f"Battery : {self.battery}")
        print(f"Weight : {self.weight}")


# Create a Laptop object and display all information
laptop = Laptop("Dell", 1200, "Intel Core i7", "16 GB", "8 Hours", "2 KG")
laptop.device_info()