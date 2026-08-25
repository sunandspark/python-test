from database import db
def gen_acc():
    if len(db) == 0:
        return 1001
    return max(db.keys())+1