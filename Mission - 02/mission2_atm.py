account_balance = 25000
pin = 1234
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    p = int(input("Enter your PIN: "))

    if p == pin:
        print("PIN accepted. You can proceed with your transaction.")
        break

    else:
        attempts += 1
        remaining_attempts = max_attempts - attempts

        if remaining_attempts > 0:
            print(f"Incorrect PIN. You have {remaining_attempts} attempts left.")

        else:
            print("Incorrect PIN! You have exceeded the maximum number of attempts. Your account is now locked.")

if attempts < max_attempts:

    while True:
        print(f"\nYour current balance: Tk {account_balance}")
        withdrawal_amount = int(input("Enter the amount you want to withdraw:"))

        if withdrawal_amount % 500 != 0:
            print("Please enter an amount in multiples of 500.")

        elif withdrawal_amount > 20000:
            print("You cannot withdraw more than Tk 20,000 in a single transaction.")

        elif withdrawal_amount > account_balance:
            print("Insufficient balance! Please enter a valid amount.")

        elif withdrawal_amount <= 0:
            print("Transaction cancelled!")
            break

        else:
            note_1000 = withdrawal_amount // 1000
            remaining_amount = withdrawal_amount % 1000

            note_500 = remaining_amount // 500

            account_balance -= withdrawal_amount

            print(f"Transaction successful! You have withdrawn Tk {withdrawal_amount}.")
            print(f"1000 Tk notes: {note_1000}, 500 Tk notes: {note_500}")
            print(f"Your remaining balance is Tk {account_balance}.")

        again = input("Do you want to perform another transaction? (yes/no): ").lower()

        if again != 'yes':
            print("Thank you for using our ATM service. Goodbye!")
            break