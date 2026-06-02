"""print("vasu rai","vasu")
a=5000
print(a==4000)
b=20
print(a>10)
c=400
print(a>=400)
d=500
print(d!=500)
x=int(input("enter a number........"))
if x%2==0:
    print("even number ")
else:
    print("odd number ")"""

"""a=int(input("enter any number "))
b=1
while b<=10:
    print(a*b)
    b=b+1"""




"""a=[1,4,9,16,25,36,49,64,81,100]
x=int(input("enter any number"))
index=0
while index<=9:
    if a[index]==x:
        print("found")
    else:
        print("not found")
    index=index+1"""



"""a=[1,4,9,16,25,36,49,64,81,100]
x=int(input("enter nay unumber"))
index=0
for b in a:
    if b==x:
        print("FOUND",index)
    else:
        print("not found")
    index=index+1"""


#sum the first a number by for loop

"""a=int(input("enter the number"))
sum=0
for i in range(a+1):
    sum=sum+i
print(sum)"""


#WAP for finding the sum of first n number by while loop
"""a=int(input("enter the number"))
sum=0
i=0
while i<=a:
    sum=sum+i
    i=i+1
print(sum)"""

"""a=int(input("number"))
b=1
while a>1:
    b=b*a
    a=a-1
print(b)"""


"""a=int(input("enter number"))
b=1
for i in range(1,a+1):
    b=b*i
print(b)"""


"""input_val=input("enter value").lower()
vowel=""
if "a" in input_val:
    vowel=vowel+"a"
if "e" in input_val:
    vowel=vowel+"e"
if "i" in input_val:
    vowel=vowel+"i"
if "o" in input_val:
    vowel=vowel+"o"
if "u" in input_val:
    vowel=vowel+"u"
print(vowel)"""

#WAP for finding the sum of first n number by recursion
"""def sum(a):
    b=0
    for i in range (a+1):
        b=b+i
    print(b)
sum(5)"""
def sum(a):
    if a==0:
        return 0
    return sum(a-1)+a
print(sum(5))
        
    
    
    







    
        
    
        
    
    
    
    
      

      