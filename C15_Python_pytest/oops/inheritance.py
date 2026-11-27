# class Basetest:
#     driver = "chrome"
#     __driver2= None

#     def setup(self):
#         print("setup method is called")

# #Single Inheritance
# class Logintest(Basetest):
#     def run(self):
#         self.setup()
#         print("login test is called")
        

# t= Logintest()
# t.run()

#multiple inheritance
class APIBase:
    def method1(self):
        print("API method is called")

class UIBase:
    def method2(self):  
        print("UI method is called")

class Test(APIBase, UIBase):    
    def method3(self):
        self.method1()
        self.method2()
        print("Test method is called")


t= Test()
t.method3()