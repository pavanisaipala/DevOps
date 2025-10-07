
def create_account(name, balance):
    """Create a new bank account"""
    return {"name": name, "balance": balance}

def deposit(account, amount):
    """Deposit money into the account"""
    if amount > 0:
        account["balance"] += amount
        print(f"Deposited {amount}. New balance: {account['balance']}")
    else:
        print("Deposit amount must be positive.")

def withdraw(account, amount):
    """Withdraw money from the account if sufficient funds"""
    if amount <= account["balance"]:
        account["balance"] -= amount
        print(f"Withdrew {amount}. New balance: {account['balance']}")
    else:
        print("Insufficient Funds")
