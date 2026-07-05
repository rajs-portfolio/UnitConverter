def length_converter():
    print("\nLength Converter")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")

    choice = input("Choose: ")

    if choice == "1":
        km = float(input("Enter kilometers: "))
        print(f"{km} km = {km * 0.621371:.2f} miles")

    elif choice == "2":
        miles = float(input("Enter miles: "))
        print(f"{miles} miles = {miles / 0.621371:.2f} km")

    else:
        print("Invalid choice")


def weight_converter():
    print("\nWeight Converter")
    print("1. Kilograms to Pounds")
    print("2. Pounds to Kilograms")

    choice = input("Choose: ")

    if choice == "1":
        kg = float(input("Enter kilograms: "))
        print(f"{kg} kg = {kg * 2.20462:.2f} lbs")

    elif choice == "2":
        lbs = float(input("Enter pounds: "))
        print(f"{lbs} lbs = {lbs / 2.20462:.2f} kg")

    else:
        print("Invalid choice")


def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Choose: ")

    if choice == "1":
        c = float(input("Enter Celsius: "))
        print(f"{c}°C = {(c * 9/5) + 32:.2f}°F")

    elif choice == "2":
        f = float(input("Enter Fahrenheit: "))
        print(f"{f}°F = {(f - 32) * 5/9:.2f}°C")

    else:
        print("Invalid choice")


while True:
    print("\n===== UNIT CONVERTER =====")
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        length_converter()

    elif choice == "2":
        weight_converter()

    elif choice == "3":
        temperature_converter()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid option.")
