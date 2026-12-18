# Name: Chandramani Patel
# ERP: RU-25-10426
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number  # protected by convention
        self.owner = owner
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(number):
        return number.isdigit() and len(number) >= 4

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful.")
        else:
            print("Amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful.")
        else:
            print("Transfer failed.")

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

accounts = {}

while True:
    print("\\n1.Create account  2.Deposit  3.Withdraw")
    print("4.Transfer  5.Check balance  6.History")
    print("7.Update interest rate  8.Total accounts  0.Exit")
    choice = input("Enter choice: ")

    if choice == "0":
        break
    elif choice == "1":
        number = input("Enter account number (digits, minimum 4): ")
        if BankAccount.validate_account(number) and number not in accounts:
            owner = input("Enter account holder name: ")
            balance = float(input("Enter opening balance: "))
            accounts[number] = BankAccount(number, owner, balance)
            print("Account created.")
        else:
            print("Invalid or duplicate account number.")
    elif choice in ["2", "3", "5", "6"]:
        number = input("Enter account number: ")
        if number not in accounts:
            print("Account not found.")
            continue
        account = accounts[number]
        if choice == "2":
            account.deposit(float(input("Enter amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Enter amount: ")))
        elif choice == "5":
            print("Balance:", account.get_balance())
        else:
            print("Transaction history:", account.history)
    elif choice == "4":
        sender = input("Sender account: ")
        receiver = input("Receiver account: ")
        if sender in accounts and receiver in accounts:
            amount = float(input("Enter amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account not found.")
    elif choice == "7":
        rate = float(input("Enter new interest rate (e.g. 0.05): "))
        BankAccount.update_interest_rate(rate)
        print("Interest rate updated:", BankAccount.interest_rate)
    elif choice == "8":
        print("Total accounts:", BankAccount.total_accounts)
    else:
        print("Invalid choice")
