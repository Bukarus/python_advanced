class Student:
    def __init__(self, name=None, age=None):
        self.name = name
        self.age = age

    def set_age(self, value):
        if value <= 0:
            raise ValueError("Возраст должен быть положительным числом")
        self.age = value
