""" Practice 4: Banking System """
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Error: Deposit amount must be positive.")
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Error: Withdrawal amount must be positive.")
            return False
        if amount > self.balance:
            print(f"Error: Insufficient funds. Balance is {self.balance}.")
            return False
        self.balance -= amount
        return True


class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate           # percent

    def calculate_interest(self):
        return self.balance * self.interest_rate / 100

    def display_info(self):
        print("Savings Account")
        print(f"Owner : {self.owner}")
        print(f"Balance : {self.balance}")
        print(f"Interest Rate : {self.interest_rate}%")
        print(f"Interest : {self.calculate_interest():.0f}")


class CurrentAccount(Account):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):                      # override
        if amount <= 0:
            print("Error: Withdrawal amount must be positive.")
            return False
        if amount > self.balance + self.overdraft_limit:
            print(f"Error: Exceeds overdraft limit. "
                  f"Maximum withdrawal is {self.balance + self.overdraft_limit}.")
            return False
        self.balance -= amount                       # balance may go negative
        return True

    def display_info(self):
        print("Current Account")
        print(f"Owner : {self.owner}")
        print(f"Balance : {self.balance}")
        print(f"Overdraft Limit : {self.overdraft_limit}")


# Expected output
savings = SavingsAccount("Visal", 2000, 5)
current = CurrentAccount("Dara", 2000, 500)

savings.display_info()
print()
current.display_info()
print()

# Test both account types
print("---------- Tests ----------")
savings.withdraw(2500)      # rejected: more than the balance
savings.withdraw(500)       # accepted: 2000 -> 1500
savings.deposit(500)        # accepted: back to 2000

current.withdraw(2300)      # accepted: balance becomes -300 (within overdraft)
print("Current balance:", current.balance)
current.withdraw(300)       # rejected: would reach -600, past the -500 limit
current.deposit(800)        # balance becomes 500
print("Current balance:", current.balance)