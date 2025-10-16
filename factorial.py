def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

num1 = 5
num2 = 8
print(f"Factorial of {num1} is {factorial(num1)}")
print(f"Factorial of {num2} is {factorial(num2)}")
