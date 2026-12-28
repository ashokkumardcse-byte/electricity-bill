def calculate_bill(units):
    if units <= 100:
        return units * 4
    elif units <= 200:
        return 100 * 4 + (units - 100) * 6
    else:
        return 100 * 4 + 100 * 6 + (units - 200) * 8


def main():
    while True:
        print("\n===== ELECTRICITY BILL CALCULATOR =====")
        print("1. Calculate Electricity Bill")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "2":
            print("Thank you!")
            break
        elif choice != "1":
            print("Invalid choice!")
            continue

        name = input("Customer name: ").strip()
        customer_id = input("Customer ID: ").strip()

        if not name or not customer_id:
            print("Name and customer ID cannot be empty.")
            continue

        try:
            previous = int(input("Previous meter reading: "))
            current = int(input("Current meter reading: "))
        except ValueError:
            print("Enter valid whole-number meter readings.")
            continue

        if previous < 0 or current < previous:
            print("Invalid readings: current reading must not be less than previous reading, and readings cannot be negative.")
            continue

        units = current - previous
        bill = calculate_bill(units)

        print("\n-------- ELECTRICITY BILL --------")
        print("Customer name:", name)
        print("Customer ID:", customer_id)
        print("Previous reading:", previous)
        print("Current reading:", current)
        print("Units consumed:", units)
        print(f"Total bill: Rs. {bill:.2f}")
        print("----------------------------------")


if __name__ == "__main__":
    main()
