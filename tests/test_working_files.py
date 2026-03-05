import pytest
import os

from src.working_files import Add_get_del_files

TEST_FILE_PATH = "./data/information_airplanes"

@pytest.fixture
def setup_file():
    """Фикстура для создания и очистки тестового файла."""
    os.makedirs("./data", exist_ok=True)
    with open(TEST_FILE_PATH, 'w', encoding='utf-8') as f:
        pass
    yield

    if os.path.exists(TEST_FILE_PATH):
        os.remove(TEST_FILE_PATH)

    if not os.listdir("./data"):
        os.rmdir("./data")

def test_add_file(setup_file):
    """Тестирует добавление данных в файл."""
    data_to_write = {"states": ["самолет1", "самолет2", "самолет3"]}
    file_handler = Add_get_del_files(data_to_write)
    file_handler.add_file()

    with open(TEST_FILE_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    assert "самолет1\n" in content
    assert "самолет2\n" in content
    assert "самолет3\n" in content
    assert "файл успешно записан\n" not in content

def test_get_file_found(setup_file):
    """Тестирует успешное чтение файла с проверкой."""
    data_to_write = {"states": ["самолет1", "самолет2", "самолет3"]}
    file_handler = Add_get_del_files(data_to_write)
    file_handler.add_file()

    found_items = file_handler.get_file("самолет2")
    assert len(found_items) == 1
    assert "самолет2\n" in found_items[0]

def test_get_file_not_found(setup_file):
    """Тестирует чтение файла, когда элемент не найден."""
    data_to_write = {"states": ["самолет1", "самолет3"]}
    file_handler = Add_get_del_files(data_to_write)
    file_handler.add_file()

    found_items = file_handler.get_file("самолет2")
    assert len(found_items) == 0

def test_get_file_non_existent(setup_file):
    """Тестирует чтение несуществующего файла."""
    if os.path.exists(TEST_FILE_PATH):
        os.remove(TEST_FILE_PATH)

    file_handler = Add_get_del_files({})
    found_items = file_handler.get_file("any")
    assert found_items is None

def test_clear_file(setup_file):
    """Тестирует очистку файла."""
    data_to_write = {"states": ["самолет1", "самолет2"]}
    file_handler = Add_get_del_files(data_to_write)
    file_handler.add_file()

    file_handler.clear_file()

    with open(TEST_FILE_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    assert content == ""

def test_clear_file_non_existent(setup_file):
    """Тестирует очистку несуществующего файла."""
    if os.path.exists(TEST_FILE_PATH):
        os.remove(TEST_FILE_PATH)

    file_handler = Add_get_del_files({})
    file_handler.clear_file()
    assert not os.path.exists(TEST_FILE_PATH)
