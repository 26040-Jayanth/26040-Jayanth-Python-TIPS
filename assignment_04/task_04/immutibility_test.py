"""."""


def immutability_test() -> None:
    """Immutability of integers and strings are done.

    Integers and strings are immutable in python. That property is tested here.
    """
    str_1 = "Hello!"
    n = 50  # noqa: F841
    str_1[0] = "h"
    print(str_1)  # Thus strings and integers are immutable  # noqa: T201


if __name__ == "__main__":
    immutability_test()
