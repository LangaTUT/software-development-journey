# str.format() = optional method that gives users more control when displaying output. 
#                It can be used to format strings, numbers, and other data types in a more readable and customizable way.

# animal = "cow"
# item = "moon"

# print("The {} jumped over the {}".format(animal, item)) 
# print("The {1} jumped over the {0}".format(animal, item)) # The moon jumped over the cow
# print("The {animal} jumped over the {item}".format(animal = "cow", item = "moon"))

text = "The {} jumped over the {}"
print(text.format("cow", "moon"))

#############or#############
name = "Thobeka"

print ("Hello, my name is {}".format(name)) # Hello, my name is Thobeka
print ("Hello, my name is {:10}. Nice to meet you".format(name)) # Hello, my name is Thobeka   . Nice to meet you
print ("Hello, my name is {:<10}. Nice to meet you".format(name)) # Hello, my name is Thobeka . Nice to meet you
print ("Hello, my name is {:>10}. Nice to meet you".format(name)) # Hello, my name is    Thobeka. Nice to meet you\
print ("Hello, my name is {:^10}. Nice to meet you".format(name)) # Hello, my name is  Thobeka  . Nice to meet you
print ("Hello, my name is {:*^10}. Nice to meet you".format(name)) # Hello, my name is *Thobeka*. Nice to meet you
print ("Hello, my name is {:*<10}. Nice to meet you".format(name)) # Hello, my name is Thobeka***. Nice to meet you
print ("Hello, my name is {:*>10}. Nice to meet you".format(name)) # Hello, my name is ***Thobeka. Nice to meet you


###########OR############
number = 1000

print("The number pi is {:.2f}".format(3.14159)) # The number pi is 3.14
print("The number pi is {:.2e}".format(3.14159)) # The number pi is 3.14e+00
print("The number pi is {:,}".format(1000000)) # The number pi is 1,000,000
print("The number pi is {:b}".format(15)) # The number pi is 1111
print("The number pi is {:o}".format(15)) # The number pi is 17
print("The number pi is {:x}".format(15)) # The number pi is f
print("The number pi is {:X}".format(15)) # The number pi is F
print("The number pi is {:d}".format(15)) # The number pi is 15
print("The number pi is {:f}".format(15)) # The number pi is 15.000000
