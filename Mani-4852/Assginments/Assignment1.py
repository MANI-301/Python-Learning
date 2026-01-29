'''
# 1. Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5,
# between 2000 and 3200 (both included).

num1 = 2000
num2 =3201

for num1 in range(num1,num2):
    if(num1%7==0 and num1%5!=0):
        print(num1)


# 2. Write a program which can compute the factorial of a given number

fact = int(input("enter a num:"))
i = 1
for i in range(i,fact,1):
    fact = i*fact

   
print(fact)



# 3.Reverse the given digit for eg:input - 14339 outpu - 93341

num = 14339
rev = 0
while(num>0):
    last = num%10
    rev = rev*10+last
    num//=10


print(rev)     

'''

# 4.For a given string find out the number of vowels and number of consonant
# "This is a python programming language it is highlevel"

word = "This is a python programming language it is highlevel"
word = word.upper()
word1 = list(word)

vowel = 0
consonant = 0

for i in word1:
    if i.isalpha:
        if(i=='A' or i=='E' or i=='I' or i=='O' or i== 'U'):
            vowel+=1
        else:
            consonant+=1

 
print("vowel:",vowel,"consonant:",consonant)


'''
# Another Method

vowels = "AEIOUaeiou"
vc =0
cc=0
for ch in word:
    if ch.isalpha():
        if ch in vowels:
            vc+=1
        else:
            cc+=1
print("vowels:",vc,"consonant:",cc)
        
'''

# For a given string count each number of vowels and print it
# "This is a python programming language it is highlevel"
# for eg: print output as  
# a : count of a in string
# e : count of e in string

letters = "This is a python programming language it is highlevel"

var = {'a':0,'e':0,'i':0,'o':0,'u':0}

for c in letters:
    if c in var:
        var[c]+=1

for c1 in var:
    print(c1," ",var[c1])
            

            
