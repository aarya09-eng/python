x = lambda a: a +10

print(x(2))

x = lambda a: print("the value of a = ",a)

print(x(22))

x = lambda a,b: a + b

print(x(2,3))

x = lambda a,b,c: a+b+c

print(x(2,3,4))

def fun1(n):
    return lambda a: a*n

double = fun1(2)
print(double(5))

def fun1(n):
    return lambda a : a*n

mydoubler = fun1(2)
mytripler = fun1(3) 

print(mydoubler(10))
print(mytripler(10))