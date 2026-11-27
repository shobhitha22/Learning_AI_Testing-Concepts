set1 = {1, 2, 3, 4, 5, 4}
print(set1)

for i in set1:
    print(i, end="\n")

set1.add(6)
print(set1)

set1.remove(3)
print(set1)

a= {1, 2, 3, 4}
b= {3, 4, 5, 6} 
print(a.union(b))
print("")
print(a.intersection(b) , "intersection")    
print(a.difference(b))
print(a.symmetric_difference(b))
print(a.issubset(b))
print(a.issuperset(b))
print(a.isdisjoint(b))
print(a.pop())
print(a)
print(a | b)


myset= [1, 2, 3, 4, 5]
fset= frozenset(myset)
#fset.add(6)  # This will raise an AttributeError since frozensets are immutable
print(fset)