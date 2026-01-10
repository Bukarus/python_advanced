import subprocess
import shlex
import json


def get_public_ip():
    """
    Запускает команду curl через subprocess с помощью shlex для токенизации,
    парсит вывод и возвращает публичный IP-адрес как строку.
    """
    # Исходная команда
    command = 'curl -i -H "Accept: application/json" -X GET https://api.ipify.org?format=json'

    # Токенизируем команду с помощью shlex
    args = shlex.split(command)

    try:
        # Запускаем процесс и получаем stdout
        result = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=10,
            check=True
        )

        # Разбиваем вывод на строки
        lines = result.stdout.splitlines()

        # Ищем строку с JSON (начинается с {)
        json_line = next((line for line in lines if line.strip().startswith('{')), None)

        # Если нашли, парсим JSON и возвращаем IP
        if json_line:
            data = json.loads(json_line)
            return data.get('ip')
        else:
            return None

    except Exception as e:
        print(f"Ошибка: {e}")
        return None


# Пример использования
if __name__ == "__main__":
    ip = get_public_ip()
    if ip:
        print(f"Публичный IP: {ip}")
    else:
        print("Не удалось получить IP")
