# **kwargs = parameter that will pack all arguments into a dictionary
#            uaeful so that a function can accept a varying amount of keyword arguments

def hello(**kwargs):
    print("Hello", end=" ")
    for key, value in kwargs.items():
        print(value, end=" ")
    print()

hello(first="John", middle="Fitzgerald", last="Kennedy")
hello(title="Mr", first="John", middle="Fitzgerald", last="Kennedy")
