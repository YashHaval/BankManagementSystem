# Bank Management System

**Description:**  
A **console-based Python application** simulating a real banking system. Users can create accounts, deposit and withdraw money, check balances, and view transaction history. The project demonstrates **Object-Oriented Programming (OOP)**, **file handling**, and modular programming in Python.

---

## Features

- **Create Account:** Unique account number, account holder name, and 4-digit PIN.
- **Secure Login:** Account access protected by PIN.
- **Deposit Money:** Add funds to an account.
- **Withdraw Money:** Withdraw funds with sufficient balance check.
- **Check Balance:** Display current balance and account details.
- **Transaction History:** View a complete history of deposits and withdrawals.
- **Persistent Storage:** Accounts and transactions saved in text files (`accounts.txt` and `transactions.txt`).
- **Modular Design:** Separate files for bank logic (`bank.py`), utilities (`utils.py`), and program flow (`main.py`).

---

## Project Structure

```
BankManagementSystem/
│── main.py # Main menu & user interface
│── bank.py # BankAccount class & methods
│── utils.py # File handling, authentication, and transaction logging
│── accounts.txt # Stores account information
│── transactions.txt # Stores transaction history
│── README.md # Project description
```

## How to Run

1. **Clone the repository**:

```bash
git clone https://github.com/YashHaval/BankManagementSystem.git
cd BankManagementSystem

2. **Run the program**:
python main.py

3. **Follow console menus**:

* Create a new account

* Login with account number & PIN

* Deposit/Withdraw money

* Check balance

* View transaction history

* Logout

Sample Accounts File (accounts.txt)

1234,John,1234,5000.0
5678,Jane,5678,10000.0

Sample Transactions File (transactions.txt)

1234,Deposit,2000.0
1234,Withdraw,500.0
5678,Deposit,1000.0

## Skills Demonstrated
Python Programming

Object-Oriented Programming (OOP)

File Handling & Data Persistence

Authentication & Security

Modular Coding

Basic Console-based User Interface

