import logging

logging.basicConfig(filename='finance_app.log',
                    level=logging.DEBUG,
                    format='%(asctime)s - %(levelname)s - %(message)s')

def log_transaction(transaction_id, username, amount, date, category):
    logging.info(f"Транзакція {transaction_id} додана користувачем {username}: Сума {amount}, Дата {date}, Категорія {category}")

def log_error(message):
    logging.error(message)