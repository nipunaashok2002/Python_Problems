"""
Problem: Greatest Common Divisor (GCD)

The Greatest Common Divisor of two numbers
is the largest number that divides both numbers.
"""


def find_gcd(first_number, second_number):
    """
    Returns the GCD of two numbers
    using Euclid's Algorithm.
    """

    while second_number != 0:

        first_number, second_number = (
            second_number,
            first_number % second_number
        )

    return first_number


# User input
first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

# Find and display GCD
gcd = find_gcd(first_number, second_number)

print(f"\nThe GCD of {first_number} and "
      f"{second_number} is {gcd}.")