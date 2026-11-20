
def physics_calculator():
    while True:
        print("\nPHYSICS CALCULATOR")
        print("1. Speed")
        print("2. Force")
        print("3. Density")
        print("4. Work Done")
        print("5. Weight")

        choice = int(input("Select an operation (1-5): "))

        if choice == 1:
            distance = float(input("Enter distance (m): "))
            time = float(input("Enter time (s): "))
            speed = distance / time
            print("Speed =", speed, "m/s")

        elif choice == 2:
            mass = float(input("Enter mass (kg): "))
            acceleration = float(input("Enter acceleration (m/s²): "))
            force = mass * acceleration
            print("Force =", force, "N")

        elif choice == 3:
            mass = float(input("Enter mass (kg): "))
            volume = float(input("Enter volume (m³): "))
            density = mass / volume
            print("Density =", density, "kg/m³")

        elif choice == 4:
            force = float(input("Enter force (N): "))
            distance = float(input("Enter distance (m): "))
            workdone = force * distance
            print("Work Done =", workdone, "J")

        elif choice == 5:
            mass = float(input("Enter mass (kg): "))
            gravity = 9.8
            weight = mass * gravity
            print("Weight =", weight, "N")

        else:
            print("Invalid choice!")

        again = input("\nDo you want to continue? (yes/no): ")

        if again.lower() != "yes":
            print("Thank you for using the Physics Calculator!")
            break


physics_calculator()
