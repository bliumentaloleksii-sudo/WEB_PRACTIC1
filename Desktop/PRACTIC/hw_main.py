import hw_module

# Вхідні дані
list_of_lists_1 = [[2, -5], [-2, 3], [-4, 7]]
list_of_lists_2 = [[-2, 3], [-4, 9], [-1, 7]]

print("1. Спосіб параметрів")
res1 = hw_module.find_max_in_nested(list_of_lists_1)
res2 = hw_module.find_max_in_nested(list_of_lists_2)
print(f"Макс. елемент для 1 списку: {res1}")  # Очікується 7
print(f"Макс. елемент для 2 списку: {res2}")  # Очікується 9
print ()
print("2. Спосіб глобальних змінних")
# Задаємо значення глобальній змінній у модулі
hw_module.hw_global_list = list_of_lists_1
hw_module.find_max_global()
print(f"Макс. елемент (глобальний) для 1 списку: {hw_module.hw_global_max}")

# Змінюємо значення для другого тесту
hw_module.hw_global_list = list_of_lists_2
hw_module.find_max_global()
print(f"Макс. елемент (глобальний) для 2 списку: {hw_module.hw_global_max}")
