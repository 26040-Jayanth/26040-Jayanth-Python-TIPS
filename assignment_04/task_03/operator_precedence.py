"""."""


def expression_computation() -> None:
    """Computes arithmetic & logical expressions.

    This function contains computation of various arithmetic and logical
    expressions to identify the operator precedence

    Args: None

    Returns: None
    """
    print(5 + 10 * 20 // 5 - 8)  # noqa: T201
    print(6 | 3 & 5)   # noqa: T201


if __name__ == "__main__":
    expression_computation()
