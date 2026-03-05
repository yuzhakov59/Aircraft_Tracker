import os
from abc import ABC, abstractmethod


class Working_Files(ABC):

    @abstractmethod
    def add_file(self):
        pass


class Add_get_del_files(Working_Files):

    def __init__(self, file_path):
        self.file_path = file_path

    def add_file(self, file_path=None):
        """
        Добавляет в файл.
        Если файл не существует, он будет создан.
        """
        try:
            with open("./data/information_airplanes", 'w', encoding='utf-8') as file:
                # Итерируемся по каждому элементу списка
                for item in self.file_path["states"]:
                    # Записываем элемент в файл, добавляя символ новой строки ('\n')
                    file.write(str(item) + '\n')
                print("файл успешно записан")
        except IOError as e:
            print(f"Ошибка при добавлении в файл {self}: {e}")

    def get_file(self, check):
        """
        Читает строки из файла, применяя к каждой функции проверки.
        """
        try:
            with open("./data/information_airplanes", 'r', encoding='utf-8') as file:
                result = []
                for line in file:
                    if check in line:
                        result.append(line)
                return result
        except FileNotFoundError:
            print("Ошибка: Файл по пути ./data/information_airplanes не найден.")
        except Exception as e:
            print(f"Произошла ошибка при чтении файла: {e}")

    def clear_file(self):
        """
        Очищает содержимое указанного файла.
        """
        # Проверяем, существует ли файл
        if not os.path.exists("./data/information_airplanes"):
            print("Ошибка: Файл information_airplanes не найден.")
            return
        try:
            # Открываем файл в режиме записи ('w'), что приведет к его очистке
            with open("./data/information_airplanes", 'w'):
                pass
            print("Файл information_airplanes успешно очищен.")
        except IOError:
            print("Ошибка при очистке файла information_airplanes")
