# print numbers from 1 to 20

i = 0
while i<=20:
    print(i)
    i += 1 

# print numbers from 20 to 1

i = 20
while i>=1:
    print(i)
    i -= 1

# print all even numbers 

i = 1
while i <= 20:
    if i%2 == 0:
        print(i)
    i += 1 

# print all odd numbers 

i = 1
while i <= 20:
    if i%2 != 0:
        print(i)
    i += 1

# print all even numbers without using if statement 

i = 0
while i <= 20:
    i += 2
    print(i)

# print all odd numbers without using if statement 

i = 1
while i <= 20:
    print(i)
    i += 2

# print multipliaction table of the given user input

n = int(input("enetr the number = "))

i = 1
while i <= 10:
    print(" ",n,"* ",i," = ",n*i)
    i += 1

# print numbers between given range 

s = int(input("enetr the start = "))
e = int(input("enetr the end = "))

i = s
while i <= e:
    print(i)
    i += 1

# print the reverse of a given number 

n = int(input("enter the number = "))

rev = 0

while n != 0:
    rem = n%10
    rev = rev*10+rem
    n = n//10
print("the reverse of the number = ",rev)

# print sum of the digits

n = int(input("enter the number = "))

sum = 0
digit = 0

while n != 0:
    digit = n%10
    sum = sum + digit
    n = n//10
print("the sum of all numbers = ",sum)

# accept a name and print it as many times as the user demand 

name = input("enetr the name = ")
n = int(input("enetr how many times you want print the name = "))

i = 0
while i <= n:
    print(name)
    i += 1 

# continue statement

i = 1
while i<10:
    i += 1
    if i == 6:
        continue
    print(i)

# break statement

i = 1
while i<10:
    i += 1
    if i == 6:
        break
    print(i)

'''

*FOR LOOP WITH RANGE 

for i in range(start,end,increment/decrement):
      //print
'''

# print numbers from 1 to 10

for i in range(1,10+1,1):         # 10+1 includes the value 10 too without +1 it will stop at 9
    print(i)

# print numbers in reverse

for i in range(10,0,-1):
    print(i)

# print even numbers 

for i in range(2,20,2):
    print(i)

# print odd number

for i in range(1,20,2):
    print(i)

# print multiplication table

n = int(input("enetr the number =  "))

for i in range(1,10+1,1):
    print(" ",n,"* ",i,"= ",i*n)

# enetr the start and end from user and print the numbers in the range

s = int(input("enetr the start number =  "))
e = int(input("enetr the end number =  "))

for i in range(s,e,1):
    print(i)


# print the reverse of a given number 

n = int(input("enetr the number =  "))
rev = 0

for i in range(1,3,1):
    if n > 0:
        rem = n%10
        rev = rev*10+rem
        n = n//10
    print(rev)

# print sum of digits of number

n = int(input("enetr the number =  "))
sum = 0
digit = 0

for i in range(1,4,1):
    if n!=0:
        digit = n%10
        sum = sum+digit   
        n = n//10
    print(sum)

# print number as many times as the user demand 

name = input("enter the name = ")
n = int(input("enetr the number =  "))

for i in range(1,n+1,1):
    print(name)

# continue statement in for loop

for i in range(1,10+1,1):
    if i == 6:
        continue
    print(i)

# break statement in for loop

for i in range(1,10,1):
    if i == 6:
        break
    print(i)

# print fibonacci series of number

n = int(input("enetr the no of fibonnaci series you want:"))

a = 0
b = 1

print("the fibonnaci series = ")
for i in range(n):
    print(a)
    c = a+b
    a = b
    b = c

# print all prime numbers from 1 to 50

for num in range(1,51):
    if num > 1:
        for i in range(2,num):
            if num %i == 0:
                break
        else:
                print(num)

'''
    STAR PATTERN
'''

#   *
#   * * 
#   * * *
#   * * * *

for i in range(1,5):
    for j in range(1,i+1):
        print("* ",end="")
    print(" ")


#       * 
#     * *
#   * * *
# * * * * 

for i in range(5):     # wrong corrrect layter
    for j in range(1,i+1):
        print()
    print("*",j,end="")

#   * * * *
#   * * *
#   * *
#   *

for i in range(5,0,-1):
    for j in range(i):
        print("* ",end="")
    print()


#   *
#   * * 
#   * * *
#   * * * *
#   * * * *
#   * * *
#   * *
#   *

for i in range(1,5):
    for j in range(1,i):
        print("* ",end="")
    print()

for i in range(5,0,-1):
    for j in range(i):
        print("* ",end="")
    print()

#   1
#   1 2 
#   1 2 3
#   1 2 3 4

for i in range(1,5):
    for j in range (i):
        print(" ",i,end ="")
    print()

 
#   1
#   2 2 
#   3 3 3
#   4 4 4 4

for i in range(1,5):
    for j in range(1,i+1):
        print(" ",i,end="")
    print(" ")

#   1
#   2 3
#   4 5 5
#   7 8 9 10

n = 1

for i in range(1,5):
    for j in range(1,i+1):
        print(n,end=" ")
        n +=1 
    print()

#   1 2 3 4
#   1 2 3
#   1 2
#   1

for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

'''
        ASSIGMENT QUESTIONS FOR LOOPING
'''

# print no from 1 to 10 using for loop

for i in range(1,11,1):
    print(i)

# print all even no from 1 to 30

for i in range(1,30):
    if i %2 == 0:
        print(i)

i = 1
while i<=30:
    if i%2 == 0:
        print(i)
    i += 1

# program to print sum of all numbers from 1 to 100

sum = 0
for i in range(1,101):
    sum = sum + i

print(sum)


# find thr first 5 numbers divisible by 3 using for loop and break after 5 numbers 

count = 0

for i in range(1,100):
    if i%3 == 0:
        print(i)
        count+=1
        if count == 5:
            break
        else:
            print("first five numbers divisible by 3")