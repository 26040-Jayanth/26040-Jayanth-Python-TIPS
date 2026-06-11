"""."""
from pathlib import Path


def read_csv(path: str) -> list[str]:
    """Reads a csv file and extracts the text in it.

    This function reads the csv file and extracts data from it.

    Args:
        path (str): filepath  of the csv file
    Returns:
        (list[str]) : array containing extracted data
    """
    with Path.open(Path(path), "r") as file:
        data = file.read()
    return data.split(",")
