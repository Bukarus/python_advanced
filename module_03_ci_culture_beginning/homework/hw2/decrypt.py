import io
import sys


def decrypt(encryption: str) -> str:
    result: list = []
    dots: int = 0
    for symbol in encryption:
        if symbol != '.':
            result.append(symbol)
            dots = 0
            continue

        dots += 1
        if dots == 2 and result:
            result.pop()
            dots = 0

    return ''.join(result)


if __name__ == '__main__':
    # sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
    # sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='866')
    # data = input()
    print(sys.stdin.encoding, sys.stdout.encoding)
    data = 'абра-кадабра.'

    # data: str = sys.stdin.read()
    # print(data.encode('cp1251').decode('866'))
    print(data)
    decryption: str = decrypt(data)
    print(decryption)

    # Получаем ввод от пользователя
    user_input = input("Введите что-то: ")

    # Преобразуем строку в байты (по умолчанию это будет utf-8)
    byte_input = user_input.encode('utf-8')

    # Теперь декодируем обратно в строку, предположительно из utf-8
    decoded_input = byte_input.decode('utf-8')

    # Проверяем, похожи ли оригинал и декодированная строка
    if user_input == decoded_input:
        print("Кодировка user_input: 'utf-8'")
    else:
        print("Ой, произошла ошибка с кодировкой!")

    print(byte_input)
    print(byte_input.decode('utf-8'))
