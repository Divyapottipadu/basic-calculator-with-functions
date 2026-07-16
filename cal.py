def addition(a,b):
    return (a+b)
def subtract(a,b):
    return (a-b)
def multiply(a,b):
    return(a*b)
def divide(a,b):
    if b==0:
        return "invalid value"
    else:
        return (a/b)
def power(a,b):
    return (a**b)
n1=int(input("enter option1:"))
n2=int(input("enter option2:"))
print("select option:")
s=int(input())
print("1.addition()")
print("2.subtraction()")
print("3.multiplication()")
print("4.divide()")
print("5.power()")
if s==1:
    print(addition(n1,n2))
elif s==2:
    print(subtract(n1,n2))
elif s==3:
    print(multiply(n1,n2))
elif s==4:
    print(divide(n1,n2))
elif s==5:
    print(power(n1,n2))

