""" Practice 2: Product Inventory System """

class Product:
    def __init__(self, name, price, quantity):
        self.__name = name
        self.__price = price
        self.__quantity = 0
        if price < 0:
            print("Error: Price cannot be negative. Set to 0.")
            self.__price = 0
        self.add_stock(quantity)   # reuse validation

    # Getters
    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    # Add stock
    def add_stock(self, quantity):
        if quantity < 0:
            print("Error: Cannot add a negative quantity.")
        else:
            self.__quantity += quantity

    # Remove stock
    def remove_stock(self, quantity):
        if quantity < 0:
            print("Error: Cannot remove a negative quantity.")
        elif quantity > self.__quantity:
            print(f"Error: Not enough stock. Only {self.__quantity} available.")
        else:
            self.__quantity -= quantity

    # Total value = price x quantity
    def total_value(self):
        return self.__price * self.__quantity

    def display_info(self):
        print(f"Product : {self.__name}")
        print(f"Price : {self.__price}")
        print(f"Quantity : {self.__quantity}")
        print(f"Total Inventory Value : {self.total_value()}")


# Create three products
p1 = Product("Laptop", 800, 5)
p2 = Product("Mouse", 15, 50)
p3 = Product("Keyboard", 40, 20)

# Display products
p1.display_info()
print()
p2.display_info()
print()
p3.display_info()

# Test stock operations
print("\n--- Testing stock operations ---")
p1.add_stock(3)
print("Laptop quantity after adding 3:", p1.get_quantity())    # 8

p1.remove_stock(2)
print("Laptop quantity after removing 2:", p1.get_quantity())  # 6

p1.remove_stock(100)                                           # too many
print("Laptop quantity unchanged:", p1.get_quantity())         # 6

p1.add_stock(-5)                                               # negative
print("Laptop quantity unchanged:", p1.get_quantity())         # 6
print("New total value:", p1.total_value())  