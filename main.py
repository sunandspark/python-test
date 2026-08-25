from database import db
from account import gen_acc
from deposit import cash_deposit
from user import create_user

         
print(create_user("test1"))
print(db.keys())
print(create_user("test2"))
print(cash_deposit(1002,1000))
print(db)