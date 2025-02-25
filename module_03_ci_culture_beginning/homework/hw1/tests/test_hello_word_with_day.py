import unittest
from module_03_ci_culture_beginning.homework.hw1.hello_word_with_day import app


class TestHelloWorldWithDayApp(unittest.TestCase):
    @classmethod
    def setUp(cls):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        cls.app = app.test_client()
        cls.base_url = '/hello-world/'

    def test_can_get_correct_username_with_weekdate(self):
        username = 'Хорошей среды'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        self.assertIn(username, response_text)
