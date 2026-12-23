

def convert_temperature(value, source, target):
    if source == "C":
        kelvin = value + 273.15
    elif source == "F":
        kelvin = (value - 32) * 5 / 9 + 273.15
    else:
        kelvin = value

    if kelvin < 0:
        raise ValueError("Temperature cannot be below 0 K")

    if target == "C":
        return kelvin - 273.15
    elif target == "F":
        return (kelvin - 273.15) * 9 / 5 + 32
    return kelvin


def get_value():
    while True:
        try:
            return float(input("Enter value: "))
        except ValueError:
            print("Invalid input! Please enter a number.")


def main():
    print("SMART UNIT CONVERTER")
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")

    choice = input("Choose category: ")

    if choice == "1":
        units = {"km": 1000, "m": 1, "cm": 0.01, "inch": 0.0254}
        source = input("From (km/m/cm/inch): ").lower()
        target = input("To (km/m/cm/inch): ").lower()
        if source not in units or target not in units:
            print("Invalid unit!")
            return
        value = get_value()
        result = value * units[source] / units[target]

    elif choice == "2":
        units = {"kg": 1, "g": 0.001, "lb": 0.453592}
        source = input("From (kg/g/lb): ").lower()
        target = input("To (kg/g/lb): ").lower()
        if source not in units or target not in units:
            print("Invalid unit!")
            return
        value = get_value()
        result = value * units[source] / units[target]

    elif choice == "3":
        source = input("From (C/F/K): ").upper()
        target = input("To (C/F/K): ").upper()
        if source not in ["C", "F", "K"] or target not in ["C", "F", "K"]:
            print("Invalid unit!")
            return
        value = get_value()
        try:
            result = convert_temperature(value, source, target)
        except ValueError as error:
            print(error)
            return

    else:
        print("Invalid choice!")
        return

    print("Converted value:", round(result, 4))


if __name__ == "__main__":
    main()
