# utils.py

from bank import BankAccount

ACCOUNTS_FILE = "accounts.txt"
TRANSACTIONS_FILE = "transactions.txt"

def load_accounts():
    accounts = {}
    try:
        with open(ACCOUNTS_FILE, "r") as f:
            for line in f:
                acc_no, name, pin, balance = line.strip().split(",")
                accounts[acc_no] = BankAccount(acc_no, name, pin, float(balance))
    except FileNotFoundError:
        pass
    return accounts

def save_accounts(accounts):
    with open(ACCOUNTS_FILE, "w") as f:
        for acc in accounts.values():
            f.write(f"{acc.account_number},{acc.name},{acc.pin},{acc.balance}\n")

def log_transaction(acc_no, type, amount):
    with open(TRANSACTIONS_FILE, "a") as f:
        f.write(f"{acc_no},{type},{amount}\n")

def show_transactions(acc_no):
    print(f"\n--- Transaction History for {acc_no} ---")
    try:
        with open(TRANSACTIONS_FILE, "r") as f:
            found = False
            for line in f:
                a_no, type, amount = line.strip().split(",")
                if a_no == acc_no:
                    print(f"{type}: ₹{amount}")
                    found = True
            if not found:
                print("No transactions yet.")
    except FileNotFoundError:
        print("No transactions yet.")

def authenticate(accounts):
    acc_no = input("Enter account number: ")
    pin = input("Enter PIN: ")
    if acc_no in accounts and accounts[acc_no].pin == pin:
        print(f"Welcome, {accounts[acc_no].name}!")
        return accounts[acc_no]
    print("Invalid account number or PIN!")
    return None
