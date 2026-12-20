
"""Product class: stores product information."""
class Product:
    def __init__(self, name, price, product_id):
        self.name = name
        self.price = price
        self.product_id = product_id


"""Customer class: stores customer information."""
class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email


"""ShoppingCart class: manages multiple Product objects."""
class ShoppingCart:
    def __init__(self):
        # Create an empty list of products
        self.products = []

    def add_product(self, product):
        """Add a product object to the cart."""
        self.products.append(product)
        print(f"{product.name} added to cart.")

    def remove_product(self, product_id):
        """Remove a product using its product ID."""
        for product in self.products:
            if product.product_id == product_id:
                self.products.remove(product)
                print(f"{product.name} removed from cart.")
                return

        print("Product not found.")

    def calculate_total(self):
        """Calculate the total price of all products."""
        total = 0

        for product in self.products:
            total += product.price

        return total


"""Order class: creates and displays an order."""
class Order:
    def __init__(self, customer, shopping_cart):
        # Store the customer object
        self.customer = customer

        # Copy the products from the shopping cart
        self.products = shopping_cart.products.copy()

        # Calculate the total price
        self.total_price = shopping_cart.calculate_total()

    def display_order(self):
        """Display customer and order details."""
        print("\n===== ORDER DETAILS =====")

        print("Customer:", self.customer.name)
        print("Email:", self.customer.email)

        print("\nProducts:")

        for product in self.products:
            print(
                f"- {product.name}: ${product.price:.2f}"
            )

        print("-------------------------")
        print(f"Total Price: ${self.total_price:.2f}")


# 1. Create Product objects
p1 = Product("Laptop", 800, "P001")
p2 = Product("Mouse", 20, "P002")
p3 = Product("Keyboard", 50, "P003")


# 2. Create a Customer object
customer = Customer("Dara", "dara@gmail.com")


# 3. Create a ShoppingCart object
cart = ShoppingCart()


# 4. Add products to the shopping cart
cart.add_product(p1)
cart.add_product(p2)
cart.add_product(p3)


# 5. Remove a product from the cart
cart.remove_product("P002")


# 6. Calculate the total price
print("\nCart Total: $", cart.calculate_total())


# 7. Create an Order from the customer's cart
order = Order(customer, cart)


# 8. Display order details
order.display_order()