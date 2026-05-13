def analyze_text_file(filename):
    """Функція для аналізу кількості символів та довжини рядків у файлі."""
    total_chars = 0
    max_len = -1
    min_len = float('inf')
    max_line_num = 0
    min_line_num = 0

    try:
        # Відкриваємо файл на читання з кодуванням utf-8
        with open(filename, 'r', encoding='utf-8') as file:
            for line_number, line in enumerate(file, 1):
                # Рахуємо всі символи (включаючи пробіли та знаки переносу)
                total_chars += len(line)
                
                # Для коректного визначення довжини самого тексту відкидаємо символ \n в кінці
                clean_line_length = len(line.rstrip('\n'))

                # Перевірка на максимальну довжину
                if clean_line_length > max_len:
                    max_len = clean_line_length
                    max_line_num = line_number

                # Перевірка на мінімальну довжину
                if clean_line_length < min_len:
                    min_len = clean_line_length
                    min_line_num = line_number

        # Виведення результатів
        print("Результати аналізу файлу")
        print(f"Загальна кількість символів: {total_chars}")
        
        if max_len != -1:
            print(f"Рядок з максимальною довжиною ({max_len} симв.): №{max_line_num}")
            print(f"Рядок з мінімальною довжиною ({min_len} симв.): №{min_line_num}")
        else:
            print("Файл порожній.")

    except FileNotFoundError:
        print(f"Помилка: Файл '{filename}' не знайдено.")

# Тестування
# 1. Створюємо тестовий файл
test_filename = 'sample_text.txt'
with open(test_filename, 'w', encoding='utf-8') as f:
    f.write("Це перший рядок тексту.\n")
    f.write("Другий рядок є найдовшим у цьому тестовому файлі.\n")
    f.write("Короткий.\n")
    f.write("Останній рядок.")

# 2. Запускаємо аналіз
analyze_text_file(test_filename)
