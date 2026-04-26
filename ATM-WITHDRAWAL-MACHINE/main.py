from deposit_money import deposit
from withdraw_money import withdraw
from display_balance import show_balance
from statement import show_statement, add_to_history

balance = 0.0
history = []

while True:
    print("\n--- ATM MENU ---")
    print("1. Deposit\n2. Withdraw\n3. Balance\n4. Statement\n5. Exit")
    choice = input("Enter choice (1-5): ")

    if choice == '1':
        amount = float(input("Enter deposit amount: "))
        balance = deposit(balance, amount)
        add_to_history(history, "Deposit", amount)
        
    elif choice == '2':
        amount = float(input("Enter withdrawal amount: "))
        balance = withdraw(balance, amount)
        add_to_history(history, "Withdrawal", amount)

    elif choice == '3':
        show_balance(balance)

    elif choice == '4':
        show_statement(history)

    elif choice == '5':
        print("ATM use krne k lie sukria")
        break
    else:
        print("sehi h number dal le last bar bol rha hu.")