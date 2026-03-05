import pytest
from unittest.mock import mock_open, patch, MagicMock
from src.json_files import JsonSave, Json_Files


class TestJsonSave:

    @pytest.fixture
    def json_saver(self):
        """Фикстура для создания экземпляра JsonSave."""
        return JsonSave()

    @pytest.fixture
    def mock_file_path(self):
        """Фикстура для пути к файлу."""
        return "./data/user_data.json"

    @patch('builtins.open', new_callable=mock_open)
    def test_save_json_success(self, mock_file, json_saver, mock_file_path):
        """Тестирует успешное сохранение данных в JSON."""
        data_to_save = {"key": "value", "number": 42}
        json_saver.save_json(data_to_save)

        # Проверяем, что файл был открыт с правильным путем и режимом
        mock_file.assert_called_once_with(mock_file_path, 'w', encoding='utf-8')
