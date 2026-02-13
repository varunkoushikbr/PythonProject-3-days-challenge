class Parent:
    def __init__(self):
        print("Parent constructor")
class child:
    def __init__(self):
        super().__init__()
        print("hild Constructor")
obj=child()