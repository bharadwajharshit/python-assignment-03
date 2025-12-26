# Factorial of given number: recursive method
def factorial(n):
    if n < 0:
        print("Cannot calculate factorial of negative integer")
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
    
num = -4
print(f"Factorial of {num} is {factorial(num)}")