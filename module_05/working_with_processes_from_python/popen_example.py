import subprocess


# С Popen — процесс запускается параллельно
process = subprocess.Popen(['ping', 'google.com'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
print("Ping запущен в фоне")

# Можно позже проверить статус
if process.poll() is None:
    print("Ping всё ещё работает")

# Для получения вывода нужно явно вызвать communicate()
stdout_bytes, _ = process.communicate()
stdout = stdout_bytes.decode("cp866", errors="replace")
print(stdout)
