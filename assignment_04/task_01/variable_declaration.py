"""."""


def variable_declaration() -> None:
    """Declaration of variables.

    This function declares variables in different formats
    Args:
        None
    Returns:
        None
    """
    input_voltage = 5
    INPUT_CURRENT = 2  # noqa: N806
    powerConsumed = input_voltage * INPUT_CURRENT  # noqa: F841, N806


if name == "__main__":  # noqa: F821
    variable_declaration()
