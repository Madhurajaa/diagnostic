import argparse

def km_to_miles(km):
    """Convert kilometers to miles."""
    if km < 0:
        raise ValueError("Kilometers cannot be negative.")
    return km * 0.621371


def miles_to_km(miles):
    """Convert miles to kilometers."""
    if miles < 0:
        raise ValueError("Miles cannot be negative.")
    return miles / 0.621371


def kg_to_pounds(kg):
    """Convert kilograms to pounds."""
    if kg < 0:
        raise ValueError("Kilograms cannot be negative.")
    return kg * 2.20462


def pounds_to_kg(pounds):
    """Convert pounds to kilograms."""
    if pounds < 0:
        raise ValueError("Pounds cannot be negative.")
    return pounds / 2.20462


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit."""
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9

def rupees_to_dollars(rupees):
    """Convert Indian Rupees to US Dollars."""
    if rupees < 0:
        raise ValueError("Rupees cannot be negative.")
    return rupees / 83


def dollars_to_rupees(dollars):
    """Convert US Dollars to Indian Rupees."""
    if dollars < 0:
        raise ValueError("Dollars cannot be negative.")
    return dollars * 83



def get_number(message):
    """Read a valid numeric input from the user."""
    while True:
        try:
            value = float(input(message))
            return value
        except ValueError:
         print("Invalid input. Please enter a number.")

def cli_main():
    parser = argparse.ArgumentParser(description="Unit converter")

    parser.add_argument(
        "--from",
        dest="from_unit",
        required=True,
        help="Unit to convert from"
    )

    parser.add_argument(
        "--to",
        dest="to_unit",
        required=True,
        help="Unit to convert to"
    )

    parser.add_argument(
        "--value",
        type=float,
        required=True,
        help="Value to convert"
    )

    args = parser.parse_args()
    conversions = {
        ("km", "miles"): (km_to_miles, "km", "miles"),
        ("miles", "km"): (miles_to_km, "miles", "km"),
        ("kg", "pounds"): (kg_to_pounds, "kg", "pounds"),
        ("pounds", "kg"): (pounds_to_kg, "pounds", "kg"),
        ("°C", "°F"): (celsius_to_fahrenheit, "°C", "°F"),
        ("°F", "°C"): (fahrenheit_to_celsius, "°F", "°C"),
        ("₹", "$"): (rupees_to_dollars, "₹", "$"),
        ("$", "₹"): (dollars_to_rupees, "$", "₹"),
    }
    key = (args.from_unit, args.to_unit)

    if key not in conversions:
        parser.error(
            f"Invalid conversion: {args.from_unit} to {args.to_unit}"
        )
    function, input_unit, output_unit = conversions[key]
    result = function(args.value)

    print(
        f"{args.value} {input_unit} = "
        f"{result:.2f} {output_unit}"
    )

def main():
    """Display the menu and perform unit conversions."""

    conversions = {
    "1": {
        "prompt": "Enter the Distance in kilometer: ",
        "function": km_to_miles,
        "input_unit": "km",
        "output_unit": "miles",
    },
    "2": {
        "prompt": "Enter the Distance in miles: ",
        "function": miles_to_km,
        "input_unit": "miles",
        "output_unit": "km",
    },
    "3": {
        "prompt": "Enter weight in kilograms: ",
        "function": kg_to_pounds,
        "input_unit": "kg",
        "output_unit": "pounds",
    },
    "4": {
        "prompt": "Enter weight in pounds: ",
        "function": pounds_to_kg,
        "input_unit": "pounds",
        "output_unit": "kg",
    },
    "5": {
        "prompt": "Enter temperature in Celsius: ",
        "function": celsius_to_fahrenheit,
        "input_unit": "°C",
        "output_unit": "°F",
    },
    "6": {
        "prompt": "Enter temperature in Fahrenheit: ",
        "function": fahrenheit_to_celsius,
        "input_unit": "°F",
        "output_unit": "°C",
    },
    "7": {
        "prompt": "Enter amount in Rupees: ",
        "function": rupees_to_dollars,
        "input_unit": "₹",
        "output_unit": "$",
    },
    "8": {
        "prompt": "Enter amount in Dollars: ",
        "function": dollars_to_rupees,
        "input_unit": "$",
        "output_unit": "₹",
    }
}

    while True:
        print("\nUnit Converter")
        print("1. Kilometer to Miles")
        print("2. Miles to Kilometers")
        print("3. Kilograms to Pounds")
        print("4. Pounds to Kilograms")
        print("5. Celsius to Fahrenheit")
        print("6. Fahrenheit to Celsius")
        print("7. Rupees to Dollars")
        print("8. Dollars to Rupees")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice in conversions:
            conversion = conversions[choice]
            value = get_number(conversion["prompt"])
            result = conversion["function"](value)
            print(f"{value} {conversion['input_unit']} = {result:.2f} {conversion['output_unit']}")
        elif choice == "9":
            print("Exiting conversion...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--interactive", action="store_true")

    args, remaining = parser.parse_known_args()

    if args.interactive:
        main()
    else:
        cli_main()
