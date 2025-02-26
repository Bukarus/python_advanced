import datetime
import unittest
from module_03_ci_culture_beginning.homework.hw1.hello_word_with_day import app, GREETINGS
from freezegun import freeze_time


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
        print(response_text)
        self.assertIn(username, response_text)

    # @freeze_time(str(datetime.datetime.today() + datetime.timedelta(days=0)))
    def test_can_get_correct_username_with_weekdate_today(self):
        username = 'Хорошей среды'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        print(response_text)
        self.assertIn(GREETINGS[datetime.datetime.today().weekday()], response_text)

    @freeze_time(str(datetime.datetime.today() + datetime.timedelta(days=1)))
    def test_can_get_correct_username_with_weekdate_1(self):
        username = 'Хорошей среды'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        print(response_text)
        print(GREETINGS[datetime.datetime.today().weekday()])
        self.assertIn(GREETINGS[datetime.datetime.today().weekday()], response_text)

    @freeze_time(str(datetime.datetime.today() + datetime.timedelta(days=2)))
    def test_can_get_correct_username_with_weekdate_2(self):
        username = 'Хорошей среды'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        print(response_text)
        print(GREETINGS[datetime.datetime.today().weekday()])
        self.assertIn(GREETINGS[datetime.datetime.today().weekday()], response_text)

    @freeze_time(str(datetime.datetime.today() + datetime.timedelta(days=3)))
    def test_can_get_correct_username_with_weekdate_3(self):
        username = 'Хорошей среды'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        print(response_text)
        print(GREETINGS[datetime.datetime.today().weekday()])
        self.assertIn(GREETINGS[datetime.datetime.today().weekday()], response_text)

    @freeze_time(str(datetime.datetime.today() + datetime.timedelta(days=4)))
    def test_can_get_correct_username_with_weekdate_4(self):
        username = 'Хорошей среды'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        print(response_text)
        print(GREETINGS[datetime.datetime.today().weekday()])
        self.assertIn(GREETINGS[datetime.datetime.today().weekday()], response_text)

    @freeze_time(str(datetime.datetime.today() + datetime.timedelta(days=5)))
    def test_can_get_correct_username_with_weekdate_5(self):
        username = 'Хорошей среды'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        print(response_text)
        print(GREETINGS[datetime.datetime.today().weekday()])
        self.assertIn(GREETINGS[datetime.datetime.today().weekday()], response_text)

    @freeze_time(str(datetime.datetime.today() + datetime.timedelta(days=6)))
    def test_can_get_correct_username_with_weekdate_6(self):
        username = 'Хорошей среды'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        print(response_text)
        print(GREETINGS[datetime.datetime.today().weekday()])
        self.assertIn(GREETINGS[datetime.datetime.today().weekday()], response_text)
