class clac:
    def add(self, a, b):
        print("This is method overloading")
    def add(self, a, b, c=30):
        print("This is method overloading with three parameters")
       

c=clac()
c.add(10, 20)
