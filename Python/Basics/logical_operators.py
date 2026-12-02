# Logical Operators = evaluate multiple conditions (or, and, not).
#                     or = at least one codition is true
#                     and = all conditions must be true
#                     not = reverses the result (not true not false)


# OR################
# temp = 30
# is_raining = False

# if temp > 35  or temp < 0 or is_raining:
#     print("The outdoor conditions are not suitable for a picnic.")
# else:
#     print("The outdoor conditions are suitable for a picnic.")


# AND################
# temp = 30
# is_raining = True

# if temp > 20 and is_raining:
#     print("The outdoor conditions are not suitable for a picnic.")
# else:
#     print("The outdoor conditions are suitable for a picnic.")


# NOT################
temp = 30
is_raining = False

if temp >= 28 and not is_raining:
    print("The outdoor conditions are suitable for a picnic.")
else:
    print("The outdoor conditions are not suitable for a picnic.")