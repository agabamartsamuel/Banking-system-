class Bank_Account:
    def __init__(self):
        self.balance = 0
        print("Welcome to the machine")
# create the deposit function
    def deposit(self):
        amount=int(input("Enter amount to be deposited:"))
        self.balance+=amount 
        print("\n Amount deposited:",amount)
# create the withdraw function
    def withdraw(self):
        amount=int(input("Enter amount to be withdrawn:"))
        if self.balance>=amount:
            self.balance-=amount
            print("\n You withdrew:",amount)
        else:
            print("\n Insufficient balance")
# now we create the display function 
    def display(self):
        print("\n Net Available Balance =",self.balance)



# Create an object
account = Bank_Account()

# Menu-driven system
while True:
    print("\n===== BANKING MENU =====")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        account.deposit()

    elif choice == 2:
        account.withdraw()

    elif choice == 3:
        account.display()

    elif choice == 4:
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid choice! Please try again.")