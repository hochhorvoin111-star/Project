""" Practice 4: Mobile Phone Management """

class MobilePhone:
    def __init__(self, brand, model, battery):
        self.__brand = brand
        self.__model = model
        # Keep battery within 0-100 from the start
        if battery < 0:
            print("Error: Battery cannot be negative. Set to 0.")
            self.__battery = 0
        elif battery > 100:
            print("Error: Battery cannot exceed 100. Set to 100.")
            self.__battery = 100
        else:
            self.__battery = battery

    # Getters
    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery

    # Charge the battery (max 100%)
    def charge(self, amount):
        if amount < 0:
            print("Error: Charge amount cannot be negative.")
            return
        print(f"Charging : {amount}%")
        self.__battery = min(100, self.__battery + amount)
        print(f"New Battery : {self.__battery}%")

    # Use the battery (min 0%)
    def use_battery(self, amount):
        if amount < 0:
            print("Error: Usage amount cannot be negative.")
            return
        print(f"Using : {amount}%")
        self.__battery = max(0, self.__battery - amount)
        print(f"New Battery : {self.__battery}%")

    def __str__(self):
        return (f"Brand : {self.__brand}\n"
                f"Model : {self.__model}\n"
                f"Battery : {self.__battery}%")


# Create phones
phone1 = MobilePhone("Samsung", "Galaxy S24", 80)
phone2 = MobilePhone("Apple", "iPhone 15", 50)

# Matches the expected output
print(phone1)
print()
phone1.charge(10)

# Additional tests
print("\n--- Testing limits ---")
phone1.charge(50)           # would exceed 100, capped at 100
phone1.use_battery(30)      # 70
phone1.use_battery(200)     # would go below 0, capped at 0
phone1.charge(-5)           # rejected

print("\n--- Second phone ---")
print(phone2)