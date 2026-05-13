import pandas as pd

# Створення датафрейму
data = {
    'ПІБ': ['Іванов І.І.', 'Петров П.П.', 'Сидоров С.С.', 'Коваленко К.К.', 'Шевченко Ш.Ш.'],
    'Зріст': [180, 175, 190, 165, 182],
    'Вага': [80, 75, 95, 60, 85]
}
df_hw = pd.DataFrame(data, index=['a', 'b', 'c', 'd', 'e'])
print("Вихідний датафрейм")
print(df_hw)

# 1 Сортування за зростанням зрісту
# ascending=True означає сортування від найменшого до найбільшого
df_sorted_by_height = df_hw.sort_values(by='Зріст', ascending=True)
print("\n Відсортовано за зростанням зрісту")
print(df_sorted_by_height)

# 2 Сортування за спаданням ваги
# ascending=False означає сортування від найбільшого до найменшого
df_sorted_by_weight = df_hw.sort_values(by='Вага', ascending=False)
print("\n Відсортовано за спаданням ваги")
print(df_sorted_by_weight)
