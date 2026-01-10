import subprocess


def run_program():
    res = subprocess.run(['python', 'test_program.py'], input=b'some input\nother input')#, stderr=subprocess.STDOUT)#capture_output=True)#, input=b'some input\nother input') # stderr=subprocess.STDOUT)# capture_output=True)
    print(res)


if __name__ == '__main__':
    run_program()