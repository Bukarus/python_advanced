import os.path
import re

BASE_DIR = 'C:\\vboxlinux'
FILE_NAME = 'output.txt'
OUTPUT_FILE = os.path.join(BASE_DIR, FILE_NAME)
list_of_names_sizes = ['Кб', 'Мб', 'Гб', 'Тб']
level = -1


def file_calc_size(output_file):
    global level
    # global list_of_names_sizes
    # print(list_of_names_sizes)
    # print(OUTPUT_FILE)
    with open(output_file, 'r', encoding='utf-8') as file:
        text = file.read()
        lines = re.findall(r'^(?!d)(?!total)(?!\s*$).+', text, re.MULTILINE)
        lines_sizes = [int(line.split()[4]) for line in lines]
        files_size = sum(lines_sizes)
        number_of_lines = len(lines)
        dirs_lines = re.findall(r"^d\w*", text, re.IGNORECASE | re.MULTILINE)
        number_of_dirs = len(dirs_lines)
        # print(number_of_lines, number_of_dirs)
        while files_size >= 1024:
            files_size /= 1024
            files_size = round(files_size, 2)
            level += 1
    result = f"{files_size} {list_of_names_sizes[level]}" if level >= 0 else f"{files_size}"
    # print(result)
    return result


print(file_calc_size(OUTPUT_FILE))
