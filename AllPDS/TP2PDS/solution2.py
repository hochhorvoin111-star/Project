# step1
shopping =  ["rice", "eggs", "milk"]
print("Start :", shopping)

# step 2
shopping.append("bread")
shopping.insert(0, "water")
print("Added :", shopping)

# step3
shopping.remove("eggs")
last = shopping.pop()
print("Removed :", last)
print("Now :", shopping)

print("First 2", shopping[:2])
print("Last 2", shopping[-2:])
print("Reversed", shopping[::-1])

# step 5
print("Is milk in the list?", "milk" in shopping) 
for i, item in enumerate(shopping, start=1):     
    print(i, item)