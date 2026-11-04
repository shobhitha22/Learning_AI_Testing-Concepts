import sys, math
num = int(sys.stdin.readline())
# Write your solution here
if num==0 or num ==1:
    print("NO")
elif num>1:
    for i in range(2, num):
        if(num % i )== 0 :
            print("NO")
            break
else:
    print("YES")
