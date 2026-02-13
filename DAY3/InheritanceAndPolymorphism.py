class Payment:
    def pay(Self,amount):
        print("Paying",amount,"Using Payment method")
class GooglePay(Payment):
    def pay(self,amount):
        print("Paying",amount,"Using Goggle Pay")
class Card(Payment):
    def pay(self,amount):
        print("Paying",amount,"Using Card")
class Cash(Payment):
    def pay(self,amount):
        print("Paying",amount,"Using Cash")
def makepayment(payment_method,amount):
    payment_method.pay(amount)

amount=int(input("Enter the amount to pay: "))
print("Select Payment Method:")
print("1. Google Pay")
print("2. Card")
print("3. Cash")
choice=int(input("Enter your choice (1-3): "))
if choice==1:
    payment_method=GooglePay()
elif choice==2:
    payment_method=Card()
elif choice==3:
    payment_method=Cash()
else:
    print("Invalid choice")
    exit()
makepayment(payment_method,amount)
