a=10
b=2
print(a%b)
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)


print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b, end ="\n\n\n");

print(a>0 and b>0)
print(a>0 or b>0)
print(not(a>0))

print("a is greater" if a>b else "b is greater", end="\n\n\n")

c='true'
d= "false"
print(c and d)
print(c or d)
print(not c)
print(c, d, end="\n\n\n")

e=5
e+=5
print(e)
e-=1
print(e)
e*=2
print(e)
e/=2
print(e)

#memberships:
res="a" in "apple"
print(res)
res1=  'b' in 'apple'
print(res1)
res2=  'b' not in 'apple'
print(res2)


import math

print(math.sqrt(16))
print(math.pow(2,3))
print(math.pi)
print(math.cos(90))
print(math.sin(90))
print(math.tan(90), end="\n\n\n")

#conditions
age=int(input("Enter your age: "))
if age>=18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote") 


num=int(input("Enter a number: ").strip())
if num>=0:   
    print("The number is positive")
    if num%2==0:
        print("The number is even") 
    else:
        print("The number is odd")
else:
    print("The number is negative")


num1=5
num2=6
num3=9
max = max(num1, num2, num3)
min = min(num1, num2, num3)
print ( "maximum amoung 3 is :", max)

print("minimum among 3 is :", min)

if(num1>=num2 and num1>=num3):
    print("num1 is the maximum number")
elif(num2>=num1 and num2>=num3):
        print("num2 is the maximum number")
else:
    print("num3 is the maximum number")     
