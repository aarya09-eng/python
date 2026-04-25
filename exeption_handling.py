'''
    ***EXCEPTION HANDLING***

The try block lets you test a block of code for errors.

The except block lets you handle the error.

The else block lets you execute code when there is no error.

The finally block lets you execute code, regardless of the result of the try- and except blocks.

'''


try:
    print(b)
except:
    print("An exeption error")

try:
    print(x)
except:
    print("an exeption error")
else:
    print("nothing went wrong")

x = 10
try:
    print(x)
except:
    print("an exeption error")
else:
    print("nothing went wrong")

try:
    b = 10
    print("the value b = ",b)
except:
    print("something went wrong")
else:
    print("nothing went wrong")

try:
    print(x)
except:
    print("something went wrong")
finally:
    print("the 'try' block executed")

try:
    a = 10
    print("the value of a = ",a)
except:
    print("something went wrong")
else:
    print("nothing went wrong")
finally:
    print("the try block executed")

a = 10
b = 0

try:
    c = a/b
    print(c)
except:
    print("donot put zero at denominator")

a = int(input("enetr the value of a = "))
b = int(input("enetr the value of b = "))

try:
    c = a/b
    print(c)
except:
    print("donot put zero at denominator")
else:
    print("nothing went wrong")
finally:
    print("the try block was executed")


try:
    a = int(input("enetr the value of a = "))
    b = int(input("enetr the value of b = "))
    c = a/b
    print(c)
except:
    print("donot put zero at denominator")
else:
    print("nothing went wrong")
finally:
    print("the try block was executed")


