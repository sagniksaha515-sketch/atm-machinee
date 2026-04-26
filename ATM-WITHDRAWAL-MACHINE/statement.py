def add_to_history(history, type, amount):
    history.append(f"{type}: rs{amount:.2f}")

def show_statement(history):
    print("\n---transaction ki itihas ---")
    if not history:
        print("koi transaction itihas nhi h tera")
    for item in history:
        print(item)