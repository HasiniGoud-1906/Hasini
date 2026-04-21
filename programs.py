def add(a,b):
    return(a+b)
def sub(a,b):
    return(a-b)
def mul(a,b):
    return(a*b)
def div(a,b):
    return(a/b)
def floor(a,b):
    return(a//b)
def mod(a,b):
    return(a%b)
def expo(a,b):
    return(a**b)
a=int(input("enter num1:"))
b=int(input("enter num2:"))
res=input("enter your operator:")
if res=="add":
    c=add(a,b)
    print(c)
elif res=="sub":
    c=sub(a,b)
    print(c)
elif res=="mul":
    c=mul(a,b)
    print(c)
elif res=="div":
    c=div(a,b)
    print(c)
elif res=="floor":
    c=floor(a,b)
    print(c)
elif res=="mod":
    c=mod(a,b)
    print(c)
elif res=="expo":
    c=expo(a,b)
    print(c)
else:
    print("invalid operator")

