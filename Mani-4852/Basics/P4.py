     # LIST[] - datatype


cities = ["chennai", "mumbai", "chennai" , "bangolore", "bangalore", "bangalore"]

print(cities,type(cities));


city = "madurai"

cities.append(city)

city = "trichy"

cities.insert(1,city)

other_cities = ["vellore","ranipet"]

cities.extend(other_cities)


print(cities)

for c in cities:
    print(c)

print("#"*80)


cities.sort(reverse=False)
#cities.reverse()

for c1 in cities:
    print(c1)

#finding the position vellore

print("Vellore is on",cities.index("vellore")," in the list")

cities.pop()
print(cities)
print(len(cities))
cities.remove("mumbai")
print(cities.count("pune"))
print(cities.clear())
print(cities)

