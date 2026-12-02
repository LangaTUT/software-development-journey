# 2D lists - a list of lists - are a way to represent data in a tabular format. 
#            Each inner list represents a row, and each element within that inner list represents a column.

drinks = ["coffee", "soda", "tea"]
dinner = ["pizza", "hamburger", "hotdog"]
dessert = ["cake", "ice cream", "pie"]

food = [drinks, dinner, dessert]

print(food)
print(food[1]) #dinner
print(food[1][2]) # hotdog
print(food[2][0]) # cake

# 2D lists are useful for representing data in a tabular format, such as a spreadsheet or a table of data.