import datetime

# 1 Отримуємо поточну дату та час
now = datetime.datetime.now()

# Визначаємо формат запису (наприклад: Рік-Місяць-День Година:Хвилина:Секунда)
dt_format = "%Y-%m-%d %H:%M:%S"

# 2 Записуємо у файл today.txt
with open('today.txt', 'w', encoding='utf-8') as file:
    file.write(now.strftime(dt_format))
print("[+] Поточну дату та час записано у файл 'today.txt'.")

# 3 Зчитуємо дані з файлу
with open('today.txt', 'r', encoding='utf-8') as file:
    today_string = file.read().strip()

# 4 Розбираємо (парсимо) рядок назад в об'єкт datetime
parsed_datetime = datetime.datetime.strptime(today_string, dt_format)

# 5 Виводимо складові на екран
print("\n Розбір складових дати та часу")
print(f"Зчитаний рядок: {today_string}")
print(f"Рік:     {parsed_datetime.year}")
print(f"Місяць:  {parsed_datetime.month}")
print(f"День:    {parsed_datetime.day}")
print(f"Година:  {parsed_datetime.hour}")
print(f"Хвилина: {parsed_datetime.minute}")
print(f"Секунда: {parsed_datetime.second}")
print()