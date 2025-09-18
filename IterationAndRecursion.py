#Jordan Ruiz, CIS 261, Iterative and Recursive Functions
import numbers


def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
print("Factorial results using an interative function.")
number = 0
number5 = 5
number10 = 10
number25 = 25
number50 = 50
number100 = 100
print("0!:", factorial_iterative(number))
print("5!:", factorial_iterative(number5))
print("10!:", factorial_iterative(number10))
print("25!:", factorial_iterative(number25))
print("50!:", factorial_iterative(number50))
print("100!:", factorial_iterative(number100))
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)
number_0 = 0
number_5 = 5
number_10 = 10
number_25 = 25
number_50 = 50
number_100 = 100
print("Factorial rsesults using recursive function.")
print("0!:", factorial_recursive(number_0))
print("5!:", factorial_recursive(number_5))
print("10!:", factorial_recursive(number_10))
print("25!:", factorial_recursive(number_25))
print("50!:", factorial_recursive(number_50))
print("100!:", factorial_recursive(number_100))
