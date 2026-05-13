def search_criminal(input_db, output_file, search_query):
    """Шукає злочинця за ПІБ та зберігає результат у новий файл."""
    found_records = 0

    try:
        # Відкриваємо одразу два файли: один на читання, інший на запис
        with open(input_db, 'r', encoding='utf-8') as infile, \
             open(output_file, 'w', encoding='utf-8') as outfile:
            
            for line in infile:
                # Розділяємо рядок (припускаємо, що дані розділені комою)
                parts = line.split(',')
                if len(parts) >= 1:
                    # Перший елемент - це ПІБ. Прибираємо зайві пробіли.
                    full_name = parts[0].strip()
                    
                    # Шукаємо збіг (без урахування регістру літер)
                    if search_query.lower() in full_name.lower():
                        outfile.write(line)
                        found_records += 1

        # Виводимо звіт про роботу
        print("\n Результати пошуку")
        if found_records > 0:
            print(f"Знайдено записів: {found_records}.")
            print(f"Дані успішно експортовано у файл '{output_file}'.")
        else:
            print(f"Осіб із ПІБ '{search_query}' не знайдено.")

    except FileNotFoundError:
        print(f"Помилка: Базу даних '{input_db}' не знайдено.")

# ТЕСТУВАННЯ
# 1. Створюємо тестову базу даних (формат: ПІБ, адреса, рік, зріст, вага)
database_filename = 'criminals_db.txt'
db_data = [
    "Шевченко Тарас Григорович, вул. Центральна 1, 1980, 185, 90\n",
    "Коваленко Іван Петрович, вул. Лісова 5, 1992, 178, 85\n",
    "Бойко Петро Олексійович, вул. Садова 12, 1985, 190, 100\n",
    "Шевченко Тарас Миколайович, пр. Миру 42, 1999, 182, 78\n"
]

with open(database_filename, 'w', encoding='utf-8') as f:
    f.writelines(db_data)

# 2. Виконуємо пошук (шукаємо всіх "Шевченко Тарас")
target_name = "Шевченко Тарас"
results_filename = 'search_results.txt'

search_criminal(database_filename, results_filename, target_name)
