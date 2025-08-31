# bank.py

class BankAccount:
    def __init__(self, account_number, name, pin, balance=0):
        self.account_number = account_number
        self.name = name
        self.pin = pin
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"₹{amount} deposited. New balance: ₹{self.balance}"
        return "Invalid deposit amount."

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid withdrawal amount."
        elif amount > self.balance:
            return "Insufficient balance."
        else:
            self.balance -= amount
            return f"₹{amount} withdrawn. New balance: ₹{self.balance}"

    def display(self):
        return f"Account Number: {self.account_number}\nAccount Holder: {self.name}\nBalance: ₹{self.balance}"
