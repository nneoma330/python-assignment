# Simple calculator program
# Enter your first number
num1 = float(input("20: "))
# Enter your second number
num2 = float(input("10: "))
# Enter a mathematical operation
operation = input("+: ")
if operation == '+':
    result = num1 + num2
    print(f"The result of {num1} + {num2} is {result}")
else:
    print("Invalid operation. This program only supports addition (+).")
