# Step 1
days  = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"] 
temps = [31, 33, 29, 34, 35, 32, 30] 

# step 2
print("Number of days:", len(temps))
print("First day:", days[0], temps[0]) 
print("Last day :", days[6], temps[-1]) 

# step 3
print("Highest:", max(temps)) 
print("Lowest :", min(temps)) 
average = sum(temps) / len(temps) 
print("Average:", round(average, 1))

# step 4

hottest = temps.index(max(temps)) 
# print(hottest)  4
print("Hottest day:", days[hottest]) 

# step 5
print("Sorted :", sorted(temps)) 
print("Original:", temps) 