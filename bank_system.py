class acc_info:
    def __init__(self, account_number, balance, account_type):
        self.account_number = account_number
        self.balance        = balance
        self.account_type   = account_type
        

class customer:
    def __init__(self, name, acc_no, acc_bal, acc_type):
        self.name = name
        self.cust_account = [acc_info(acc_no, acc_bal, acc_type)]

        print(f"You just created a {self.cust_account.account_type} type of account.")


customer1 = customer("Andrian", "696969", "300", "Savings")