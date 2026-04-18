class BankAccount:
    def __init__(self,name,mobile,initial_depo,pin):
        self.name=name
        self.mobile=mobile
        self.initial_depo=initial_depo
        self.acc_balance      = initial_depo
        self.pin=pin
        BankAccount.acc_num   = BankAccount.acc_num+1
        BankAccount.no_of_cust= BankAccount.no_of_cust+1
    def basic_details(self):
        print(f"user:{self.name}\t Account No:{self.cust_acc_num}\t Balance:{self.acc_balance}")
    
    def deposit(self,amount):
        if amount > 0:
            self.acc_balance =self.acc_balance+amount
            print(f"Transaction completed .. Current Balance:{self.acc_balance}")
        else:
            print("Invalid amount transaction aborted")
    def withdrawl(self,amount):
        if amount<=self.acc_balance and amount >0:
            self.acc_balance=self.acc_balance-amount
            print(f'Transaction completed ..Current acount balance:{self.acc_balance}')
        else:
            print("Invalid amount Transaction aborted")
class BankSystem:
    def __init__(self):
        self.customers={}
    def create_account(self):
        name = input("Enter name: ")
        mobile = int(input("Enter mobile: "))
        acc_balance= int(input("Enter deposit: "))
        pin = int(input("Set pin: "))

        account = BankAccount(name, mobile, acc_balance, pin)
        self.customers[mobile] = account

        print("Account created successfully")
    def login(self):
        mobile = int(input("Enter mobile: "))
        pin = int(input("Enter pin: "))

        if mobile in self.customers and self.customers[mobile].pin == pin:
            print("Login success")
            return self.customers[mobile]
        else:
            print("Invalid login")
            return None



def main():

    print("Welcome to Corporate bank")
    bank=BankSystem()
    while True:
        user_input1=input('''
          Press 1 for creating new customer
          Press 2 for logging in as an existing customer
          Press 3 for displaying number of customers
          Press 4 for exist \n''')
        if user_input1=='1':
            print('Create new user')
            bank.create_account()
        elif user_input1=='2':
            print('Login to your account')
            bank.login()
        elif user_input1=='3':
            print('display number of customers')
            
        elif user_input1=='4':
            print('exit')
            break
        else:
            print('Invalid input try again')

    
    customer_name=input("Enter customer name:")

main()

