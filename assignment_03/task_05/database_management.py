"""."""
import json
from datetime import datetime
from pathlib import Path


def fetch_datetime() -> str:
    """Returns timestamp.

    This function returns the current date and time as string to log the
    operations performed
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # noqa: DTZ005


def handle_mode_error() -> None:
    """Called when the user chooses a different option other than Y/N.

    This function is called when the user enters a different alphabet other
    than Yes or No
    """
    print("Enter a valid mode to execute")  # noqa: T201


def assign_op(operation: str, path: str) -> None:
    """Gets the operaiton to be performed as a string and assigns function.

    This function gets the operation to be performed on the file as a string
    and assigns the operation

    Args:
        operation (str): Operation to be performed.
        path (str): Path to open file in appropriate modes to operate
    """
    operation = operation.lower()
    if operation == "create":
        create_entry(path)
    elif operation == "read":
        read_entry(path)
    elif operation == "update":
        update_entry(path)
    elif operation == "delete":
        delete_entry(path)
    else:
        print("Enter a valid operation")  # noqa: T201


def create_entry(path: str) -> None:
    """Creates a new entry.

    A new entry is created by getting data from the user.

    Args:
        path (str): Path to open file in appropriate modes to operate
    """
    name = input("Enter Employee_Name: ")
    id_no = input("Enter Employee_ID: ")
    stack = input("Enter tech stack: ")
    data = {}
    s_no = 0
    with Path.open(path, "r") as file:
        lines = file.readlines()
    if (len(lines) == 0):
        s_no = 1
    else:
        last_line = json.loads(lines[-1])
        s_no = last_line["s.no"] + 1
    data.update({
        "s.no": s_no,
        "name": name,
        "id": id_no,
        "stack": stack,
        })
    with Path.open(path, "a+") as file:
        file.write(json.dumps(data) + "\n")
    print(fetch_datetime(), " Creation successful")  # noqa: T201


def read_entry(path: str) -> None:
    """Creates a new entry.

    A new entry is created by getting data from the user.

    Args:
        path (str): Path to open file in appropriate modes to operate
    """
    file = Path.open(path, "r")
    mode = input("Do you need to read data? (y/n): ")
    file.seek(0)
    lines = file.readlines()
    if mode == "y":
        print(lines)  # noqa: T201
    elif mode == "n":
        index = int(input("Enter the S.no to access: "))
        print(lines[index - 1])  # noqa: T201
    else:
        handle_mode_error()
    print(fetch_datetime(), " Reading successful")  # noqa: T201


def update_entry(path: str) -> None:
    """Creates a new entry.

    A new entry is created by getting data from the user.

    Args:
        path (str): Path to open file in appropriate modes to operate
    """
    with Path.open(path, "r") as file:
        lines = file.readlines()
    index = int(input("Enter the S.no to update: ")) - 1
    data = json.loads(lines[index])
    print("Enter all the values to be updated:")  # noqa: T201
    name = input("Enter new name: ")
    id_no = int(input("Enter new id: "))
    stack = input("Enter the new tech stack: ")
    data.update({
        "s.no": index + 1,
        "name": name,
        "id": id_no,
        "stack": stack,
    })
    lines[index] = json.dumps(data) + "\n"
    with Path.open(path, "w") as file:
        file.writelines(lines)
    print(fetch_datetime(), " Updation successful")  # noqa: T201


def delete_entry(path: str) -> None:
    """Creates a new entry.

    A new entry is created by getting data from the user.

    Args:
        path (str): Path to open file in appropriate modes to operate
    """
    mode = input("Do you need to delete all data? (y/n): ")
    with Path.open(path, "r") as file:
        lines = file.readlines()
    if mode == "y":
        lines = []
    elif mode == "n":
        index = int(input("Enter the S.no to delete: "))
        lines.pop(index - 1)
    else:
        handle_mode_error()
    with Path.open(path, "w") as file:
        file.writelines(lines)
    print(fetch_datetime(), " Deletion successful")  # noqa: T201


def database_management(path: str) -> None:
    """Gets the path from the user and provides CRUD Operations.

    This function gets the path of the file and allows the user to perform
    CRUD operations on the file.

    Args:
        path (str): Obtains the path to create a file and perform CRUD
    """
    assign_op(input(
        "Choose one from CRUD:\n1.CREATE\n2.READ\n3.UPDATE\n4.DELETE\n"), path)


database_management(input("Enter a valid filepath: "))
