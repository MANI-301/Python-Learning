
"Leap Year program"

'''

year = 2003


#Nested if else

if(year%400==0):
    print(year, "is leap year")
else:
    if(year%100==0):
        if(year%4==0):
            print(year, "is leap year")
        else:
            print(year, "is not leap year")
    else:
        print(year, "is  not a leap year")

#elif
if(year%400==0):
    print(year, "is leap year")
elif(year%100==0 and year%4==0):
    print(year, "is leap year")

else:
    print(year, "is not leap year")
    
#Logical
if(year%400==0 or (year%100==0 and year%4==0)):
    print(year, "is leap year")
else:
    print(year, "is not leap year")

'''

start_y = int(input("Enter start year:"))
end_y = int(input("Enter End year :"))

print("List of leap year")

for year in range(start_y,end_y,10):
    if(year%400==0 or year%100==0 and year%4==0):
        print(year, "is leap year")
    else:
        print(year, "is not leap year")
