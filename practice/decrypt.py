import re

def process_string(s):
    # Удаляем одну точку после буквы
    s = re.sub(r'([^\s.])\.([^.])', r'\1\2', s)
    # Удаляем две точки, если они следуют за символом
    s = re.sub(r'([^\s.])\.\.', '', s)
    return s

def decrypt(cipher_text):
    current_text = cipher_text
    # Продолжаем обрабатывать строку, пока есть изменения
    while True:
        new_text = process_string(current_text)
        if new_text == current_text:  # Если изменений больше нет, выходим из цикла
            break
        current_text = new_text
    return current_text

if __name__ == "__main__":
    import sys
    input_text = sys.stdin.read().strip()
    print(decrypt(input_text))