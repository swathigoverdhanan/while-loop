# Simple Banking System

balance = 10000  # Initial balance
print("=== Welcome to Simple Banking System ===")
print("Options: deposit | withdraw | balance | quit")

while True:
    choice = input("\nEnter your choice: ").lower()

    # Deposit money
    if choice == "deposit":
        try:
            amount = float(input("Enter amount to deposit: ₹"))
            if amount <= 0:
                print("Amount must be positive.")
                continue
            balance += amount
            print(f"₹{amount} deposited successfully. Current Balance: ₹{balance}")
        except ValueError:
            print("Invalid amount! Please enter a number.")
            continue

    # Withdraw money
    elif choice == "withdraw":
        try:
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= 0:
                print("Amount must be positive.")
                continue
            elif amount > balance:
                print("Insufficient balance! Try a smaller amount.")
                pass  # No change to balance, but does nothing
            else:
                balance -= amount
                print(f"₹{amount} withdrawn successfully. Current Balance: ₹{balance}")
        except ValueError:
            print("Invalid amount! Please enter a number.")
            continue

    # Check balance
    elif choice == "balance":
        print(f"Your current balance is: ₹{balance}")

    # Exit the program
    elif choice == "quit":
        print("Exiting the Banking System...")
        break

    else:
        print("Invalid option! Please enter deposit, withdraw, balance, or quit.")

else:
    print("Thank you for using Simple Banking System!")
