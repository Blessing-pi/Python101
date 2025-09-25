print ("_Simple calculator")

while True:
    print("\n Enter two numbers to peform calculations")
    num1 = float(input("Enter yout first number"))
    num2 = float(input("Enter your second number"))

    print("choose operator")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter choice (+, -, *, /):")

    if choice == "+":
        result = num1 + num2
    elif choice == "-":
        result = num1 - num2
    elif choice == "*":
        result = num1 * num2
    elif choice == "/":
        result = num1 / num2
    else:
        print("Invalid input")
        continue

    print(f"\n Result : {result}")

    again = input("\n do you want to calculate again? (yes/no): ").lower()
    if again != "yes":
        print("Calculator stop.")
        break