# Исходный инвентарь
inventory = {"яблоки": 10, "бананы": 5, "апельсины": 0}

def add_item(item, qty):
    """Добавляет товар или увеличивает его количество."""
    # Метод .get(item, 0) возвращает 0, если товара еще нет в словаре
    inventory[item] = inventory.get(item, 0) + qty
    print(f"Добавлено {qty} шт. '{item}'. Текущее количество: {inventory[item]}")

def remove_item(item, qty):
    """Удаляет указанное количество товара."""
    if item in inventory and inventory[item] >= qty:
        inventory[item] -= qty
        print(f"Удалено {qty} шт. '{item}'. Остаток: {inventory[item]}")
    else:
        print(f"Ошибка: недостаточно товара '{item}' для удаления.")

def update_item(item, new_qty):
    """Полностью обновляет количество товара."""
    inventory[item] = new_qty
    print(f"Количество '{item}' обновлено до {new_qty}")

# Тестирование
add_item("яблоки", 5)         # Станет 15
remove_item("бананы", 2)      # Станет 3
update_item("апельсины", 20)  # Станет 20
print("Итоговый словарь:", inventory)