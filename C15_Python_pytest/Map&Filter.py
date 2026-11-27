numbers= [1, 2, 3, 4, 5 ]

def square(num):
    return num**2


for num in numbers:
    print(square(num), end="\n")

#Map:
all_squares= list(map(square, numbers))
print(all_squares, end="\n")    


values = ["10", "20", "30"]
numbers = list(map(int, values))
print(numbers)  # [10, 20, 30]



#filter:
nums= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list(filter(lambda x: x%2==0, nums)), end="\n")  # [2, 4, 6, 8, 10]