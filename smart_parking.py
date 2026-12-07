
slots = [0] * 50

while True:
    print("\n1. Vehicle Entry")
    print("2. Vehicle Exit")
    print("3. Available Slots")
    print("4. Stop")

    ch = int(input("Enter choice: "))

    if ch == 1:
        if 0 in slots:
            i = slots.index(0)
            slots[i] = 1
            print("Allocated slot:", i + 1)
        else:
            print("Parking is full")

    elif ch == 2:
        n = int(input("Enter slot number: "))

        if 1 <= n <= 50 and slots[n-1] == 1:
            slots[n-1] = 0
            print("Slot released successfully")
        else:
            print("Invalid or empty slot")

    elif ch == 3:
        print("Available slots:", slots.count(0))

    elif ch == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
