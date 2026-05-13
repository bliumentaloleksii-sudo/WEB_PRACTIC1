import torch

# 1. Створюємо два випадкових тензори (5, 5)
t1 = torch.rand(5, 5)
t2 = torch.rand(5, 5)

print("Тензор 1:\n", t1)
print("\nТензор 2:\n", t2)

# 2. Створюємо маску (True там, де t1 > t2)
mask = t1 > t2
print("\nМаска (t1 > t2):\n", mask)

# 3. Застосовуємо маску за допомогою torch.where()
# Якщо mask == True, беремо елемент з t1, інакше ставимо 0
masked_tensor = torch.where(mask, t1, torch.zeros_like(t1))

print("\nТензор 1 після застосування маски (невідповідні замінені на 0):\n", masked_tensor)
