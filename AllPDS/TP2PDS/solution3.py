# step 1  
student = ("Dara", 20, 3.45)
print("Name: ", student[0])

# step 2
name, age, gpa = student 
print(name, "is", age, "years old, GPA", gpa) 

# step 3
students = [("Dara", 20, 3.45), ("Sophea", 21, 3.92),             
            ("Vibol", 19, 3.10), ("Malis", 22, 3.78)] 
for name, age, gpa in students:     
    print(name, age, gpa) 

# step 4
ranking = sorted(students, key=lambda s: s[2], reverse=True) 
print("Best student:", ranking[0][0]) 

# step 5
try:
    student[2] = 4.0 
except TypeError as error:     
    print("Error:", error)