count=0
while(count<5):
    print(count)
    count+=1
    count=count+1
print("Good bye!", end="\n\n\n")

for i in range(0, 7):
    if i==5:
        print("Five")
    else :
        print(i, end="\n")

for i in range(1, 6):
    if i == 3:
        break
    print(i, end="\n\n\n")


for i in range(1, 6):
    if i == 3:
        continue
    else:
        print(i, end="\n\n\n")

for i in range(1, 3):
    for j in range(1, 4):
        print(i, j)

for number in [2, 4,9, 5]:
    if number==5:
        print("Five")
    else:
        #print("not found")
        pass

for i in range(101):  # 0 to 100
    if i % 2 == 0:
        print(i)
