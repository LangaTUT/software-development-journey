# WEIGHT CONVERTER
weight = float(input("Enter weight: "))
unit = input("Enter unit (k or l): ")

if unit.lower() == "k":
    converted_weight = weight * 2.20462
    print(f"{weight} kilograms is equal to {converted_weight:.2f} pounds.")
elif unit.lower() == "l":
    converted_weight = weight / 2.20462
    print(f"{weight} pounds is equal to {converted_weight:.2f} kilograms.")
else:
    print("Invalid unit. Please enter 'k' for kilograms or 'l' for pounds.")