try:
    # Take two numbers as input
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Take an arithmetic operator
    operator = input("Enter an operator (+, -, *, /): ")

    # Perform the selected operation
    if operator == "+":
        result = num1 + num2
        print("Result:", result)

    elif operator == "-":
        result = num1 - num2
        print("Result:", result)

    elif operator == "*":
        result = num1 * num2
        print("Result:", result)

    elif operator == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print("Result:", result)

    else:
        print("Error: Unsupported operator!")

except ValueError:
    print("Error: Please enter valid numbers.")