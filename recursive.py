#write a recursive function factorial (n) and use it to find the factorial of 6 
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(6))
