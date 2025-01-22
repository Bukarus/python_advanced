"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке.

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""
import datetime
import sys

from flask import Flask

app = Flask(__name__)

weekdays_tuple = ('понедельника', 'вторника', 'среды', 'четверга', 'пятницы', 'субботы', 'воскрсенья')
weekdays_list = ['понедельник', 'вторник', 'среда', 'четверг', 'пятница', 'суббота', 'воскрсенье']
weekdays_dict = {0: 'понедельник', 1: 'вторник', 2: 'среда', 3: 'четверг', 4: 'пятница', 5: 'суббота', 6: 'воскрсенье'}

@app.route('/hello-world/<username>')
def hello_world(username: str):
    print(sys.getsizeof(weekdays_tuple))
    print(sys.getsizeof(weekdays_list))
    print(sys.getsizeof(weekdays_dict))
    weekday = datetime.datetime.today().weekday()
    return f"Привет, {username}! Хорошей {weekdays_dict[weekday]}"


if __name__ == '__main__':
    app.run(debug=True)