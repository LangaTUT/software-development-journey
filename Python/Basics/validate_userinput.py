# print(help(str)) # displays the help documentation for the str class
# validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. usernam must not contain digits



name = input("Please enter your username: ")

if len(name) > 12:
    print("Your username can't be more than 12 characters.")
elif not name.find(" ") == -1:
    print("Your username can't contain a space.")
elif not name.isalpha():
    print("Your username can only contain letters.")
else:
    print(f"Welcome {name}!")