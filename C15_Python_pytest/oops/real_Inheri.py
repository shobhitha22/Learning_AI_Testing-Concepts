class Basetest:
    def __init__(self, browser):
        self.browser = browser
        print("This is a test method of base class")
    
    def setup(self):
        print( "launching browser: ", self.browser)

class Logintest(Basetest):
    def run_test(self):
        self.setup()
        print("login test is called")

class signupTest(Basetest):
    def run_test(self):
        self.setup()
        print("signup test is called")

t= Logintest("chrome")
t.run_test()

s= signupTest("firefox")
s.run_test()
