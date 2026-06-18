"""."""


def is_prime(num: int) -> bool:
    """Checks if a number is prime.

    Args:
        num (int): Holds the value to be iterated
    Returns:
        bool
    """
    return all(num % i != 0 for i in range(2, int(num ** 0.5) + 1))


def gen_prime_no() -> None:
    """Generates first 100 prime numbers.

    This function generates and returns first 100 prime numbers.
    """
    num = 2
    while True:
        if is_prime(num):
            yield num
        num += 1


if __name__ == "__main__":
    gen = gen_prime_no()
    for _i in range(100):
        print(next(gen))  # noqa: T201
