#abstraction means hiding another class(hide the details show what is required)
#where as in encapsulation you hide variables and methof=ds inside a class

from abc import ABC, abstractmethod

class Animal(ABC):

    def __init__(self, name):
        self.name=name
    
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks")

dog= Dog("Tommy")   
dog.sound()
