"""
Вася решил передать Пете шифрограмму.
Поскольку о промышленных шифрах Вася ничего не знает,
он решил зашифровать сообщение следующим образом: он посылает Пете строку.

Каждый символ строки — либо буква, либо пробел, либо точка «.», либо две точки «..».
Если после какой-то буквы стоит точка, значит, мы оставляем букву без изменений
(об одной точке Вася задумался, чтобы усложнить расшифровку). Саму точку при этом надо удалить.
Если после какой-то буквы стоят две точки, то предыдущий символ надо стереть. Обе точки при этом тоже нужно удалить.
Возможна ситуация, когда сообщение после расшифровки будет пустым.
В качестве результата можно вернуть просто пустую строку.

Примеры шифровок-расшифровок:

абра-кадабра. → абра-кадабра
абраа..-кадабра → абра-кадабра
абраа..-.кадабра → абра-кадабра
абра--..кадабра → абра-кадабра
абрау...-кадабра → абра-кадабра (сначала срабатывает правило двух точек, потом правило одной точки)
абра........ → <пустая строка>
абр......a. → a
1..2.3 → 23
. → <пустая строка>
1....................... → <пустая строка>

Помогите Пете написать программу для расшифровки.
Напишите функцию decrypt, которая принимает на вход шифр в виде строки, а возвращает расшифрованное сообщение.

Программа должна работать через конвейер (pipe):

$ echo  ‘абраа..-.кадабра’ | python3 decrypt.py
абра-кадабра

Команда echo выводит текст (в стандартный поток вывода).
"""

import sys
import re


def decrypt(encryption: str) -> str:
    number_of_points = 0
    encryption_len = len(encryption)
    list_of_encryption_chars = list(encryption)
    for key in range(encryption_len-1, -1, -1):
        if list_of_encryption_chars[key] == '.':
            number_of_points += 1
            if list_of_encryption_chars[key-1] != '.':
                if number_of_points == 1:
                    list_of_encryption_chars.pop(key)
                    number_of_points = 0
        if list_of_encryption_chars[key] != '.':
            if number_of_points >= 2:
                del list_of_encryption_chars[key:key+3]
                # list_of_encryption_chars.pop(key)
                # list_of_encryption_chars.pop(key+1)
                # # list_of_encryption_chars.pop(key+1)
                number_of_points -= 2
    return ''.join(list_of_encryption_chars)


def process_string(s):
    # Удаляем одну точку после буквы
    s = re.sub(r'([^\s.])\.([^.])', r'\1\2', s)
    # Удаляем две точки, если они следуют за символом
    s = re.sub(r'([^\s.])\.\.', '', s)
    return s

def decrypt2(encryption: str) -> str:
    current_text = encryption
    # Продолжаем обрабатывать строку, пока есть изменения
    while True:
        new_text = process_string(current_text)
        if new_text == current_text:  # Если изменений больше нет, выходим из цикла
            break
        current_text = new_text
    return current_text


def decrypt3(decryption: str) -> str:
    result = []

    for ch in decryption:
        result.append(ch)

        if len(result) > 2 and (result[-1], result[-2]) == ('.', '.'):
            result.pop()
            result.pop()
            if result:
                result.pop()

    return "".join(ch for ch in result if ch != '.')



if __name__ == '__main__':
    data: str = sys.stdin.read()
    decryption: str = decrypt3(data)
    print(decryption)
