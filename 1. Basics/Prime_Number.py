"""
Problem: Prime Number Checker

A Prime Number is a number greater than 1
that has only two factors:
1 and itself.
"""


def is_prime(number):
    """
    Returns True if the number is prime,
    otherwise returns False.
    """

    # Numbers less than or equal to 1 are not prime
    if number <= 1:
        return False

    # Check divisibility up to square root of number
    for i in range(2, int(number ** 0.5) + 1):

        if number % i == 0:
            return False

    return True


# User input
number = int(input("Enter a number: "))

# Check and display result
if is_prime(number):
    print(f"\n{number} is a Prime Number.")
else:
    print(f"\n{number} is not a Prime Number.")