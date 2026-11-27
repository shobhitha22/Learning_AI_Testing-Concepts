mydict={"name":"shobhitha","age":22,"city":"bangalore"}

print(mydict)
print(mydict["name"])
print(mydict["age"])
print(mydict["city"])   

mydict["role"]="AI Engineer"
print(mydict)

mydict["age"]="32"
print(mydict)

for key, value in mydict.items():
    print(key, value, end="\n")

print("stn" in mydict)


mydict2={"name":"shobhitha1","age":22_1,"city":"bangalore1"}
print(mydict2)

combined_dict=[mydict, mydict2]    
print(combined_dict,"combined1")  

combined_dict2={**mydict, **mydict2}
print(combined_dict2)

keys= ["name", "age", "city"]
values= ["shobhitha", 22, "bangalore"]

dict_from_lists= dict(zip(keys, values))
print(dict_from_lists)