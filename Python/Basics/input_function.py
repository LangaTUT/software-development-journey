# input() = A function that prompts the user to enter data
#           Returns the entered data as a string

name = input("What is your name? ")
age = int(input("How old are you? "))

print(f"Hello, {name}!")  # Output: Hello, [name]!
print(f"You are {age} years old.")  # Output: You are [age] years old.



# exercise 1 rectangle area calc
length = float(input("Provide the length of the rectangle: "))
width = float(input("Provide the width of the rectangle: "))
area = length * width
print(f"The area of the rectangle is: {area}") # Output: The area of the rectangle is: [area]


# exercise 2 shopping cart program
item = input("What item would you like to purchase? ")
price = float(input("What is the price of the item? "))
quantity = int(input("How many items would you like to purchase? "))
total = price * quantity

print(f"You have purchased {quantity} {item}(s) for a total of R{total:.2f} ") # Output: You have purchased [quantity] [item](s) for a total of R[total]


# exercise 3 madlibs game
# word game where you create a story by filling in the blanks with user-provided words.
adjective1 = input("Enter an adjective (description): ")
noun1 = input("Enter a noun (person, place, or thing: ")
adjective2 = input("Enter an adjective (description): ")
verb1 = input("Enter a verb ending with 'ing' (action): ")
adjective3 = input("Enter an adjective (description): ")

print(f"Today i went to a {adjective1} zoo.")
print(f"In an exhibit, i saw a {noun1}")
print(f"{noun1} was {adjective2} and {verb1}")
print(f"I was {adjective3}!")
