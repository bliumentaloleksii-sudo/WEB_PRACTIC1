import torch
import tensorflow as tf
import time

# Розмір тензора (100 000 рядків, 5 стовпців)
tensor_size = (100000, 5)

print(f"Порівняння швидкодії на тензорах розміром {tensor_size}")

# 1 PyTorch
# Створення
pt_tensor = torch.rand(tensor_size)

# Вимірювання часу суми
start_time = time.time()
pt_sum = torch.sum(pt_tensor)
pt_duration = time.time() - start_time

print(f"PyTorch: Сума = {pt_sum.item():.2f}, Час виконання = {pt_duration:.6f} секунд")

# 2 TensorFlow
# Створення
tf_tensor = tf.random.uniform(tensor_size)

# Вимірювання часу суми
start_time = time.time()
tf_sum = tf.reduce_sum(tf_tensor)
tf_duration = time.time() - start_time

# Для отримання числа у TF використовуємо .numpy()
print(f"TensorFlow: Сума = {tf_sum.numpy():.2f}, Час виконання = {tf_duration:.6f} секунд")

print("\nВисновок:")
if pt_duration < tf_duration:
    print("PyTorch виконав операцію швидше.")
else:
    print("TensorFlow виконав операцію швидше.")
