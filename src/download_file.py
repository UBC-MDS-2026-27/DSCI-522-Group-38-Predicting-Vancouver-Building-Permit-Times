import os

import click
import requests


def download_dataset(url, write_to):
    """Download the dataset if it does not already exist."""

    os.makedirs(write_to, exist_ok=True)

    file_path = os.path.join(write_to, "raw_data.csv")

    if os.path.exists(file_path):
        click.echo(f"Dataset already exists at {file_path}. Skipping download.")
        return

    response = requests.get(url, timeout=60)
    response.raise_for_status()

    with open(file_path, "wb") as f:
        f.write(response.content)

    click.echo(f"Dataset successfully downloaded to {file_path}")
