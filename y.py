transactions = {}

def add_transaction(tx_id, amount):
    transactions[tx_id] = amount
    print("Додано!")

# приклад
add_transaction("1", 100)
add_transaction("2", 200)

print(transactions)