import json
import os

FILE_NAME = "bank_data.json"

# Load data from file
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

# Save data to file
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

accounts = load_data()

# Create new account
def create_account():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter Name: ")
    balance = float(input("Enter Initial Balance: "))

    accounts[acc_no] = {
        "name": name,
        "balance": balance,
        "history": [f"Account created with ₹{balance}"]
    }

    save_data(accounts)
    print("Account created successfully!")

# Deposit money
def deposit():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        amount = float(input("Enter Amount to Deposit: "))
        accounts[acc_no]["balance"] += amount
        accounts[acc_no]["history"].append(f"Deposited ₹{amount}")
        save_data(accounts)
        print("Deposit successful!")
    else:
        print("Account not found!")

# Withdraw money
def withdraw():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        amount = float(input("Enter Amount to Withdraw: "))
        if amount > accounts[acc_no]["balance"]:
            print("Insufficient balance!")
        else:
            accounts[acc_no]["balance"] -= amount
            accounts[acc_no]["history"].append(f"Withdrew ₹{amount}")
            save_data(accounts)
            print("Withdrawal successful!")
    else:
        print("Account not found!")

# Check balance
def check_balance():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print("Balance:", accounts[acc_no]["balance"])
    else:
        print("Account not found!")

# View all accounts
def view_accounts():
    if not accounts:
        print("No accounts available.")
        return
    for acc_no, details in accounts.items():
        print(f"Account No: {acc_no}, Name: {details['name']}, Balance: ₹{details['balance']}")

# Search account
def search_account():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print(accounts[acc_no])
    else:
        print("Account not found!")

# Transaction history
def transaction_history():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print("Transaction History:")
        for record in accounts[acc_no]["history"]:
            print("-", record)
    else:
        print("Account not found!")

# Main menu
def menu():
    while True:
        print("\n--- Bank Management System ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. View All Accounts")
        print("6. Search Account")
        print("7. Transaction History")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            view_accounts()
        elif choice == "6":
            search_account()
        elif choice == "7":
            transaction_history()
        elif choice == "8":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

# Run program
menu()