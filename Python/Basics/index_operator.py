# index operator [] = gives access to a sequence's element at a given index. 
                    # The index operator is used with sequences like lists, tuples, and strings to retrieve or modify elements based on their position in the sequence.

name = "thobeka"

if (name[0].islower()):
    name = name.capitalize()

print(name) # ThobekA

###############OR#############
first_name = name[0:6] # slicing the string to get the first 6 characters
my_name = name[2:5].upper() # slicing the string to get the characters from index 2 to 4
last_name = name[6].lower() # slicing the string to get the last character
print(my_name) # OBE
print(first_name) # Thobek
print(last_name) # a