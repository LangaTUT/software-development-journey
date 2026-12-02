# Keyword arguments = arguments preceded by an identifier when we pass them to a function. The order of the arguments doesn't matter, unlike positional arguments.
#                     The order of the arguments doesn't matter, unlike positional arguments.
#                     Python knows the names of the arguments that our function receives, so we can use this to our advantage when we call a function.

def hello(first, middle, last):
    print("Hello " + first + " " + middle + " " + last + "!")

hello(last="Mabaso", first="Thobeka", middle="Thobe")