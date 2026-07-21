def greatest(a,b,c):
    if a>b and a>=c:
        return a
    elif b>=c:
        return b
    else:
        return c
x=int(input("Enter first Number:"))
y=int(input("Enter second Number:"))
z=int(input("Enter third Number:"))
print("Greatest Number =", greatest(x,y,z))
