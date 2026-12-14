"""Download the Vancouver building permits dataset.

Downloads the CSV only if it does not already exist
in the specified raw data folder.
"""

import click
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.download_file import download_dataset


@click.command()
@click.option("--url", type=str, required=True)
@click.option("--write-to", type=click.Path(file_okay=False), required=True)
def main(url, write_to):
    """Download the Vancouver building permits dataset."""

    download_dataset(url, write_to)


if __name__ == "__main__":
    main()
