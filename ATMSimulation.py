# ==============================
#       ATM SIMULATION
# ==============================

# Initial account details
correct_pin = "1234"
balance = 10000
account_holder = "Karmbir Kumar"

print("================================")
print("        WELCOME TO ATM")
print("================================")

# PIN verification
attempts = 3

while attempts > 0:

    pin = input("Enter your 4-digit PIN: ")

    if pin == correct_pin:
        print("\nLogin successful!")
        break
    else:
        attempts -= 1
        print("Wrong PIN!")

        if attempts > 0:
            print("Attempts remaining:", attempts)

else:
    print("\nYour card has been blocked.")
    print("Please contact your bank.")
    exit()


# ATM Menu
while True:

    print("\n================================")
    print("           ATM MENU")
    print("================================")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Change PIN")
    print("6. Account Details")
    print("7. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    # ------------------------------
    # 1. CHECK BALANCE
    # ------------------------------
    if choice == "1":

        print("\nYour current balance is: ₹", balance)


    # ------------------------------
    # 2. DEPOSIT MONEY
    # ------------------------------
    elif choice == "2":

        amount = float(input("Enter amount to deposit: ₹"))

        if amount <= 0:
            print("Invalid amount!")

        else:
            balance += amount

            print("\nDeposit successful!")
            print("Deposited amount: ₹", amount)
            print("New balance: ₹", balance)


    # ------------------------------
    # 3. WITHDRAW MONEY
    # ------------------------------
    elif choice == "3":

        amount = float(input("Enter amount to withdraw: ₹"))

        if amount <= 0:
            print("Invalid amount!")

        elif amount > balance:
            print("Insufficient balance!")

        else:
            balance -= amount

            print("\nPlease collect your cash.")
            print("Withdrawn amount: ₹", amount)
            print("Remaining balance: ₹", balance)


    # ------------------------------
    # 4. TRANSFER MONEY
    # ------------------------------
    elif choice == "4":

        account_number = input("Enter receiver account number: ")

        amount = float(input("Enter amount to transfer: ₹"))

        if amount <= 0:
            print("Invalid amount!")

        elif amount > balance:
            print("Insufficient balance!")

        else:
            balance -= amount

            print("\nTransfer successful!")
            print("Receiver account:", account_number)
            print("Transferred amount: ₹", amount)
            print("Remaining balance: ₹", balance)


    # ------------------------------
    # 5. CHANGE PIN
    # ------------------------------
    elif choice == "5":

        old_pin = input("Enter your current PIN: ")

        if old_pin == correct_pin:

            new_pin = input("Enter new 4-digit PIN: ")

            if len(new_pin) == 4 and new_pin.isdigit():

                confirm_pin = input("Confirm new PIN: ")

                if new_pin == confirm_pin:

                    correct_pin = new_pin

                    print("\nPIN changed successfully!")

                else:
                    print("PINs do not match!")

            else:
                print("PIN must contain exactly 4 digits!")

        else:
            print("Incorrect current PIN!")


    # ------------------------------
    # 6. ACCOUNT DETAILS
    # ------------------------------
    elif choice == "6":

        print("\n================================")
        print("       ACCOUNT DETAILS")
        print("================================")
        print("Account Holder:", account_holder)
        print("Account Number: XXXX1234")
        print("Balance: ₹", balance)


    # ------------------------------
    # 7. EXIT
    # ------------------------------
    elif choice == "7":

        print("\n================================")
        print("Thank you for using our ATM!")
        print("Please collect your card.")
        print("================================")

        break


    # ------------------------------
    # INVALID CHOICE
    # ------------------------------
    else:

        print("\nInvalid choice!")
        print("Please select an option from 1 to 7.")