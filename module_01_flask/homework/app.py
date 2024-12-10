import datetime
import os
import random
import re

from flask import Flask

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, 'war_and_peace.txt')

list_of_cars = ['Chevrolet', 'Renault', 'Ford', 'Lada']
list_of_cats = ['Корниш-рекс', 'Русская голубая', 'Шотландская вислоухая', 'Мейн-кун', 'Манчкин']

with open(BOOK_FILE, 'r', encoding='utf-8') as book:
    text = book.read()
    list_of_words = re.findall(r"\w+", text)


@app.route('/hello_world')
def hello_world():
    return f'Привет, Мир!'


@app.route('/cars')
def print_cars():
    global list_of_cars
    return ', '.join(list_of_cars)


@app.route('/cats')
def print_cats():
    global list_of_cats
    return random.choice(list_of_cats)


@app.route('/get_time/now')
def get_time():
    now = datetime.datetime.now()
    return f"Текущее время - {now}"


@app.route('/get_time/future')
def get_time_after_hour():
    current_time_after_hour = datetime.datetime.now() + datetime.timedelta(hours=1)
    return f"Точное время через час будет {current_time_after_hour}"


@app.route('/get_random_word')
def get_random_word():
    global list_of_words
    required_word = random.choice(list_of_words)
    return required_word


@app.route('/counter')
def counter():
    counter.visits += 1
    return str(counter.visits)


counter.visits = 0

if __name__ == '__main__':
    app.run(debug=True)
