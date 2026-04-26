def withdraw(balance, amount):
    if amount > balance:
        print("❌ Utna peyse he nehi tere pas!")
    elif amount <= 0:
        print("❌ kuch to daal de.")
    else:
        balance -= amount
        print(f"✅ Successfully withdrew rs{amount:.2f}")
    return balance