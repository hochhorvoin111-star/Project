# step 1
football_list = ["Dara", "Vibol", "Kosal", "Dara", "Bopha"] 
football = set(football_list) 
print("List size:", len(football_list), "| Set size:", len(football))

# step 2
music = {"Sophea", "Kosal", "Malis", "Dara"}

# step 3
print("Both clubs    :", sorted(football & music))  # intersection
print("Any club      :", sorted(football | music))   # union
print("Football only :", sorted(football - music))  #difference
print("Exactly one   :", sorted(football ^ music))   # symmetric difference

# step  4 
music.add("Chenda")
music.discard("Malis")
print("Music now     :", sorted(music))
print("Is Vibol in music?", "Vibol" in music)
