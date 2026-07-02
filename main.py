# Program make a simple calculator

# This function adds two numbers
def add(x, y, z):
    return x + y + z

# This function subtracts two numbers
def subtract(x, y):
    return x - y

# This function multiplies two numbers
def multiply(x, y , z):
    return x * y * z

# This function divides two numbers
def divide(x, y):
    return x / y

num1 = int(input("Enter Number 1 : "))
num2 = int(input("Enter Number 2 : "))
num3 = int(input("Enter Number 3 : "))

print("Addition :", add(num1, num2, num3))
print("Subtraction :", subtract(num1, num2))
print("Multiplication :", multiply(num1, num2, num3))
print("Division :", divide(num1, num2))