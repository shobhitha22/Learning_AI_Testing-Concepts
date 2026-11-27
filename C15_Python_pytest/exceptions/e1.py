print(10/0)
# ZeroDivisionError

print( 1 + "1")
# TypeError: unsupported operand type(s) for +: 'int' and 'str'

print(int("a"))
# ValueError: invalid literal for int() with base 10: 'a'

my_list = [1, 2, 3]
print(my_list[4])
# IndexError: list index out of range

while True print("Hello World!")
#SyntaxError: invalid syntax

a = int(input("Enter num 1"))
b = int(input("Enter num 2"))
c = a/b
print(c)
# ZeroDivisionError: division by zero


a = int(input("Enter num 1"))
b = int(input("Enter num 2"))
try:
    c = a/b
    print(c)
except ZeroDivisionError:
    print("Error due to ZDE")



try:
    a = int(input("Enter num 1"))
    b = int(input("Enter num 2"))
    c = a/b
    print(c)
except (ZeroDivisionError, ValueError, TypeError, NameError):
    print("Error due to ZDE or Value")


try:
    a = int(input("Enter num 1"))
    b = int(input("Enter num 2"))
    c = a / b
    print(c)
except ValueError:
    print("Value Error")
except ZeroDivisionError:
    print("Div Error")


try:
    a = int(input("Enter num 1"))
    b = int(input("Enter num 2"))
    c = a / b
    print(c)
except ValueError:
    print("Value Error")
except ZeroDivisionError:
    print("Div Error")
finally:
    print("I will always execute!")