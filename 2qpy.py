class BackAccount:
     def __init__(self,account_number,balance=0):
         self.account=account_number
         self.balance=balance
#method for deposite amount
     def deposite(self,amount):
         self.balance+=amount
         print(f' your account number {self.account}. deposite amount { amount}. new balance {self.balance}')
     def withdraw(self,amount):
         if  amount<=0:
             print("invalid amount....")


         elif self.balance>amount :
             self.balance -= amount

             print(f' your account number {self.account}. withdraw amount {amount}. new balance {self.balance}')

         else:
             print("insufficient balance......!")
# transfer to other accoutnt
     def other_account(self,other_acc,amount):
        if amount<0:
            print('invalid amount.....')
        elif  self.balance<amount:
            print("insufficent balance")
        else:
            self.balance-=amount
            other_acc.balance += amount
            print(f'from acc {self.account} Transfer the {amount}  to account {other_acc.account} and balance amount'
                  f'{other_acc.balance}')


obj1=BackAccount(3232,500)
obj2=BackAccount(322,600)
obj1.deposite(1000)
obj1.withdraw(100)
obj1.other_account(obj2,100)


