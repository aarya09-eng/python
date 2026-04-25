# greatest number 

a = int(input("enetr the first number = "))
b = int(input("enetr the second number = "))
c = int(input("enetr the third number = "))

if a>b:
    if a>c:
        print("A is greatest among all")
    else:
        print("C is Greatest among all") 
elif b>c:
    print("B is greatest among all")
else:
    print("C is greatest among all")

# greatest number using and operator 

a = int(input("enetr the first number = "))
b = int(input("enetr the second number = "))
c = int(input("enetr the third number = "))

if a>b and a>c:
    print("A is the largest ")
elif b>c and b>a:
    print("B is the largest")
elif c>a and c>b:
    print("C is the largest")
elif a==b and b==c:
    print("all are equal")
else:
    print("Two are equal")