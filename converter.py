def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles/0.621371

def kg_to_pounds(kg):
    return kg * 2.20462


def pounds_to_kg(pounds):
    return pounds / 2.20462

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def rupees_to_dollars(rupees):
    return rupees / 83


def dollars_to_rupees(dollars):
    return dollars * 83    

def main():

    while True:

        print("\n Unit Converter")
        print("1.Kilometer to Miles")
        print("2.Miles to Kilometers")
        print("3.Kilograms to Pounds")
        print("4.Pounds to Kilograms")
        print("5.Celsius to Fahrenheit")
        print("6.Fahrenheit to Celsius")
        print("7.Rupees to Dollars")
        print("8.Dollars to Rupees")
        print("9.Exit")

        choice = input("Enter your choice : ")
        if choice == "1":
           km = float(input("Enter the Disatnce in kilometer :"))
           print(f"{km} km = {km_to_miles(km):.2f} miles")


        elif choice =="2":  
             miles = float(input("Enter the Distance in miles :"))
             print(f"{miles} miles = {miles_to_km(miles):.2f} km")

        elif choice == "3":
             kg = float(input("Enter weight in kilograms: "))
             print(f"{kg} kg = {kg_to_pounds(kg):.2f} pounds")

        elif choice == "4":
             pounds = float(input("Enter weight in pounds: "))
             print(f"{pounds} pounds = {pounds_to_kg(pounds):.2f} kg")

        elif choice == "5":
            c = float(input("Enter temperature in Celsius: "))
            print(f"{c}°C = {celsius_to_fahrenheit(c):.2f}°F")

        elif choice == "6":
            f = float(input("Enter temperature in Fahrenheit: "))
            print(f"{f}°F = {fahrenheit_to_celsius(f):.2f}°C")

        elif choice == "7":
            rupees = float(input("Enter amount in Rupees: "))
            print(f"₹{rupees} = ${rupees_to_dollars(rupees):.2f}") 

        elif choice == "8":
            dollars = float(input("Enter amount in Dollars: "))
            print(f"${dollars} = ₹{dollars_to_rupees(dollars):.2f}")
       

        elif choice == "9":
            print("Exiting conversion...")

            break 

        else:
            print("Invalid choice")

main()            