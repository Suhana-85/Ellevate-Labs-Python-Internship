
def add(Num1, Num2):
    return Num1 + Num2
def sub(Num1, Num2):
    return Num1 - Num2
def mul(Num1, Num2):
    return Num1 * Num2
def div(Num1, Num2):
    if Num2 == 0:
        return "Cannot divide by zero"
    return Num1 / Num2
while True:
    print("\nCALCULATOR")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = int(input("Choose number (1-5): "))
    if choice == 5:
        print("Calculator exited. Thank you!")
        break
    elif choice in [1, 2, 3, 4]:
        Num1 = int(input("Enter Number1: "))
        Num2 = int(input("Enter Number2: "))
        if choice == 1:
            print("Result:", add(Num1, Num2))
        elif choice == 2:
            print("Result:", sub(Num1, Num2))
        elif choice == 3:
            print("Result:", mul(Num1, Num2))
        elif choice == 4:
            print("Result:", div(Num1, Num2))
    else:
        print("Select within range (1-5)")
