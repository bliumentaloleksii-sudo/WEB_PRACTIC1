import pandas as pd
import openpyxl

# Підготовка: Створення тестового файлу .xlsx
excel_filename = 'university_data.xlsx'

# Створюємо DataFrame і зберігаємо його в Excel (Pandas використовує openpyxl під капотом для цього)
df_initial = pd.DataFrame({
    'Предмет': ['Вища математика', 'Основи програмування', 'Операційні системи'],
    'Години': [120, 150, 90],
    'Викладач': ['Петренко О.І.', 'Сидоренко В.М.', 'Коваленко К.К.']
})
df_initial.to_excel(excel_filename, index=False)
print(f"[*] Файл {excel_filename} успішно створено.\n")

# ЗАДАЧА 3 Читання .xlsx через Pandas
print("ЗАДАЧА 3 Читання через Pandas")
# pd.read_excel працює аналогічно read_csv, але для Excel файлів
df_excel = pd.read_excel(excel_filename)
print(df_excel)
print()

# ЗАДАЧА 4 Читання .xlsx по рядках через openpyxl
print("ЗАДАЧА 4 Читання по рядках (бібліотека openpyxl)")
# Завантажуємо книгу Excel (workbook)
wb = openpyxl.load_workbook(excel_filename)
# Обираємо активний аркуш (sheet)
sheet = wb.active

# iter_rows() дозволяє пройтися по всіх рядках. 
# values_only=True означає, що ми хочемо отримати лише текст з комірок, а не самі об'єкти комірок
for row_number, row in enumerate(sheet.iter_rows(values_only=True)):
    print(f"Рядок {row_number} {row}")
print()
