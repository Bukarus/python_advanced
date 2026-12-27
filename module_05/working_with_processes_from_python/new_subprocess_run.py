import time
import subprocess


def simple_popen():
    p = subprocess.Popen(['python', r'module_05\working_with_processes_from_python\new_test_program.py'])
    return p


if __name__ == '__main__':
    res = simple_popen()
