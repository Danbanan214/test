import hashlib

users_db = {}

def hash_password(password):
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    return hashed_password

def register_user(username, password):
    if username in users_db:
        print("Логін уже використовується.")
    else:
        users_db[username] = hash_password(password)
        print(f"Користувача {username} успішно зареєстровано.")

def authenticate_user(username, password):
    if username in users_db:
        hashed_password = hash_password(password)
        if users_db[username] == hashed_password:
            print(f"Ласкаво просимо, {username}!")
            return True
        else:
            print("Невірний пароль.")
    else:
        print("Користувача не знайдено.")
    return False
transaction_management.py
from datetime import datetime

transactions = {}

def add_transaction(username, amount, date, category):
    transaction_id = len(transactions) + 1
    transactions[transaction_id] = {
        'username': username,
        'amount': amount,
        'date': date,
        'category': category
    }
    print(f"Транзакцію {transaction_id} успішно додано.")

def edit_transaction(transaction_id, amount=None, date=None, category=None):
    if transaction_id in transactions:
        if amount:
            transactions[transaction_id]['amount'] = amount
        if date:
            transactions[transaction_id]['date'] = date
        if category:
            transactions[transaction_id]['category'] = category
        print(f"Транзакція {transaction_id} успішно відредагована.")
    else:
        print("Транзакція з таким ID не знайдена.")

def delete_transaction(transaction_id):
    if transaction_id in transactions:
        del transactions[transaction_id]
        print(f"Транзакція {transaction_id} успішно видалена.")
    else:
        print("Транзакція з таким ID не знайдена.")

def calculate_total(category=None, index=0, total=0):
    keys = list(transactions.keys())
    if index == len(keys):
        return total
    if category:
        if transactions[keys[index]]['category'] == category:
            total += transactions[keys[index]]['amount']
    else:
        total += transactions[keys[index]]['amount']
    return calculate_total(category, index + 1, total)

def view_balance(username):
    balance = sum([t['amount'] for t in transactions.values() if t['username'] == username])
    print(f"Ваш поточний баланс: {balance}")
    return balance

def generate_report(username):
    print(f"Звіт по транзакціям користувача {username}:")
    for t_id, t in transactions.items():
        if t['username'] == username:
            print(f"ID: {t_id}, Сума: {t['amount']}, Дата: {t['date']}, Категорія: {t['category']}")