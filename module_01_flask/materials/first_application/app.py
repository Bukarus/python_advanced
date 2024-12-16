import datetime
import zoneinfo
import pytz

from flask import Flask
# from jinja2.utils import url_quote

# from urllib.parse import quote

app = Flask(__name__)


number_of_calls = 0

@app.route('/test')
def test_function():
    # print(str(zoneinfo.ZoneInfo('Europe/Moscow')))
    my_timezone = pytz.timezone('Asia/Omsk')
    now = datetime.datetime.now(my_timezone)  # .utcnow()
    return f'Это тестовая страничка, ответ сгенерирован в {now}'


@app.route('/hello_world')
def hello():
    return f'Привет, мир!'


@app.route('/hello/world')
def hello_world():
    return f'Привет, мир!'


@app.route('/counter')
def count_number_of_calls():
    global number_of_calls
    number_of_calls  += 1
    return f'Количество вызовов - {number_of_calls}'
