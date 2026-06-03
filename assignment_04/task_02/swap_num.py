"""."""


def swap_third(a: int, b: int) -> (int, int):
    """Swaps two numbers using third variable.

    This function swaps 2 numbers using a third variable
    Args:
        a (int): First Number
        b (int): Second Number
    Returns:
        Tuple containing swapped numbers
    """
    c = a
    a = b
    b = c
    return (a, b)


def swap(a: int, b: int) -> (int, int):
    """Swaps two numbers using third variable.

    This function swaps 2 numbers without using a third variable
    Args:
        a (int): First Number
        b (int): Second Number
    Returns:
        Tuple containing swapped numbers
    """
    a, b = b, a
    return (a, b)


if __name__ == "__main__":
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))
    op = input("Do you need to use a 3rd variable for swap? (y/n): ")
    if (op.lower() == "y"):
        print(swap_third(a, b))  # noqa: T201
    elif (op.lower() == "n"):
        print(swap(a, b))  # noqa: T201
    else:
        print("Enter a valid option")  # noqa: T201
