"""
Реализуйте endpoint, начинающийся с /max_number, в который можно передать список чисел, разделённых слешем /.
Endpoint должен вернуть текст «Максимальное переданное число {number}»,
где number — выделенное курсивом наибольшее из переданных чисел.

Примеры:

/max_number/10/2/9/1
Максимальное число: 10

/max_number/1/1/1/1/1/1/1/2
Максимальное число: 2

"""

from flask import Flask

app = Flask(__name__)


@app.route('/max_number/<path:numbers>')
def max_number(numbers):
    """
    Find max number in url_address
    :param numbers: the relative path
    :return: str answer about max number response
    """
    num_list = list(map(int, numbers.split('/')))
    max_num = max(num_list)
    response_text = f"Максимальное переданное число <i>{max_num}</i>"
    return response_text, 200

if __name__ == "__main__":
    print(help(max_number))
    app.run(debug=True)
