import os.path
import re

BASE_DIR = 'D:\\VBoxShare'
FILE_NAME = 'output.txt'
OUTPUT_FILE = os.path.join(BASE_DIR, FILE_NAME)

def file_calc_size(output_file):
# print(OUTPUT_FILE)
    with open(output_file, 'r', encoding='utf-8') as file:
        text = file.read()
        lines = re.findall(r'^(?!d)(?!total)(?!\s*$).+', text, re.MULTILINE)
        print(len(lines), lines)
        lines_sizes = [int(line.split()[4]) for line in lines]
        print(lines_sizes)
        files_size = sum(lines_sizes)
        print(files_size)
        # print(lines)
        number_of_lines = len(lines)
        dirs_lines = re.findall(r"^d\w*", text, re.IGNORECASE | re.MULTILINE)
        number_of_dirs = len(dirs_lines)
        print(number_of_lines, number_of_dirs)



file_calc_size(OUTPUT_FILE)
