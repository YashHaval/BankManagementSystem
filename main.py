# main.py

from bank import BankAccount
from utils import load_accounts, save_accounts, log_transaction, show_transactions, authenticate

accounts = load_accounts()

def create_account():
    acc_no = input("Enter new account number: ")
    if acc_no in accounts:
        print("Account already exists!")
        return
    name = input("Enter account holder name: ")
    pin = input("Set 4-digit PIN: ")
    accounts[acc_no] = BankAccount(acc_no, name, pin)
    print("Account created successfully!")

def deposit_money(account):
    amount = float(input("Enter amount to deposit: "))
    print(account.deposit(amount))
    log_transaction(account.account_number, "Deposit", amount)

def withdraw_money(account):
    amount = float(input("Enter amount to withdraw: "))
    print(account.withdraw(amount))
    log_transaction(account.account_number, "Withdraw", amount)

def bank_menu():
    while True:
        print("\n====== Bank Management System ======")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            create_account()
        elif choice == '2':
            account = authenticate(accounts)
            if account:
                user_menu(account)
        elif choice == '3':
            save_accounts(accounts)
            print("Thank you for using Bank Management System!")
            break
        else:
            print("Invalid choice! Try again.")

def user_menu(account):
    while True:
        print("\n--- User Menu ---")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Logout")
        choice = input("Enter your choice: ")

        if choice == '1':
            deposit_money(account)
        elif choice == '2':
            withdraw_money(account)
        elif choice == '3':
            print(account.display())
        elif choice == '4':
            show_transactions(account.account_number)
        elif choice == '5':
            print("Logging out...")
            save_accounts(accounts)
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    bank_menu()
