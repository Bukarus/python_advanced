"""
Реализуйте приложение для учёта финансов, умеющее запоминать, сколько денег было потрачено за день,
а также показывать затраты за отдельный месяц и за целый год.

В программе должно быть три endpoints:

/add/<date>/<int:number> — сохранение информации о совершённой в рублях трате за какой-то день;
/calculate/<int:year> — получение суммарных трат за указанный год;
/calculate/<int:year>/<int:month> — получение суммарных трат за указанные год и месяц.

Дата для /add/ передаётся в формате YYYYMMDD, где YYYY — год, MM — месяц (от 1 до 12), DD — число (от 01 до 31).
Гарантируется, что переданная дата имеет такой формат и она корректна (никаких 31 февраля).
"""
import re
from datetime import datetime

from flask import Flask

app = Flask(__name__)

storage = {}


def validate(date_text):
    try:
        datetime.fromisoformat(date_text)
    except ValueError:
        raise ValueError("Incorrect data format, should be YYYY-MM-DD")


@app.route("/add/<date>/<int:number>")
def add(date: str, number: int):
    validate(date)
    match = re.match(r'(\d{4})(\d{2})(\d{2})', date)
    year, month, day = None, None, None
    if match:
        year, month, day = map(int, match.groups())
        print(storage.setdefault(year, {}).setdefault(month, 0))
        storage[year][month] += number
        storage[year].setdefault('total', 0)
        storage[year]['total'] += number
    else:
        print("Дата в неправильном формате!")

    return f"Год: {year}, Месяц: {month}, День: {day}, Количество денег: {number}"


@app.route("/calculate/<int:year>")
def calculate_year(year: int):
    response = str(storage.setdefault(year, {}).setdefault('total', 0))
    return response, 200


@app.route("/calculate/<int:year>/<int:month>")
def calculate_month(year: int, month: int):
    return str(storage.setdefault(year, {}).setdefault(month, 0)), 200


if __name__ == "__main__":
    app.run(debug=True)
