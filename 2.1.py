text1 = "Python это мощный язык программирования"
text2 = "Java и Python очень популярные языки программирования"

# Приводим к нижнему регистру и разбиваем на слова
words1 = set(text1.lower().split())
words2 = set(text2.lower().split())

# Используем пересечение множеств (& или .intersection)
common_words = words1 & words2

print(f"Общие слова: {common_words}")