str = "hello world"
a = "f1"
print(f"Original string {str} ")

print("2nd character" , str[1])
print("Entire String fropm 3rd position" , str[:3])
print("Entire string till position 6" , str[:6])
print("Entire string from position till position 7" , str[3:8])
print("Reverse String" ,str[::-1])
print("find world in string" ,str.find("World"))
print("Replace String with universe" ,str.replace("hello","new"))
print("#"*10)
print(str.split("o"))
print("no of o in str is" , str.count("o"))
print("Length of the String" ,len(str))
print("String in various cases",str.upper(),str.lower(),str.capitalize(),str.title)
