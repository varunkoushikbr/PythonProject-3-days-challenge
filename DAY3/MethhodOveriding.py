class parent:
    def show(self):
        print("Parent Method")
class Child(parent):
    def show(self):
        print("Child Method")
obj=Child()
obj.show()