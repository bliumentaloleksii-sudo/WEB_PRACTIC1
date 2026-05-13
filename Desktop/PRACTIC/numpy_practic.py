import numpy as np

# Задаємо межі проміжку [n; m]
n = 2
m = 10

# 1. Створення масиву з 10 випадкових цілих чисел 
# Діапазон від -10 до 20
hw_arr = np.random.randint(-10, 20, size=10)
print(f"Початковий масив: {hw_arr}")

# 2. Фільтрація непарних елементів
odds = hw_arr[hw_arr % 2 != 0]

if len(odds) > 0:
    print(f"Непарні елементи масиву: {odds}")
    
    # Визначаємо найбільший і найменший серед непарних
    max_odd = np.max(odds)
    min_odd = np.min(odds)
    print(f"Найбільший непарний елемент: {max_odd}")
    print(f"Найменший непарний елемент: {min_odd}")
    
    # 3. Визначаємо кількість таких максимальних і мінімальних елементів у початковому масиві
    count_max_odd = np.sum(hw_arr == max_odd)
    count_min_odd = np.sum(hw_arr == min_odd)
    print(f"Кількість елементів, що дорівнюють {max_odd}, у масиві: {count_max_odd}")
    print(f"Кількість елементів, що дорівнюють {min_odd}, у масиві: {count_min_odd}")
else:
    print("У згенерованому масиві немає непарних чисел.")

# 4. Обчислення суми парних додатних чисел з проміжку [n; m]
condition = (hw_arr % 2 == 0) & (hw_arr > 0) & (hw_arr >= n) & (hw_arr <= m)

# Робимо вибірку за умовою
even_pos_in_range = hw_arr[condition]
print(f"\nПарні додатні числа з проміжку [{n}; {m}]: {even_pos_in_range}")

# Рахуємо суму
sum_result = np.sum(even_pos_in_range)
print(f"Сума цих чисел: {sum_result}")
