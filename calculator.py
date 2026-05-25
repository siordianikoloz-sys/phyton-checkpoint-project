import math
while True:
    print("==================")
    print("Area Calculator 📐")
    print("==================")
    print()
    print("1) Triangle")
    print("2) Rectangle")
    print("3) Square")
    print("4) Circle")
    print("5) Quit")
    print()

    # Get the user's choice
    choice = input("Which shape: ")
    print()  # Adds a blank line for clean formatting

    # 1) Triangle
    if choice == "1":
        base = float(input("Base: "))
        height = float(input("Height: "))
        area = (base * height) / 2
        print(f"\nThe area is {area}\n")

    # 2) Rectangle
    elif choice == "2":
        length = float(input("Length: "))
        width = float(input("Width: "))
        area = length * width
        print(f"\nThe area is {area}\n")

    # 3) Square
    elif choice == "3":
        side = float(input("Side: "))
        area = side ** 2
        print(f"\nThe area is {area}\n")

    # 4) Circle
    elif choice == "4":
        radius = float(input("Radius: "))
        area = math.pi * (radius ** 2)
        # Optional: Round the result to 2 decimal places for a cleaner look
        print(f"\nThe area is {round(area, 2)}\n")

    # 5) Quit
    elif choice == "5":
        print("Thanks for using the Area Calculator! Goodbye! 👋")
        break

    # Error handling for invalid inputs
    else:
        print("Invalid choice. Please select a number from 1 to 5.\n")
