
          #DICTIONARY


profile = {"name":"mani","age":22,"gender":"Male","ismarreid":False}

#print (profile,type(profile))

#print("Profile details ",profile["name"],"and",profile["age"])


print(profile.keys())
print(profile.values())


for k in profile.keys():
    print(k)
    
for v in profile.values():
    print(v)

for (k,v) in profile.items():
    print(k,"is",v)

profile["city"] ="pune"

print(profile)

profile["age"] = 23

print(profile)

print(profile.get("name"))

profile.pop("age")

print(profile)

profile.popitem()

print(profile)

