"""."""

global_var = 55
print(global_var)  # noqa: T201


def variable_scope() -> None:
    """Checks the scope of variables.

    This function demonstrates the behaviour of variables under different
    scopes ie. local and global.
    """
    print(global_var + 1)  # noqa: T201
    local_var = 10
    print(local_var)  # noqa: T201


# print(local_var)  # noqa: ERA001
if __name__ == "__main__":
    variable_scope()
