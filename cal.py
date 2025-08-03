#Step 1: Ask the user to input the first number

num1 = float(input("Enter the first number: "))

#Step 2: Ask the user to input the second number

num2 = float(input("Enter the second number: "))

#Step 3: Ask the User to input an operation symbol

operation = input("Enter an opertor (+, *, -, /, %): ")

#Step 4: Use if-elif-else to perform the operation

if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

elif operation == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")

elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")

elif operation == "%":
    result = num1 % num2
    print(f"{num1} % {num2} = {result}")

elif operation == "/":
    if num2 !=0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: cannot divide by zero")

else:
    print("Invalid operation. Please use (+, *, -, /, %)")