""" Practice 6: Bank Customer Management System """

class BankCustomer:
    def __init__(self, name, customer_id, balance=0):
        self.__name = name
        self.__customer_id = customer_id
        self.__balance = 0
        if balance < 0:
            print("Error: Initial balance cannot be negative. Set to 0.")
        else:
            self.__balance = balance

    # Getters
    def get_name(self):
        return self.__name

    def get_customer_id(self):
        return self.__customer_id

    def get_balance(self):
        return self.__balance

    # Validate that an amount is a positive number
    def __valid_amount(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Error: Amount must be a number.")
            return False
        if amount <= 0:
            print("Error: Amount must be greater than zero.")
            return False
        return True

    def deposit(self, amount):
        if not self.__valid_amount(amount):
            return False
        self.__balance += amount
        print(f"Deposit : {amount}")
        print(f"New Balance : {self.__balance}")
        return True

    def withdraw(self, amount):
        if not self.__valid_amount(amount):
            return False
        if amount > self.__balance:
            print(f"Error: Insufficient funds. Balance is {self.__balance}.")
            return False
        self.__balance -= amount
        print(f"Withdraw : {amount}")
        print(f"Remaining Balance : {self.__balance}")
        return True

    def transfer(self, other, amount):
        if not isinstance(other, BankCustomer):
            print("Error: Invalid recipient.")
            return False
        if other is self or other.__customer_id == self.__customer_id:
            print("Error: Cannot transfer to the same account.")
            return False
        if not self.__valid_amount(amount):
            return False
        if amount > self.__balance:
            print(f"Error: Insufficient funds. Balance is {self.__balance}.")
            return False
        self.__balance -= amount
        other.__balance += amount
        print(f"Transfer : {amount}")
        print(f"Remaining Balance : {self.__balance}")
        return True

    def __str__(self):
        return (f"Customer : {self.__name}\n"
                f"Customer ID : {self.__customer_id}\n"
                f"Balance : {self.__balance}")


# Create three customers
c1 = BankCustomer("Visal", "C001", 2000)
c2 = BankCustomer("Dara", "C002", 1500)
c3 = BankCustomer("Sna", "C003", 1000)

# Matches the expected output
print("========== BANK CUSTOMER SYSTEM ==========\n")
print(f"Customer : {c1.get_name()}")
print(f"Customer ID : {c1.get_customer_id()}")
print(f"Initial Balance : {c1.get_balance()}\n")

c1.deposit(500)
print()
c1.transfer(c2, 300)

print("\n========== TRANSACTION COMPLETED ==========")

# Additional tests
print("\n--- Testing validation ---")
c1.withdraw(200)        # valid
c1.withdraw(99999)      # insufficient funds
c1.deposit(-50)         # invalid amount
c1.deposit(0)           # invalid amount
c1.transfer(c1, 100)    # same account
c1.transfer(c3, -10)    # invalid amount
c3.transfer(c2, 400)    # valid transfer between others

print("\n--- Final customers ---")
print(c1)
print()
print(c2)
print()
print(c3)