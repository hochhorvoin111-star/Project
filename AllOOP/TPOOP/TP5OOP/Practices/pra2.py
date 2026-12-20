"""
Practice 2: Bank Account
Goal: practice class attributes, instance attributes and instance methods.
Rules:
  - deposit amount must be positive
  - withdrawal amount must be positive
  - withdrawal cannot be more than the balance
"""

class BankAccount:
    """A class that represents a bank account."""

    # Class attribute: same bank for all accounts
    bank_name = "ITC Bank"

    def __init__(self, owner, account_number, balance):
        """Constructor: set the owner, account number and starting balance."""
        self.owner = owner
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        """Add money to the account (amount must be positive)."""
        if amount <= 0:
            print("Error: deposit amount must be positive.")
            return                 # stop here, do not change the balance
        self.balance += amount

    def withdraw(self, amount):
        """Take money out of the account (checks the rules first)."""
        if amount <= 0:
            print("Error: withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print("Error: insufficient funds.")
            return
        self.balance -= amount

    def display_balance(self):
        """Return the current balance as text."""
        return f"${self.balance}"


# Create two bank account objects
acc1 = BankAccount("Visal", "ACC001", 1000)
acc2 = BankAccount("Dara", "ACC002", 500)

# Show account information
print(f"Bank : {BankAccount.bank_name}")
print(f"Account Owner : {acc1.owner}")
print(f"Initial Balance : {acc1.display_balance()}")
print()

# Test deposit
acc1.deposit(500)
print("Deposit : $500")
print(f"New Balance : {acc1.display_balance()}")
print()

# Test withdrawal
acc1.withdraw(200)
print("Withdraw : $200")
print(f"Final Balance : {acc1.display_balance()}")

# Test the error rules on account 2
print("\nValidation tests:")
acc2.deposit(-50)       # negative deposit  -> error
acc2.withdraw(-10)      # negative withdraw -> error
acc2.withdraw(10000)    # more than balance -> error