
import math


def convert_length(value, from_unit, to_unit):
    """Convert a length value between km, m, cm and inch."""

    units = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "inch": 0.0254
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown length unit!")

    meters = value * units[from_unit]
    return meters / units[to_unit]


def convert_weight(value, from_unit, to_unit):
    """Convert weight between kg, g and lb."""

    units = {
        "kg": 1,
        "g": 0.001,
        "lb": 0.45359237
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown weight unit!")

    kilograms = value * units[from_unit]
    return kilograms / units[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius, Fahrenheit and Kelvin."""

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in ("c", "f", "k"):
        raise ValueError("Unknown temperature unit!")

    if to_unit not in ("c", "f", "k"):
        raise ValueError("Unknown temperature unit!")

    # First convert the input temperature to Kelvin.
    if from_unit == "c":
        kelvin = value + 273.15
    elif from_unit == "f":
        kelvin = (value + 459.67) * 5 / 9
    else:
        kelvin = value

    # Check absolute zero.
    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero!")

    # Convert Kelvin to the required unit.
    if to_unit == "c":
        return kelvin - 273.15
    elif to_unit == "f":
        return kelvin * 9 / 5 - 459.67
    else:
        return kelvin


def get_number():
    """Read a valid numeric value from the user."""

    while True:
        try:
            value = float(input("Enter value: "))

            if not math.isfinite(value):
                raise ValueError

            return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")


def main():
    """Display the menu and run the unit converter."""

    while True:
        print("\n===== SMART UNIT CONVERTER =====")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "4":
            print("Thank you for using Smart Unit Converter!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice! Please select 1, 2, 3 or 4.")
            continue

        try:
            if choice == "1":
                print("Available units: km, m, cm, inch")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                value = get_number()
                result = convert_length(value, from_unit, to_unit)

            elif choice == "2":
                print("Available units: kg, g, lb")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                value = get_number()
                result = convert_weight(value, from_unit, to_unit)

            else:
                print("Available units: C, F, K")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                value = get_number()
                result = convert_temperature(value, from_unit, to_unit)

            print(f"Result: {value:g} {from_unit} = {result:.4f} {to_unit}")

        except ValueError as error:
            print(f"Error: {error}")

        again = input("\nDo you want to convert again? (yes/no): ").strip().lower()

        if again not in ("yes", "y"):
            print("Thank you for using Smart Unit Converter!")
            break


if __name__ == "__main__":
    main()

import math


def convert_length(value, from_unit, to_unit):
    """Convert a length value between km, m, cm and inch."""

    units = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "inch": 0.0254
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown length unit!")

    meters = value * units[from_unit]
    return meters / units[to_unit]


def convert_weight(value, from_unit, to_unit):
    """Convert weight between kg, g and lb."""

    units = {
        "kg": 1,
        "g": 0.001,
        "lb": 0.45359237
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown weight unit!")

    kilograms = value * units[from_unit]
    return kilograms / units[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius, Fahrenheit and Kelvin."""

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in ("c", "f", "k"):
        raise ValueError("Unknown temperature unit!")

    if to_unit not in ("c", "f", "k"):
        raise ValueError("Unknown temperature unit!")

    # First convert the input temperature to Kelvin.
    if from_unit == "c":
        kelvin = value + 273.15
    elif from_unit == "f":
        kelvin = (value + 459.67) * 5 / 9
    else:
        kelvin = value

    # Check absolute zero.
    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero!")

    # Convert Kelvin to the required unit.
    if to_unit == "c":
        return kelvin - 273.15
    elif to_unit == "f":
        return kelvin * 9 / 5 - 459.67
    else:
        return kelvin


def get_number():
    """Read a valid numeric value from the user."""

    while True:
        try:
            value = float(input("Enter value: "))

            if not math.isfinite(value):
                raise ValueError

            return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")


def main():
    """Display the menu and run the unit converter."""

    while True:
        print("\n===== SMART UNIT CONVERTER =====")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "4":
            print("Thank you for using Smart Unit Converter!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice! Please select 1, 2, 3 or 4.")
            continue

        try:
            if choice == "1":
                print("Available units: km, m, cm, inch")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                value = get_number()
                result = convert_length(value, from_unit, to_unit)

            elif choice == "2":
                print("Available units: kg, g, lb")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                value = get_number()
                result = convert_weight(value, from_unit, to_unit)

            else:
                print("Available units: C, F, K")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                value = get_number()
                result = convert_temperature(value, from_unit, to_unit)

            print(f"Result: {value:g} {from_unit} = {result:.4f} {to_unit}")

        except ValueError as error:
            print(f"Error: {error}")

        again = input("\nDo you want to convert again? (yes/no): ").strip().lower()

        if again not in ("yes", "y"):
            print("Thank you for using Smart Unit Converter!")
            break


if __name__ == "__main__":
    main()
