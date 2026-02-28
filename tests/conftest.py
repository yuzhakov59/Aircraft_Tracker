import pytest
from src.working_files import JsonSave


@pytest.fixture
def json_saver(self):
    """Фикстура для создания экземпляра JsonSave."""
    return JsonSave()


@pytest.fixture
def mock_file_path(self):
    """Фикстура для пути к файлу."""
    return "./data/user_data.json"
