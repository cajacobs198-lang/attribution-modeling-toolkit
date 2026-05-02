import pandas as pd
import click
from .compare import compare


@click.command()
@click.option("--input", "input_path", required=True, type=click.Path(exists=True))
def compare_cmd(input_path: str):
    df = pd.read_csv(input_path)
    out = compare(df)
    click.echo(out.round(2).to_string())


cli = click.Group()
cli.add_command(compare_cmd, name="compare")

if __name__ == "__main__":
    cli()
