# set = collection which is unordered and unindexed. No duplicate values

utensils = {"fork", "spoon", "knife"}


# utensils.add("napkin") # add an item to the set
# utensils.remove("fork") # remove an item from the set
# utensils.clear() # clear all items in the set

dishes = {"bowl", "plate", "cup", "knife"}
# utensils.update(dishes) # add all items from dishes to utensils
# dinner_table = utensils.union(dishes) # combine utensils and dishes into a new set

print(utensils.difference(dishes)) # items in utensils but not in dishes
print(utensils.intersection(dishes)) # items in both utensils and dishes

# for x in utensils:
#     print(x)