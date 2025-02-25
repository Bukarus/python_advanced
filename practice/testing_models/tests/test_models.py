from unittest import TestCase, main
from practice.testing_models.models import Student

class StudentTestCase(TestCase):
    def setUp(self):
        self.student = Student()

    def test_default_name_is_none(self):
        self.assertIsNone(self.student.name)

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            self.student.set_age(-100)


if __name__ == '__main__':
    main()
