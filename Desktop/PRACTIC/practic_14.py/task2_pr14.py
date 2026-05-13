import datetime

# 1 Створюємо об'єкт з датою народження
happy = datetime.date(2008, 1, 2)

# Словник для перекладу днів тижня українською
weekdays_ua = {
    0: "Понеділок", 1: "Вівторок", 2: "Середа", 
    3: "Четвер", 4: "П'ятниця", 5: "Субота", 6: "Неділя"
}

# 2 Формуємо запитання та відповіді
q1 = "Яка дата вашого народження?"
a1 = happy.strftime("%d.%m.%Y")

q2 = "У який день тижня ви народилися?"
# happy.weekday() повертає число від 0 до 6
a2 = weekdays_ua[happy.weekday()]

q3 = "Коли вам буде (або вже було) 13 330 днів від народження?"
# Додаємо інтервал у 13330 днів за допомогою timedelta
target_date = happy + datetime.timedelta(days=13330)
a3 = target_date.strftime("%d.%m.%Y")

# 3 Записуємо результати у файл
output_filename = "birthday_info.txt"
with open(output_filename, 'w', encoding='utf-8') as file:
    file.write(f"{q1}: {a1}\n")
    file.write(f"{q2}: {a2}\n")
    file.write(f"{q3}: {a3}\n")

print(f"[+] Відповіді успішно розраховано та збережено у файл '{output_filename}'.")