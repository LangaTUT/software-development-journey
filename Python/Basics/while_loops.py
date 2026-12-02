# while loops = a statement that will execute it's block of code,
#               as long as it's condition remains true

name = ""

while not name:
    name = input("What is your name? ")
    age = input("How old are you? ")

print(f"Hello {name}, you are {age} years old.")
    