def calc():
    while True:
        num1 = float(input("enter num1: "))
        op = input("enter operator (+, -, *, /): ")
        num2 = float(input("enter num2: "))

        if op == '+':
            print("Result:", num1 + num2)
        elif op == '-':
            print("Result:", num1 - num2)
        elif op == '*':
            print("Result:", num1 * num2)
        elif op == '/':
            if num2 == 0:
                print("Error: cannot divide by 0")
            else:
                print("Result:", num1 / num2)
        else:
            print("Wrong operation")

        choice = input("Do you want to continue? (yes/no): ").lower()
        if choice != "yes":
            print("Calculator closed.")
            break

calc()
