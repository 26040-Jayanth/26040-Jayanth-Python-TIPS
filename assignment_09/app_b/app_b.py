"""."""

import click


@click.command()
@click.option("--name", default="World", envvar="APP_NAME")
@click.pass_context
def greet(self: click.Context, name: str) -> None:
    """CLI using Click 8.0-specific feature.

    This function implements CLI click's version 8.0
    """
    source = self.get_parameter_source("name")

    click.echo(f"Hello, {name}!")
    click.echo(f"Value source: {source.name}")


if __name__ == "__main__":
    greet()
