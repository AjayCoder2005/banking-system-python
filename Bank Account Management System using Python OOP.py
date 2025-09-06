class Account:
    def __init__(self, account_number, name, balance=0):   # FIXED: __init__
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully. New Balance: ₹{self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully. Remaining Balance: ₹{self.balance}")

    def check_balance(self):
        print(f"Account {self.account_number} | {self.name} | Balance: ₹{self.balance}")
        return self.balance


class Bank:
    def __init__(self):   # FIXED: __init__
        self.accounts = {}

    def create_account(self, account_number, name, initial_deposit=0):
        if account_number in self.accounts:
            print("Account already exists!")
        else:
            self.accounts[account_number] = Account(account_number, name, initial_deposit)
            print(f"Account created successfully for {name} with A/C No: {account_number}")

    def transfer(self, from_acc, to_acc, amount):
        if from_acc not in self.accounts:
            print("Sender account not found!")
            return
        if to_acc not in self.accounts:
            print("Receiver account not found!")
            return
        if amount <= 0:
            print("Transfer amount must be positive.")
            return
        if self.accounts[from_acc].balance < amount:
            print("Insufficient balance in sender’s account.")
            return

        # Perform transfer
        self.accounts[from_acc].withdraw(amount)
        self.accounts[to_acc].deposit(amount)
        print(f"₹{amount} transferred from A/C {from_acc} to A/C {to_acc}")


# Example Usage
if __name__ == "__main__":   # FIXED: __name__, __main__
    bank = Bank()

    # Create accounts
    bank.create_account(101, "Ajay", 1000)
    bank.create_account(102, "Ravi", 500)

    # Transactions
    bank.accounts[101].deposit(200)
    bank.accounts[101].withdraw(300)
    bank.accounts[101].check_balance()

    # Transfer money
    bank.transfer(101, 102, 400)

    # Final balances
    bank.accounts[101].check_balance()
    bank.accounts[102].check_balance()
