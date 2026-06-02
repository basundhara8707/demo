#x=frozenset([1,2,3,4])#immutable


import calendar


print(calendar.prcal(2025))



"""import random
print(random.randint(10,20))





x=input("enter any char")
print(ord(x))"""



"""x=int(input("enter last number"))
sum=0
if x<0:
    print("error")
else:
    
    while x>0:
        sum=sum+x
        x=x-1
    print(sum)"""
"""import calendar
yr=2024


print(calendar.prcal(2025))
  
import calendar
print(calendar.isleap(2024))"""


"""my_list=[]
num=int(input("enter total number of items"))
for i in range(num):
    item=int(input("enter any thing"))
    my_list.append(item)
    my_list.sort()
print( "greatest number is ",max(my_list))
print("smallest number is ",min(my_list))
b=1
for i in my_list:
    b=b*i
print(b)"""





"""x=int(input("enter first number"))
y=int(input("enter second number"))
for i in range(x,y+1):
    num=i
    temp=num
    sum=0
    while num>0:
        rem=num%10
        sum=sum+(rem**3)
        num=num//10
    if temp==sum:
        print(temp," ")"""
        



#how to obtain armstrong number
"""x=int(input("enter number"))
y=int(input("enter number"))
for i in range(x,y+1):
    arm=i
    sum=0
    while i>0:
        rem=i%10
        sum=sum+(rem**3)
        i=i//10
    if sum==arm:
        print(arm," ")"""



"""num=int(input("enter any number"))
sum=0
while num>0:
    rem=num%10
    sum=sum+rem
    num=num//10
print(sum)"""

"""def rev(a):
    while a>0:
        b=a%10
        print(b,end="")
        a=a//10
a=int(input("enter any nummber"))
rev(a)"""



    
"""def pow(num,power):
    if power==0:
        return 1
    else:
        return (num**power)
num=int(input("enter the number"))
power=int(input("enter the number"))
print(pow(num,power))"""



"""a=int(input("enter any number"))
b=int(input("enter any number"))
c=1
while b>0:
    c=c*a
    b=b-1
print(c)"""


"""a=0
b=1
c=0
while c<100:
    print(c,end="    ")
    a=b
    b=c
    c=a+b"""

"""a=int(input("enter any number"))
b=0
d=a
c=0

while a>0:
    b=a%10
    c=c*10+b
    
    a=a//10
if c==d:
    print("pallindrom")
else:
    print("not pallindrom")"""
    

"""a=int(input("enter  number"))
b=int(input("enter  number"))
print(a,b)
a,b=b,a
print(a,b)"""
"""sum=0
for i in range (5):
    num=int(input("enter number"))
    sum=sum+num
print(sum)"""


"""string="google.com"
char_count={}
for char in string:
    if char in char_count:
        char_count[char]+=1
    else:
        char_count[char]=1
print(char_count)

    
string="google.com"
char_count={}
for char in string:
    char_count[char]=char_count.get(char,0)+1
print(char_count)"""


from datetime import date
m=int(input("enter month"))
d=int(input("enter date"))
weeks={1:"monday",2:"tues",3:"wed",4:"thrus",5:"fri",6:"sat",7:"sun"}
w=date.isoweekday(date(2020,m,d))
print(weeks[w])
    
    


          
    











    
    







