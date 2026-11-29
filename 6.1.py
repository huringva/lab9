def prime_generator():
    """Бесконечный генератор простых чисел."""
    yield 2 # Первое простое число
    num = 3
    while True:
        is_prime = True
        # Проверяем делители только до квадратного корня из числа
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
        num += 2 # Проверяем только нечетные числа

# Использование
primes = prime_generator()

print("Первые 20 простых чисел:")
for _ in range(20):
    # next() запрашивает следующее значение у генератора
    print(next(primes), end=" ")
print()