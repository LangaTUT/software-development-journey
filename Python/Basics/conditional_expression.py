# Conditional expression = A one-line shortcut for the if-else statement (ternary operator)
#                          Print or assign one of two values based on a condition.
#                          X if condition else Y

# Exercise 1 #####################
num = 5

print("Positive" if num > 0 else "Negative")
result = "EVEN" if num % 2 == 0 else "ODD"
print(result)

# EXERCISE 2 #####################
a = 10
b = 20

print("A" if a > b else "B" if b > a else "A and B are equal")

# EXERCISE 3 #####################
age = 25

print("You are an adult" if age >= 18 else "You are a minor")

# Exercise 4 #####################
temp = 20
print("Its's hot!" if temp > 20 else "It's cold!")

# Exercise 5 #####################
name = "Thobeka"

print(f"Hello, {name}" if name == "Mbali" else "Hello, Stranger!")