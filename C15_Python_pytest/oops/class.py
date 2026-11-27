class person:
    #Attributes
    name = None
    id= None


    # Behaviours - means methods
    def sleep(self):
        print("person is sleeping")

    def methodinsideclass(self):
        print("method inside class")

def func_outside_class():
    print("function outside class")


testclass= person() # creation of object of class , person() is object, not the test class  it is reference variable of class person, testclass is reference variable of class person
testclass.methodinsideclass()

