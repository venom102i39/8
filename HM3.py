def login(username, password):
    correct_username = "professional"
    correct_password = "32405"
    try:
        assert username == correct_username and password == correct_password
        print("Вхід виконано успішно")
    except AssertionError:
        print("Невірне ім'я користувача або пароль")
login("professional", "32405")
login("test", "11111")
"""Завдання 3"""