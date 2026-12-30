a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
c=int(input("Enter another number: "))

if a>b and a>c:
    print("a is maximum")   
elif a<b and b>c:
    print("b is maximum")
else:
    print("c is maximum")
