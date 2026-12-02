# Tuple = collection which is ordered and unchangable
#    used to group related data together

student = ("John", 25, "Male")

print(student.count("John")) # 1
print(student.index("Male")) # 2

for x in student:
    print(x)

if "John" in student:
    print("John is here")