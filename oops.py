class Account:
    def __init__(self,acct,blance):
        self.acct=acct
        self.blance=blance

    def debit(self,amount):
        self.blance-=amount
        print("ruppes",amount,"debit")
        print("total balance=",self.get_blance())

    def cradit(self,amount):
        self.blance+=amount
        print("ruppes",amount,"cradit")
        print("total balance=",self.get_blance())

    def get_blance(self):
        return self.blance 
     
a1=Account(2008,10000)
a1.debit(500)
a1.cradit(600)





