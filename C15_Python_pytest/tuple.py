tuple1=(3, 8, "hello")
print(tuple1)
print(tuple1[1])
print(tuple1[2])


tupletolist=list(tuple1)
print(tupletolist)

print(len(tuple1))
print(len(tupletolist))

print( 9 in tuple1)

for t in tuple1:
    print(t, end="\n")