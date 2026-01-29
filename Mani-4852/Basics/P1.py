#Operators


num1 = 10
num2 = 20

#total = num1 + num2
#print (num1 , "+" ,num2, "=" ,total)

#Addtional operator
num3 = num1 + num2
print(num3)

#Subtraction operator
num4 = num1 - num2
print(num4)

#Multiplication operator
num5 = num1 + num2
print(num5)

#Division operator
num6 = num2 / num1
print(num6)

#Modules operator
num7 = num2 % num1
print(num7)

#Floor Division operator
num8 = num2 // num1
print(num8)

print( "orignal number", num1,num2)

temp = num1
num1 = num2
num2 = temp

print("swapped numbers method 1 = " ,num1 , num2)

num1 = num1+num2
num2 = num1 - num2
num1 = num1-num2

print("swapped numbers method 2 = " ,num1 , num2)

num1 , num2 = num2 ,num1

print("swapped numbers method 3 = " ,num1 , num2)

