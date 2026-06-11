"""."""  # noqa: INP001

import os

from TechFellowTools import data_tools, math_tools, string_tools
from TechFellowTools.math_tools import add_func

if __name__ == "__main__":
    print(add_func(4, 5))
    print(math_tools.add_func(1, 2))  # noqa: T201
    data = ["hello.log", "hi.txt", "jio.txt", "kl.ini"]
    print(string_tools.filter_txtfiles(data))  # noqa: T201
    path = os.path.join(os.getcwd(), "assignment_11\\task_01\\data.csv")
    data_csv = data_tools.read_csv(path)
    for i in data_csv:
        print(i)  # noqa: T201
    matrix = math_tools.matrix_add([[1, 2, 3],
                                    [1, 2, 3],
                                    [1, 2, 3]])
    for i in matrix:
        print(i)  # noqa: T201
