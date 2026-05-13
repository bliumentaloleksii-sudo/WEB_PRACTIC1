import pandas as pd
import csv
import os

# Підготовка: Створення тестового файлу .csv
csv_filename = 'students_data.csv'

# Використовуємо знайомі тобі дані для наочності
data = {
    'ПІБ': ['Блюменталь Олексій', 'Іваненко Іван', 'Шевченко Анна'],
    'Місто': ['Харків', 'Київ', 'Львів'],
    'Університет': ['ХНУ ім. В.Н. Каразіна', 'КПІ ім. Ігоря Сікорського', 'ЛНУ ім. І. Франка'],
    'Спеціальність': ['Комп\'ютерні науки', 'Інженерія ПЗ', 'Кібербезпека']
}

# Створюємо DataFrame і зберігаємо його у CSV
df_initial = pd.DataFrame(data)
df_initial.to_csv(csv_filename, index=False, encoding='utf-8')
print(f"[*] Файл {csv_filename} успішно створено.\n")

# ЗАДАЧА 1 Читання .csv через Pandas
print("ЗАДАЧА 1 Читання через Pandas")
# pd.read_csv автоматично зчитує файл і формує зручну таблицю (DataFrame)
df_read = pd.read_csv(csv_filename, encoding='utf-8')
print(df_read)
print()

# ЗАДАЧА 2 Читання .csv по рядках через модуль csv
print("ЗАДАЧА 2 Читання по рядках (бібліотека csv)")
# Відкриваємо файл за допомогою менеджера контексту with open
with open(csv_filename, mode='r', encoding='utf-8') as file:
    # Створюємо об'єкт reader
    csv_reader = csv.reader(file)
    
    # Перебираємо файл рядок за рядком (кожен рядок це список)
    for row_number, row in enumerate(csv_reader):
        print(f"Рядок {row_number} {row}")
        print()
