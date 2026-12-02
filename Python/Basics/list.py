# List = is used to store multiple items in a single viariable.

food = ["Pizza", "Hamburger", "Hotdog"]

print(food[0]) # Pizza
print(food[1]) # Hamburger
print(food[2]) # Hotdog

# change one of the items in the list
food[0] = "Sushi"

print(food[0]) # Sushi
print("     ")


# print all elements in the list
for i in food:
    print(i)

food.append("Ice Cream") # add to the end of the list
food.remove("Hotdog") # remove from the list
food.pop() # remove the last item in the list
food.insert(0, "Pasta") # insert at a specific index
food.sort() # sort the list
food.clear() # clear the list