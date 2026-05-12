"""
Problem: Closest Number

Given two integers n and m, find the number closest to n
that is completely divisible by m.

If two numbers are equally close, return the one
with the greater absolute value.
"""


def closest_number(number, divisor):
    """
    Returns the closest number to 'number'
    that is divisible by 'divisor'.
    """

    # Find quotient
    quotient = int(number / divisor)

    # First possible closest multiple
    lower_multiple = quotient * divisor

    # Second possible closest multiple
    if (number * divisor) > 0:
        upper_multiple = divisor * (quotient + 1)
    else:
        upper_multiple = divisor * (quotient - 1)

    # Return the closest multiple
    if abs(number - lower_multiple) < abs(number - upper_multiple):
        return lower_multiple

    return upper_multiple


# User input
number = int(input("Enter the number: "))
divisor = int(input("Enter the divisor: "))

# Find and display result
result = closest_number(number, divisor)

print(f"\nThe closest number to {number} divisible by "
      f"{divisor} is {result}.")