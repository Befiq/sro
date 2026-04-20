# Ввод текста
text = input("Введите текст: ")

# Приводим к нижнему регистру
text = text.lower()

# Убираем знаки препинания
clean_text = ""
for ch in text:
    if ch.isalpha() or ch == " ":
        clean_text += ch

# Разбиваем на слова
words = clean_text.split()

# Количество слов
print("Количество слов:", len(words))

# Подсчет частоты слов
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# Повторяющиеся слова
print("Повторяющиеся слова:")
found = False
for word in word_count:
    if word_count[word] > 1:
        print(f"{word} - {word_count[word]}")
        found = True

if not found:
    print("Нет повторяющихся слов")

# Самые частые слова
max_count = max(word_count.values()) if words else 0

print("Самое частое слово(а):")
for word in word_count:
    if word_count[word] == max_count:
        print(f"{word} - {max_count}")