# EXERCISE 1#######################
# how many friends do you have?

# friends = 10

# friends = friends + 1 #which can also be written as friends += 1
# friends = friends - 2 #whihch can also be written as friends -= 2
# friends = friends * 3 #which can also be written as friends *= 3
# friends = friends / 2 #which can also be written as friends /= 2
# friends = friends ** 2 #which can also be written as friends **= 2
# friends = friends % 3 #which can also be written as friends %= 3

# print(f"You have {friends} friend(s).") # Output: You have 1 friends.

# EXERCISE 2#######################
# round off, absolute value, power, maximum, minimum
x = 3.14
y = 4
z = 5

# result = round(x) #round off x to the nearest integer
# result = abs(y) # which can also be written as result = abs(-y) opposite of y
# result = pow(y, 2) # which can also be written as result = y ** 2
# result = max(x, y, z) #find maximum value among x, y, and z
# result = min(x, y, z) #find minimum value among x, y, and z

# print(result)

# EXERCISE 3#######################
# import math
# x = 9.1
# print(math.sqrt(16)) # Output: 4.0
# print(math.pi) #which is the mathematical constant pi, approximately 3.14159
# print(math.e) #which is Euler's number, approximately 2.71828
# print(math.sqrt(x)) #which is the square root of x, approximately 3.01662
# print(math.ceil(x)) # Output: 10 which rounds up to the nearest integer
# print(math.floor(x)) # Output: 9 which rounds down to the nearest integer

# EXERCISE 4#######################
# calc the circumference of a circle
# import math
# radius = float(input("Enter the radius of the circle: "))
# circumference = 2 * math.pi * radius
# print(f"The circumference of the circle is:, {circumference:.2f}") # Output: The circumference of the circle is: [circumference]


# EXERCISE 5#######################
# calc the area of a circle
# import math
# radius = float(input("Enter the radius of the circle: "))
# area = math.pi * radius ** 2
# print(f"The area of the circle is: {area:.2f}cm^2") # Output: The area of the circle is: [area]

# EXERCISE 6#######################
# calc the hypotenuse of a right triangle using the Pythagorean theorem
import math
a = float(input("Enter the length of side a: "))
b = float(input("Enter the length of side b: "))
c = math.sqrt(a**2 + b**2)
print(f"The length of the hypotenuse is: {c:.2f}") # Output: The length of the hypotenuse is: [c]