import unittest
import os
from practice.testing_head_file.head_file import check_file


class TestFileHandling(unittest.TestCase):
    def setUp(self):
        """Создаем тестовый файл перед каждым тестом."""
        self.test_file_path = 'test_file.txt'
        with open(self.test_file_path, 'w') as f:
            f.write('')  # Создание пустого файла

    def tearDown(self):
        """Удаляем созданный тестовый файл после каждого теста."""
        if os.path.exists(self.test_file_path):
            os.remove(self.test_file_path)  # Удаление тестового файла

    def test_empty_file(self):
        """Тестируем пустой файл"""
        response_code = check_file(self.test_file_path)
        self.assertEqual(response_code, 200)

    def test_file_not_exists(self):
        """Тестируем случай, когда файл не суествует."""
        response_code = check_file('non_existent_file.txt')
        self.assertEqual(response_code, 404)

    def test_binary_file(self):
        """Тестируем бинарный файл."""
        binary_file_path = 'binary_file.bin'
        with open(binary_file_path, 'wb') as f:
            f.write(b'\x00\x01\x02')  # Создание бинарного файла

        response_code = check_file(binary_file_path)
        self.assertEqual(response_code, 200)
        os.remove(binary_file_path)  # Удаляем бинарный файл после теста


if __name__ == '__main__':
    unittest.main()
