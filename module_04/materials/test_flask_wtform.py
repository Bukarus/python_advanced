import unittest
from flask_wtform import app  # импорт вашего приложения

class RegistrationFormTest(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.valid_data = {
            'email': 'test@example.com',
            'phone': '1234567890',
            'name': 'John Doe',
            'address': '123 Street',
            'index': '12345',
            'comment': 'Optional comment'
        }

    # EMAIL тесты
    def test_email_valid(self):
        response = self.app.post('/registration', data=self.valid_data)
        self.assertEqual(response.status_code, 200)

    def test_email_invalid_format(self):
        data = self.valid_data.copy()
        data['email'] = 'invalid-email'
        response = self.app.post('/registration', data=data)
        self.assertEqual(response.status_code, 400)

    # PHONE тесты
    def test_phone_valid(self):
        response = self.app.post('/registration', data=self.valid_data)
        self.assertEqual(response.status_code, 200)

    def test_phone_too_short(self):
        data = self.valid_data.copy()
        data['phone'] = '123'
        response = self.app.post('/registration', data=data)
        self.assertEqual(response.status_code, 400)

    def test_phone_out_of_range(self):
        data = self.valid_data.copy()
        data['phone'] = '99999999999'  # слишком длинный
        response = self.app.post('/registration', data=data)
        self.assertEqual(response.status_code, 400)

    # NAME тесты
    def test_name_valid(self):
        response = self.app.post('/registration', data=self.valid_data)
        self.assertEqual(response.status_code, 200)

    def test_name_empty(self):
        data = self.valid_data.copy()
        data['name'] = ''
        response = self.app.post('/registration', data=data)
        self.assertEqual(response.status_code, 400)

    # ADDRESS тесты
    def test_address_valid(self):
        response = self.app.post('/registration', data=self.valid_data)
        self.assertEqual(response.status_code, 200)

    def test_address_empty(self):
        data = self.valid_data.copy()
        data['address'] = ''
        response = self.app.post('/registration', data=data)
        self.assertEqual(response.status_code, 400)

    # INDEX тесты
    def test_index_valid(self):
        response = self.app.post('/registration', data=self.valid_data)
        self.assertEqual(response.status_code, 200)

    def test_index_empty(self):
        data = self.valid_data.copy()
        data['index'] = ''
        response = self.app.post('/registration', data=data)
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
