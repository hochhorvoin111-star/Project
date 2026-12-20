"""
Practice 6: Product Management System
Goal: combine classes, objects, constructors, class attributes,
instance methods, class methods and static methods.
"""

class Product:
    """A class that represents a product in an online store."""

    # Class attributes (shared by all products)
    store_name = "ITC Online Store"
    product_count = 0      # counts how many products were created

    def __init__(self, name, price, quantity):
        """Constructor: check the price, save the data, count the product."""
        # Use the static method to check that the price is positive
        if not Product.is_valid_price(price):
            raise ValueError("Price must be positive.")
        self.name = name
        self.price = price
        self.quantity = quantity
        Product.product_count += 1   # +1 each time a product is created

    def display_product(self):
        """Instance method: print the product information."""
        print(f"Name : {self.name}")
        print(f"Price : ${self.price}")
        print(f"Quantity : {self.quantity}")
        print(f"Total Value : ${self.total_value()}")

    def total_value(self):
        """Instance method: price x quantity."""
        return self.price * self.quantity

    @classmethod
    def get_product_count(cls):
        """Class method: return how many products exist."""
        return cls.product_count

    @staticmethod
    def is_valid_price(price):
        """Static method: True if the price is positive."""
        return price > 0


# Create three Product objects
products = [
    Product("Laptop", 800, 5),
    Product("Mouse", 15, 20),
    Product("Keyboard", 30, 10),
]

# Print the store header
print(f"========== {Product.store_name.upper()} ==========")

# Display each product and add up the total inventory value
total_inventory = 0
for i, p in enumerate(products, start=1):
    print(f"\nProduct {i}")
    p.display_product()
    total_inventory += p.total_value()

# Display the totals
print(f"\nTotal Products : {Product.get_product_count()}")
print(f"Total Inventory Value : ${total_inventory}")