# Спосіб 1 Через параметри
def find_max_in_nested(nested_list):
    """Шукає абсолютний максимальний елемент у списку списків."""
    max_val = float('-inf')  # Початкове значення - найменше можливе число
    
    for sublist in nested_list:
        for item in sublist:
            if item > max_val:
                max_val = item
                
    return max_val


# Спосіб 2 Через глобальні змінні
hw_global_list = []
hw_global_max = None

def find_max_global():
    global hw_global_list, hw_global_max
    hw_global_max = float('-inf')
    
    for sublist in hw_global_list:
        for item in sublist:
            if item > hw_global_max:
                hw_global_max = item
