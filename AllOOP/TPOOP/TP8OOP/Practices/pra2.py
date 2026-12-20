""" Practice 2: Banking System """
from abc import ABC, abstractmethod

# Abstract Parent Class
class BankAccount(ABC):
    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def check_balance(self):
        return self.balance


# Implement two child classes
class SavingAccount(BankAccount):
    def deposit(self, amount):
        if amount <= 0:
            print("Error: deposit must be positive.")
            return
        self.balance += amount
        print(f"Saving: deposited {amount}. Balance = {self.balance}")

    def withdraw(self, amount):
        if amount <=0:
            print("Error: Withdraw must be positive.")
        elif amount > self.balance:
            print("Error: Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Saving: withdraw {amount}. Balance = {self.balance}")


class CurrentAccount(BankAccount):
    FEE = 1  # fee charged on every withdrawal

    def deposit(self, amount):
        if amount <= 0:
            print("Error: deposit must be positive.")
            return
        self.balance += amount
        print(f"Current: deposited {amount}. Balance = {self.balance}")

    def withdraw(self, amount):
        total = amount + self.FEE
        if amount <= 0:
            print("Error: withdrawal must be positive.")
        elif total > self.balance:
            print("Error: insufficient balance (fee included).")
        else:
            self.balance -= total
            print(f"Current: withdrew {amount} + fee {self.FEE}. Balance = {self.balance}")


# Create account object
s = SavingAccount(1000)
c = CurrentAccount(500)

# Test both account using a loop
for acc in (s, c):
    acc.deposit(200)
    acc.deposit(-50)      # rejected
    acc.withdraw(300)
    acc.withdraw(5000)    # rejected
    print("Balance:", acc.check_balance(), "\n")


