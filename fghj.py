users_db = {}

def register_user(username, password):  # 2 usages
    if username in users_db:
        print("Цей логін використовується. Оберіть інший.")
    else:
        hashed_password = hash(password)
        users_db[username] = hashed_password
        print(f"Користувача {username} успішно зареєстровано.")
        print(users_db)

def authenticate_user(username, password):  # 1 usage
    if username in users_db:
        hashed_password = hash(password)
        if users_db[username] == hashed_password:
            print(f"Ласкаво просимо, {username}!")
        else:
            print("Невірний пароль. Спробуйте ще раз.")
    else:
        print("Користувача з таким логіном не існує.")

register_user(username="admin", password="admin")
register_user(username="admin", password="admin")
authenticate_user("admin", "password")