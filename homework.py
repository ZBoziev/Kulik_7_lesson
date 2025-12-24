# Задача 1 (базовая, while + функции)
# Напиши функцию print_numbers(n), которая:
# Принимает число n
# Выводит все числа от 1 до n с помощью цикла while
# Возвращает количество выведенных чисел
#from itertools import count

# def print_numbers(n):
#     current = 1  # начинаем с 1
#     count = 0  # счётчик чисел
#
#     while current <= n:  # пока не дошли до n
#         print(current)  # выводим текущее число
#         current += 1  # увеличиваем на 1
#         count += 1  # считаем количество
#
#     return count  # возвращаем количество
# print_numbers(8)

# Задача 2: Напиши функцию is_even(number), которая:
# Принимает число
# Возвращает True, если число чётное
# Возвращает False, если число нечётное
# Затем используй эту функцию в цикле, чтобы вывести только чётные числа от 1 до 20.

# def is_even(number):
#     for number in range(1, 20):
#
# is_even(1)

# i = 1
# def is_even(i):
#     if i % 2 == 0:
#         return True
#     else:
#         return False
# for i in range(1, 21):
#     if is_even(i):  # ← вызываем функцию и проверяем результат
#         print(i)  # ← выводим только если is_even(i) вернула True


# Задача 3:
# "Угадай число" - напиши программу, которая:
# Загадывает число от 1 до 10 (например, 7)
# Просит пользователя угадать
# Даёт подсказки "больше" или "меньше"
# Считает количество попыток
# Заканчивается, когда пользователь угадает
# i = 7
# attempts = 0
# while True:
#     attempts += 1
#     num = int(input('Введите предполагаемое число: '))
#     if num > i:
#         print('меньше')
#     elif num < i:
#         print('больше')
#     else:
#         print('Угадал!')
#         print(f'Количество попыток: {attempts}')
#         break

# Задача 4:
# Функция calculate_discount(price, percent)
# Напиши функцию, которая:
# Принимает цену товара и процент скидки
# Возвращает цену со скидкой
# Если процент скидки > 50%, выводит предупреждение
# Если цена отрицательная, возвращает 0

# def calculate_discount(price, percent):
#     if price <= 0:
#         return 0
#     elif percent > 50:
#         print("Alert, скидка слишком большая")
#         return price - (price * percent / 100)
#     else:
#         return price - (price * percent / 100)
#
# print(calculate_discount(100, 10))   # 90.0
# print(calculate_discount(100, 60))   # Alert + 40.0
# print(calculate_discount(-50, 10))   # 0

# Задача 5: Валидация пароля
# Напиши функцию validate_password(password), которая проверяет:
# Длина не менее 8 символов
# Содержит хотя бы одну цифру
# Содержит хотя бы одну заглавную букву
# Возвращает True/False

# def validate_password(password):
#     if len(password) < 8:
#         return False
#     if not any(char.isdigit() for char in password):
#         return False
#     if not any(char.isupper() for char in password):
#         return False
#
#     return True
#
# print(validate_password("Pass123"))    # False (меньше 8)
# print(validate_password("Password"))   # False (нет цифр)
# print(validate_password("password123")) # False (нет заглавных)
# print(validate_password("Password123")) # True

# Задача 6: Факториал числа
# Напиши функцию factorial(n), которая:
# Вычисляет факториал числа: n! = n × (n-1) × (n-2) × ... × 1
# Факториал 0 = 1
# Используй цикл while
# Подсказки:
# Начинай с result = 1
# Цикл while n > 0:
# Умножай result на n, затем уменьшай n на 1


def factorial(n):
    result = 1
    while n > 0:
        result = result * n  # ← УМНОЖАЕМ и СОХРАНЯЕМ
        n = n - 1            # ← УМЕНЬШАЕМ n
    return result            # ← ВОЗВРАЩАЕМ ПОСЛЕ ВСЕХ УМНОЖЕНИЙ


print(factorial(5))  # 120 (5×4×3×2×1)
print(factorial(0))  # 1
print(factorial(1))  # 1