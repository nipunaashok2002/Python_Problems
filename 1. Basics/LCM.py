"""
Problem: Least Common Multiple (LCM)

The Least Common Multiple of two numbers
is the smallest number that is divisible
by both numbers.
"""


def find_lcm(first_number, second_number):
    """
    Returns the LCM of two numbers.
    """

    # Identify greater number
    if first_number > second_number:
        greater = first_number
    else:
        greater = second_number

    # Find first common multiple
    while True:

        if (greater % first_number == 0 and
                greater % second_number == 0):

            return greater

        greater += 1


# User input
first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

# Find and display LCM
lcm = find_lcm(first_number, second_number)

print(f"\nThe LCM of {first_number} and "
      f"{second_number} is {lcm}.")