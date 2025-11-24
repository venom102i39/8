def check_age(age):
    try:
        assert age >= 18
        print("Ви можете використовувати цей сервіс")
    except AssertionError:
        print("Вам має бути 18+ років")
check_age(26)
check_age(16)
"""Завдання 4"""