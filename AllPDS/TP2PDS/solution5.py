# step 1
prices = {"apple": 0.50, "banana": 0.25, "mango": 1.00}
print("Price of mango:", prices["mango"])

# step 2
prices["orange"] = 0.75
prices["apple"] = 0.60
del prices["banana"]
print("Prices:", prices)

# step 3
print("Prices of grape:", prices.get("grape", "not sold"))

# step 4
for fruit, price in prices.items():
    print(f"{fruit:<7} ${price:.2f}")

# step 5
basket = {"apple": 4, "mango": 2, "orange": 3}
total = 0
for fruit,qty in basket.items():
    total = total + prices[fruit] * qty
print(f"Total bill: ${total:.2f}")