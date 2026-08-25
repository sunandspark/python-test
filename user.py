from database import db
from account import gen_acc
def create_user(name):
        acc_num = gen_acc()  
        db[acc_num] = {"username":name, "balance":0}
        return db