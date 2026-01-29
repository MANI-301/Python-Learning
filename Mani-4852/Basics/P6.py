# SET


temp_mon = {99.5,100,101,99.4,109.5}
temp_tue = {99.5,100,101,99.4,105}

print(temp_mon.union(temp_tue))
print(temp_mon.intersection(temp_tue))
print(temp_mon - temp_tue)
print(temp_tue - temp_mon)

temp_mon.add(107)

print(temp_mon)
