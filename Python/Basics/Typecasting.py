# Typecasting = the process of converting one data type to another data type 
#               str(), int(), float(), bool()

name = "Thobeka"
age = 16
gpa = 4.5
is_student = True

print(type(name))  # Output: <class 'str'>
print(type(age))  # Output: <class 'int'>
print(type(gpa))  # Output: <class 'float'>
print(type(is_student))  # Output: <class 'bool'>


# now let's convert the data types
age = float(age)  # Convert age from int to float
gpa = int(gpa)  # Convert gpa from float to int
is_student = str(is_student)  # Convert is_student from bool to str


print(type(age))  # Output: <class 'float'>
print(type(gpa))  # Output: <class 'int'>   
print(type(is_student))  # Output: <class 'str'>