from database import db

def cash_deposit(acc_num: int, amount: int)->str:
     if acc_num in db.keys() and amount>0:
               db[acc_num]["balance"]+=amount
               return f"Amount {amount} has been added into the account {acc_num}"
     return "Account not found or amount less than 0"