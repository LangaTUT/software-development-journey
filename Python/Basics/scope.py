# scope = the region that a variable is recognized. 
#         A variable is only available from inside the region it is created. This is called "scope".
#         A global and locally scoped version of a variable can be created.

name = "Thobeka" # global scope (available everywhere inside and outside of functions)

def display_name():
    name = "Thobe" # local scope (available only inside of the function)
    print(name)

display_name()
print(name)
