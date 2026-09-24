# Write a python program to display the ATM Transaction.
def check_balance(balance: float) -> None:
    print(f"Available Balance : Rs. {balance:.2f}")

def deposit(balance: float, amount: float) -> float:
    balance += amount
    print(f"Rs. {amount:.2f} deposited successfully")
    print(f"Available Balance : Rs. {balance:.2f}")
    return balance

def withdraw(balance: float, amount: float) -> float:
    if amount > balance:
        print("Insufficient balance")
    else:
        balance -= amount
        print(f"Rs. {amount:.2f} withdrawn successfully")
        print(f"Available Balance : Rs. {balance:.2f}")
    return balance

def main() -> None:
    balance = 10000.00
    pin     = 1234
    entered_pin = int(input("Enter your PIN : "))
    if entered_pin != pin:
        print("Invalid PIN. Access denied.")
        return
    print("Welcome to the ATM")
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = int(input("Enter your choice : "))
        if choice == 1:
            check_balance(balance)
        elif choice == 2:
            amount  = float(input("Enter deposit amount : "))
            balance = deposit(balance, amount)
        elif choice == 3:
            amount  = float(input("Enter withdrawal amount : "))
            balance = withdraw(balance, amount)
        elif choice == 4:
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
