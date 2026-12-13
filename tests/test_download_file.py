"""Unit tests for Team 38 download dataset function"""
import pytest
import requests

from src.download_file import download_dataset


def test_download_dataset_success(tmp_path, monkeypatch):
    """Test that the dataset is successfully downloaded and saved."""

    raw_dir = tmp_path / 'raw'
    raw_dir.mkdir()

    class MockResponse:
        content = b'permit_id,permit_type\n1,building'

        def raise_for_status(self):
            pass

    def mock_get(url, timeout):
        return MockResponse()

    monkeypatch.setattr(requests, 'get', mock_get)

    download_dataset('https://example.com/data.csv', str(raw_dir))

    file_path = raw_dir / 'raw_data.csv'

    assert file_path.exists()
    assert file_path.read_bytes() == MockResponse.content


def test_download_dataset_already_exists(tmp_path, monkeypatch):
    """Test that downloading is skipped if the dataset already exists."""

    raw_dir = tmp_path / 'raw'
    raw_dir.mkdir()

    file_path = raw_dir / 'raw_data.csv'
    file_path.write_text('existing data')

    def mock_get(url, timeout):
        pytest.fail('The dataset should not be downloaded again.')

    monkeypatch.setattr(requests, 'get', mock_get)

    download_dataset('https://example.com/data.csv', str(raw_dir))

    assert file_path.read_text() == 'existing data'


def test_download_dataset_creates_directory(tmp_path, monkeypatch):
    """Test that the output directory is created if it does not exist."""

    raw_dir = tmp_path / 'new_raw'

    class MockResponse:
        content = b'test data'

        def raise_for_status(self):
            pass

    def mock_get(url, timeout):
        return MockResponse()

    monkeypatch.setattr(requests, 'get', mock_get)

    download_dataset('https://example.com/data.csv', str(raw_dir))

    assert raw_dir.exists()
    assert (raw_dir / 'raw_data.csv').exists()


def test_download_dataset_invalid_url(tmp_path):
    """Test that an invalid URL raises an error."""

    raw_dir = tmp_path / 'raw'

    with pytest.raises(requests.exceptions.MissingSchema):
        download_dataset('invalid-url', str(raw_dir))

    assert not (raw_dir / 'raw_data.csv').exists()