"""
С помощью команды ps можно посмотреть список запущенных процессов.
С флагами aux эта команда выведет информацию обо всех процессах, запущенных в системе.

Запустите эту команду и сохраните выданный результат в файл:

$ ps aux > output_file.txt

Столбец RSS показывает информацию о потребляемой памяти в байтах.

Напишите функцию get_summary_rss, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
а возвращает суммарный объём потребляемой памяти в человекочитаемом формате.
Это означает, что ответ надо перевести в байты, килобайты, мегабайты и так далее.
"""


def get_summary_rss(ps_output_file_path: str) -> str:
    list_of_names_sizes = ['Кб', 'Мб', 'Гб', 'Тб']
    level = -1
    total_rss = 0
    with open(ps_output_file_path, 'r', encoding='utf-8') as file:
        file = file.readlines()[1:]
        for line in file:
            if line.strip():
                columns = line.split()
                total_rss += int(columns[5])
                # print(columns[5], '---', columns)
    while total_rss >= 1024:
        total_rss /= 1024
        total_rss = round(total_rss, 2)
        level += 1
    result = f"{total_rss} {list_of_names_sizes[level]}" if level >= 0 else f"{total_rss}"
    return result



if __name__ == '__main__':
    path: str = '/home/user/PycharmProjects/python_advanced/module_02_linux/homework/hw1/output_file.txt'
    summary_rss: str = get_summary_rss(path)
    print(summary_rss)
