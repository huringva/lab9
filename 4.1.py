old_dict = {"a": 1, "b": 2, "c": 1, "d": 3}

# Используем dict comprehension
# set(old_dict.values()) берет уникальные значения
# Для каждого значения собираем список ключей, где оно встречается
new_dict = {v: [k for k, val in old_dict.items() if val == v] for v in set(old_dict.values())}

print("Старый словарь:", old_dict)
print("Новый словарь:", new_dict)