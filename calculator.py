# Take first number from user
num1 = float(input("Enter first number: "))

# Take second number from user
num2 = float(input("Enter second number: "))

# Perform basic calculations
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

# Check division safely (avoid divide by zero error)
if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Cannot divide by zero")