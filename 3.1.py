def batch_generator(iterable, size):
    """Генератор, разбивающий список на подсписки."""
    for i in range(0, len(iterable), size):
        # Срез возвращает новый список
        yield iterable[i:i + size]

# Тестирование
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print("Разбиваем на подсписки по 3:")
for batch in batch_generator(my_list, 3):
    print(batch)