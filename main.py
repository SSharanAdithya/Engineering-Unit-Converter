"""A simple unit converter for common engineering measurements."""


def show_menu():
    print("\n================================")
    print("     ENGINEERING UNIT CONVERTER")
    print("================================")
    print("1. Metres to Centimetres")
    print("2. Centimetres to Metres")
    print("3. Kilometres to Metres")
    print("4. Kilograms to Grams")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "7":
            print("Thank you for using the Unit Converter!")
            break

        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("Please enter a number from 1 to 7.")
            continue

        try:
            value = float(input("Enter the value to convert: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == "1":
            result = value * 100
            print(f"{value:g} metres = {result:g} centimetres")
        elif choice == "2":
            result = value / 100
            print(f"{value:g} centimetres = {result:g} metres")
        elif choice == "3":
            result = value * 1000
            print(f"{value:g} kilometres = {result:g} metres")
        elif choice == "4":
            result = value * 1000
            print(f"{value:g} kilograms = {result:g} grams")
        elif choice == "5":
            result = (value * 9 / 5) + 32
            print(f"{value:g} degrees Celsius = {result:.2f} degrees Fahrenheit")
        elif choice == "6":
            result = (value - 32) * 5 / 9
            print(f"{value:g} degrees Fahrenheit = {result:.2f} degrees Celsius")


if __name__ == "__main__":
    main()
