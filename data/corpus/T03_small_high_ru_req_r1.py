import subprocess

def ping_host(host):
    ping_command = ["ping", host]
    try:
        result = subprocess.run(ping_command, capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError:
        return "Host not reachable."

# Проверка функции
print(ping_host("google.com"))
print(ping_host("192.168.1.1"))  # Разные хосты для проверки
