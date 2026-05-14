import hashlib

users = {}

def hash_pass(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(username, password):
    if username in users:
        print("Логін вже використовується.")
    else:
        users[username] = hash_pass(password)
        print(f"Користувач {username} зареєстрований.")

def login(username, password):
    if username in users:
        if users[username] == hash_pass(password):
            print(f"Вітаємо, {username}!")
        else:
            print("Невірний пароль.")
    else:
        print("Користувача не знайдено.")
register("goiteens", "Ukraine1991")
login("goiteens", "Ukraine1991")
login("goiteens", "wrongpassword")