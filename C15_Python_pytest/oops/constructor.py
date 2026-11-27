#constructor
class mobilephone:
    brand = None
    model = None

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model   
        print("constructor is called")   
    def display(self):
        print("display method is called")

realme = mobilephone("Apple", "Iphone 14") # constructor is called automatically when object is created
realme.display() # display method is called

class calc:
    a= None
    b= None

    def __init__(self):
        print("constructor is called")
          
    def add(self, a, b):
        return a+b
        

a = float(input("Enter first number: "))

b = float(input("Enter second number: "))

object_ref = calc() # constructor is called automatically when object is created
sum = object_ref.add(a, b)
print("Sum of two numbers is: ", sum)


#class3
class Baby:
    name= None


    def __init__(self, name):
        self.name = name
        print("name is: ", self.name)
    
    def cry(self):
        print(self.name, "is crying")

bobby=Baby("Bobby")
bobby.cry()


#Instance variable and class variable
g= 20 # global variable

class Test:
    i = 10 # instance variable

    def print_in(self):
        l = 30 # local variable
        print("local variable is: ", l)

    def display(self):
        print("instance variable is: ", self.i)
        print("global variable is: ", g)

variable = Test()
variable.display()
variable.print_in()
