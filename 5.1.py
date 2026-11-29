logs = [
    "192.168.1.1 [200]",
    "10.0.0.5 [404]",
    "192.168.1.1 [200]",
    "8.8.8.8 [200]",
    "10.0.0.5 [200]",
    "192.168.1.1 [500]"
]

unique_ips = set()  # Для уникальных IP
success_counts = {}  # Словарь для подсчета статусов 200

for log in logs:
    # Разбиваем строку по пробелу
    parts = log.split()
    ip = parts[0]
    status = parts[1].strip("[]")  # Убираем скобки: "[200]" -> "200"

    unique_ips.add(ip)

    if status == "200":
        # Считаем количество успешных запросов для каждого IP
        success_counts[ip] = success_counts.get(ip, 0) + 1

print(f"Уникальные IP ({len(unique_ips)} шт.): {unique_ips}")
print("Количество успешных запросов (200):")
for ip, count in success_counts.items():
    print(f"  {ip}: {count}")