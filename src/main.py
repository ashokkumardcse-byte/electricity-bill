name = input("Customer name: ")
customer_id = input("Customer ID: ")

try:
    previous = int(input("Previous meter reading: "))
    current = int(input("Current meter reading: "))

    if previous < 0 or current < previous:
        print("Invalid meter readings!")
    else:
        units = current - previous
        print("Customer name:", name)
        print("Customer ID:", customer_id)
        print("Units consumed:", units)

except ValueError:
    print("Enter valid meter readings!")
