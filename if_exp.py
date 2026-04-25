# greater than 100

num = int(input("enetr the number = "))

if num>100:
    print("greater than 100")
elif num<100:
    print("smaller than 100")
else:
    print("Invalid choice")

# age eligiblity 

age = int(input("enetr the age = "))

if age>18:
    print("Eligible for voting")
elif age<18:
    print("Not eligible for voting")
else:
    print("invalid input")

# odd or even

num = int(input("enetr the number = "))

if num%2 == 0:
    print("Even number")
else:
    print("Odd number")

# uppercase and lowercase

ch = input("enetr the character = ")

if ch >= 'a' and ch<= 'z':
    print("Lowercase letter")
elif ch >= 'A' and ch<= 'Z':
    print("Uppercase letter")
else:
    print("invalid input")

# divisible by 7 and 5 

num = int(input("enetr the number = "))

if num%5==0 and num%7==0:
    print("divisible by both 5 and 7")
else:
    print("not divisible by 7 and 5") 

# check whether it is vowel or not

ch = input("enetr the character = ")

if ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U' or ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
    print("vowel")
else:
    print("not a vowel")

# leap year

year = int(input("enter the year = "))

if year%4 ==0 and year%400 == 0:
    print("Leap year")
else:
    print("not a leap year")

# digits in the number 

num = int(input("enetr the number = "))

if num>=0 and num<=9:
    print("single digit number")
elif num>=10 and num<=99:
    print("double digit number")
elif num>=100:
    print("three digit number")

# biggest and smallest among three numbers 

a = int(input("enetr the first number = "))
b = int(input("enetr the second number = "))
c = int(input("enetr the third number = "))

if a>b and a>c:
    print(" ",a ,"is the largest number")
elif b>a and b>c:
    print(" ",b ,"is the largest number")
elif c>a and c>b:
    print(" ",c ,"is the largest number")

if a<b and a<c:
    print(" ",a ,"is the smallest number")
elif b<a and b<c:
    print(" ",b ,"is the smallest number")
elif c<a and c<b:
    print(" ",c ,"is the smallest number")

# traingle type

a = int(input("enetr the first side = "))
b = int(input("enetr the second side = "))
c = int(input("enetr the third side = "))

if a==b or b==c:
    print("Isoscales traingle")
elif a==b and b==c:
    print("Equirateral traingle")
elif a*a==b*b+c*c or b*b==a*a+c*c or c*c==b*b+a*a:
    print("Right angled traingle")
else:
    print("scalane traingle")

# conditions for age 

age = int(input("enetr the age = "))

if age<12:
    print("still a child")
elif age<21:
    print("enjoy life teenagers")
elif age<40:
    print("you are responsible adult")
elif age<70:
    print("respected senior citizen")
elif age>70:
    print("enough on earth,better check out")
else:
    print("invalid input")

# positive/negative or odd/even

print("1.positive/negative")
print("2.odd/even")
choice = int(input("enetr the choice: "))

n = int(input("enetr the number = "))

if choice == 1:
    if n > 0:
        print("positive number")
    elif n < 0:
        print("negative number")
elif choice == 2:
    if n%2 == 0:
        print("even number")
    elif n%2 != 0:
        print("odd number")
else:
    print("invalid input")

