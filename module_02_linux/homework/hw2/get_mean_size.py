"""
Удобно направлять результат выполнения команды напрямую в программу с помощью конвейера (pipe):

$ ls -l | python3 get_mean_size.py

Напишите функцию get_mean_size, которая на вход принимает результат выполнения команды ls -l,
а возвращает средний размер файла в каталоге.
"""

import sys
from typing import List


def get_mean_size(ls_output: List[str]) -> float:
    count = 0
    total_height = 0
    for line in ls_output[1:]:
        # print(line)
        if line.strip():
            # print(line)
            count += 1
            # print(line.split()[4])
            total_height += float(line.split()[4])
    return total_height / count


if __name__ == '__main__':
    data: List[str] = sys.stdin.readlines()
    mean_size: float = get_mean_size(data)
    # for line in data:
    #     print(line.split())
    print(round(mean_size, 2))
    # for line in str:
    #     print(line)
    # print(data)