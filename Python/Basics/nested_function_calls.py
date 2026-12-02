# nested function calls = function calls inside other function calls. 
#                 innermost function calls are resolved first.
#                 return values from resolved function calls are used as arguments in the next outer function calls.

num = input("Enter a whole positive number: ")
num = float(num)
num = abs(num)
num = round(num)
print(num)

# same as above but with nested function calls
print(round(abs(float(input("Enter a whole positive number: ")))))