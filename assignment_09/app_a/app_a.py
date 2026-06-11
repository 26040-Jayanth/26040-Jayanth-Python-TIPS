"""."""

import click


@click.command()
@click.option("--n", default="World", help="Name to greet")
def greet(n: str) -> None:
    """Simple CLI using Click 7.0.

    This function implements the CLI version 7.0.
    """
    click.echo(f"Hello, {n}!")


if __name__ == "__main__":
    greet()
