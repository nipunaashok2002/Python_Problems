"""
Program: Strong Number Checker

A Strong Number is a number whose sum of the factorial
of each digit is equal to the number itself.

Example:
145 = 1! + 4! + 5!
    = 1 + 24 + 120
    = 145
"""

number = int(input("Enter number: "))

def factorial(number):
    """
    Returns the factorial of a given number.
    """
    result = 1

    for i in range(2, number + 1):
        result *= i

    return result


def is_strong_number(number):
    """
    Checks whether the given number is a Strong Number.
    """
    original_number = number
    factorial_sum = 0

    while number > 0:
        digit = number % 10
        factorial_sum += factorial(digit)
        number //= 10

    return factorial_sum == original_number



if is_strong_number(number):
    print(f"{number} is a Strong Number.")
else:
    print(f"{number} is not a Strong Number.")


