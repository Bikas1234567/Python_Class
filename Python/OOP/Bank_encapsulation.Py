class BankAccount :

    

    def __init__(self,name,initial_balance):

        

        self.name = name

        self.__initial_balance = initial_balance

        

    

    def deposit(self,amount):

        

        self.__initial_balance = self.__initial_balance + amount

        print(f"{amount} is deposited sucessfully.")

        

        

    def withdraw(self,amount):

        

        self.__initial_balance = self.__initial_balance - amount

        print(f"{amount} is withdrawn sucessfully.")

        

        

    def show_balance(self):

        print(f"Your total amount is {self.__initial_balance}")

    

acc1 = BankAccount("Ram Sharma",20000)

while True:

    

    print("Your available options:")

    print("1. Deposit Amount")

    print("2. Withdraw Amount")

    print("3. Show Total Amount")

    print("4. Exit")

    choice = int(input("Enter your choice:"))

    

    if choice == 1:

        amount = int(input("Enter amount to deposit:"))

        acc1.deposit(amount)

        

    elif choice == 2:

        amount = int(input("Enter amount to withdraw:"))

        acc1.withdraw(amount)

        

    elif choice ==3:

        acc1.show_balance()

        

    elif choice == 4:

        print("Exiting...")

        break

    

    else:

        print("Invalid Choice.")