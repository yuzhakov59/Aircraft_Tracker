import json
from abc import ABC, abstractmethod


class Json_Files(ABC):

    @abstractmethod
    def save_json(self):
        pass


class JsonSave(Json_Files):
    """
    Класс для сохранения и загрузки данных в формате JSON.
    """

    def __init__(self, file_path=None):
        """
        Инициализирует объект JsonSave.
        """
        self.file_path = file_path

    def save_json(self, data):
        """
        Сохраняет переданные данные в JSON файл.
        """
        self.file_path = "./data/user_data.json"
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            print(f"Данные успешно сохранены в {self.file_path}")
        except Exception:
            print("Ошибка ввода-вывода при сохранении данных")
