unit = input("Is this temperature in Celsius or Fahrenheit? (C/F): ")
temp = float(input("Enter the temperature: "))

if unit.lower() == "C":
    temp = round((9 * temp) / 5 + 32, 2)
    print(f"The temperature in Fehrenheit is: {temp}°F")
elif unit.lower() == "F":
    temp = round((temp - 32) * 5 / 9, 2)
    print(f"The temperature in Celsius is: {temp}°C")
else:
    print("Invalid unit")