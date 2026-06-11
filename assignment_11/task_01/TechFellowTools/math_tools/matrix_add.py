"""."""


def invert_mat(mat: list[list[int]]) -> list[list[int]]:
    """Returns the transpose.

    This function computes the transpose of the matrix passed.

    Args:
        mat (list[list[int]]): holds the matrix value
    Returns:
        list[list[int]]: Transposed matrix
    """
    rows = len(mat)
    cols = len(mat[0])

    res = [[0 for _ in range(rows)] for _ in range(cols)]
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            res[j][i] = mat[i][j]
    return res


def matrix_add(a: list[list[int]]) -> list[list[int]]:
    """Returns A + Tr(A).

    This function returns the sum of matrix A and its transpose.

    Args:
        a (list[list[int]]): Holds the value of A
    Returns:
        Sum of A + tr(A)
    """
    inv = invert_mat(a)

    rows = len(a)
    cols = len(a[0])

    res = [[0 for _ in range(rows)] for _ in range(cols)]

    for i in range(len(a)):
        for j in range(len(a[0])):
            res[i][j] = a[i][j] + inv[i][j]
    return res
