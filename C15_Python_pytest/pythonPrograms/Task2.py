num1=int(input("Enter the first number: "))

num2=int(input("Enter the second number: "))

q=num1/num2

r= num1-(num2*q)

print("The quotient of two numbers is: ",q)

print("The remainder of two numbers is: ",r)

quotient= num1//num2

remainder= num1%num2

print("The quotient of two numbers is: ",quotient)

print("The remainder of two numbers is: ",remainder)

quo, rem = divmod(num1,num2)

print("The quot of two numbers is: ",quo)
print("The rema of two numbers is: ",rem)

result=divmod(num1,num2)
print ("test :", result)
