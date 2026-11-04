C='r'
c1="R"
print(C)
print(c1)
dir=r'C://text\n.txt'
print(dir)

score = int(input("enter score: "))
if (score<60):
    print( "grade F")
elif(score>=60 and score<=69):
    print("grade D")
elif(score>=70 and score<=79):
    print("grade C")
elif(score>=80 and score<=89):
    print("grade B")
elif(score>=90 and score<=100):
    print("grade A")


n = int(input("Enter a number: "))
if  n%3==0 and n%5==0:
    print("FizzBuzz")
elif(n%3==0):
    print("Fizz")
elif(n%5==0):
    print("Buzz")