text = input('Введите текст:')

cleaned_text = text.lower().replace(".", "").replace(",", "").replace("!", "").replace("—", "")
words = cleaned_text.split()

unique_words = set(words)

print(f"Исходный текст: {text}\n")
print(f"Всего слов (с повторами): {len(words)}")
print(f"Количество уникальных слов: {len(unique_words)}")
print(f"Список уникальных слов: {unique_words}")