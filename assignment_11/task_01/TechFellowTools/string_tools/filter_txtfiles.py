"""."""


def filter_txtfiles(data: list[str]) -> list[str]:
    """Filters the text files.

    This function filters down the text files from the given array of strings.

    Args:
        data (list[str]): array containing strings
    Returns:
        (list[str]) : filtered list
    """
    return [i for i in data if i.endswith(".txt")]
