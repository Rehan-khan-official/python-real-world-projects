initial_balance = 5000

while True:
    print("\n Welcome to the ATM")
    print("1. Check Balance")
    print("2. Withdraw Money")  
    print("3. Deposit Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        print("Your current balance is:", initial_balance)

    elif choice == '2':
        withdrawal_amount = float(input("Enter the amount to withdraw: "))
        if withdrawal_amount <= initial_balance:
            initial_balance -= withdrawal_amount
            print("Withdrawal successful. New balance is:", initial_balance)
        else:
            print("Insufficient funds.")

    elif choice == '3':
        deposit_amount = float(input("Enter the amount to deposit: "))
        initial_balance += deposit_amount
        print("Deposit successful. New balance is:", initial_balance)

    elif choice == '4':
        print("Thank you for using the ATM.")
        break

    else:
        print("Invalid choice. Please try again.")  


