import os

def check_file(file_path):
    """проверяет наличие файла и его содержимое."""
    try:
        if not os.path.exists(file_path):
            return 404  # Файл не существует
        if os.path.getsize(file_path) == 0:
            return 200  # Пустой файл
        with open(file_path, 'rb') as file:
            file.read()  # Открытие файла в бинарном режиме
            return 200  # Файл существует и корректен
    except Exception:
        return 500  # Ошибка при обработке файла