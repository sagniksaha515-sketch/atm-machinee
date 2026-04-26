
def deposit(balance, amount):
    if amount > 0:
        balance += amount
        print(f"Successfully deposited rs{amount}")
    return balance