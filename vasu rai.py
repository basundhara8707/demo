#WAP for askig three fav movie from user  and store them in list 
"""a=input("enter ur 1st fav movie")
b=input("enter ur 2nd fav movie")
c=input("enter ur 3rd fav movie")
x=[a,b,c]
print(x)"""
#another method for this question is
"""a=[]
mov1=input("enter ur movie")
a.append(mov1)
mov2=input("enter ur movie")
a.append(mov2)
mov3=input("enter ur movie")
a.append(mov3)
print(a)"""




"""a=0
while a<20:
    a=a+1
    print(a)"""
"""a=int(input("enter any number "))
b=0
while b<10:
    b=b+1
    print(a*b)"""
"""a=int(input("enter any number"))
if a%2==0:
    print("even number")
else:
    print("odd number")"""

"""a=int(input("enter a number"))
b=int(input("enter a number"))
if a>b:
    print("a is greater ")
else:
    print("b is greater")

a=int(input("enter any number"))"""

"""a=20
a+=10
print(a)
a=20
a-=10
print(a)
a=20
a*=10
print(a)
a=20
a%=10
print(a)
a=20
a//=10
print(a)"""
#and operator
"""a=90
b=40
print(a and b )# AND opertaor give last value


#other example of and operator
a=True
b=True
print(a and b )


#one more example of and operator 
a=False
b=True
print(a and b )


#example of or operator
a=False
b=True
c=False
d=False
print(a or b or c or d)


a=30
b=10
print(a or b)
#one more example of or operator
a=30
b=40
print((a>b)or(a<=b))"""

#q="apna"
#print(len(q))
a=str(1234)
print(len(a))
b=a+"  "
print(b)
print(len(b))
"""a="you are the best girl that i have ever meet"
m=a.replace("i","o")
print(m)"""
#WAP to input  name of user and tell about length 
"""a=input("enter your name")
print(len(a))"""
"""a="my name is  varsha"
if(len(a))>20:
    print("true")
else:
    print("false")"""
#WAP for grading system
"""a=int(input("enter your marks"))
if a>=90:
    print("grade is =A")
elif a>=80:
    print("grade is =B")
elif a>=70:
    print("grade is =C")
else:
    print("grade is =D")"""
    
"""a=int(input("enter 1st number"))
b=int(input("enter 2nd number"))
c=int(input("enter 3rd number"))
if a>=b and a>=c:
    print("largest vale is ",a)
elif b>=a and b>=c:
    print("largest value is",b)
elif c>=a and c>=b:
    print("largest value is",c)


a=int(input("enter 1st number"))
b=int(input("enter 2nd number"))
c=int(input("enter 3rd number"))
d=int(input("enter 4th number"))
if a>=b and a>=c and a>=d:
    print("largest value is ",a)
elif b>=a and b>=c and b>=d:
    print("largest value is",b)
elif c>=a and c>=b and c>=d:
    print("largest value is",c)"""

"""a=range(int(input("enter any number")))
for i in a:
    print("My name is abcd.")"""
    
"""a=int(input("enter no of times"))
while a>0:
    print("vasu",end="")
    a=a-1"""
#WAP for factorial of inputed number 
"""b=1
def fact(a):
    global b
    if a>1:
        b=b*a
        fact(a-1)
        return(b)
    
a=int(input("enter number>>>"))
print(fact(a))"""


#WAP for reversing a inputed number
"""b=0
def rev(a):
    b=a%10
    print(b)
    a=a//10
    if a>1:
        rev(a)
a=int(input("enter any number"))
rev(a)"""
#wap for sum of digit of inputed number 

"""def findSum(a):
    if a == 0:
        return(0)

    else:
        return(int(a% 10) + findSum(a // 10))
a=int(input("enter number"))
print(findSum(a))"""
#WAP for sum of digit of inputed number 
"""b=0;c=0
def sum(a):
    global b,c
    if a>0:
        b=a%10
        c=b+c
        a=a//10
        if a>0:
            sum(a)
            return(c)
a=int(input("enter number for sum" ))
print(sum(a))"""
"""b=1;c=0
def febo():
    global b,c
    print(c,end=" ")
    a=b
    b=c
    c=a+b
    if c<100:
        febo()
        return
febo()"""



"""a=input("enter any number")
b=input("enter any number")
c=input("enter any number")
x=[a,b,c]
d=input("enter any number")
e=input("enter any number")
f=input("enter any number")
y=[d,e,f]
if x==y:
    print("number is pallindrome")
else:
    print("number is not pallindrome")"""



"""x=[1,2,2,"y"]
y=x.copy()
y.reverse()
if y==x:
    print("pallindrome")
else:
    print("not pallindrome")"""
    


"""x="python"
for i in x:
    print(i,end=",")"""
"""x=["yesterday","today's","tomorrow's"]
y=["temperature"]
for i in x:
    if i[0].lower()!="y":
        for j in y :
            print(j,end=" ")"""
"""n=eval(input("enter ny number"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i*j,end=" ")
    print()"""

"""a=[]
b=int(input("enter  total number of movies"))
for i in range(b):
    movie=input("enter movie name")
    a.append(movie)
print(a)"""
import math
a=float(input("enter one side"))
b=float(input("enter second side"))
c=math.sqrt(a**2+b**2)
print("third side is =",c)








  
  

