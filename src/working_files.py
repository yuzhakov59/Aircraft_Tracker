import json
import pickle
import os
from abc import ABC, abstractmethod


class Working_Files(ABC):

    @abstractmethod
    def add_file(self):
        pass


class Add_get_del_files(Working_Files):

    def __init__(self, data_tuple):
        self.data_tuple = data_tuple


    def add_file(self, file_path=None):
        """
        Добавляет в файл.
        Если файл не существует, он будет создан.
        """
        try:
            with open("./data/information_airplanes", 'w', encoding='utf-8') as file:
                # Итерируемся по каждому элементу списка
                for item in file_path:
                    # Записываем элемент в файл, добавляя символ новой строки ('\n')
                    file.write(item + '\n')
                    print(f"файл успешно записан")
        except IOError as e:
            print(f"Ошибка при добавлении в файл {self}: {e}")


    def get_file(self, criteria_func=None):
        pass


    def clear_file(self, file_path=None):
        """
        Очищает содержимое указанного файла.
        """
        # Проверяем, существует ли файл
        if not os.path.exists(file_path):
            print(f"Ошибка: Файл '{file_path}' не найден.")
            return

        try:
            # Открываем файл в режиме записи ('w'), что приведет к его очистке
            with open(file_path, 'w') as f:
                # Нет необходимости явно записывать что-либо,
                # режим 'w' сам по себе очищает файл при открытии.
                pass
            print(f"Файл '{file_path}' успешно очищен.")
        except IOError as e:
            print(f"Ошибка при очистке файла '{file_path}': {e}")



class JsonSave:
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
        except IOError as e:
            # Обрабатываем возможные ошибки при работе с файлом (например, нет прав на запись).
            print(f"Ошибка ввода-вывода при сохранении данных в {self.file_path}: {e}")
        except TypeError as e:
            # Обрабатываем ошибки, если данные не могут быть преобразованы в формат JSON.
            print(f"Ошибка сериализации данных: {e}. Убедитесь, что переданный объект поддерживается JSON.")
