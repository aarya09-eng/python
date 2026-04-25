#swapping without third variable

a = int(input("enetr the first number = "))
b = int(input("enetr the second number = "))

print("Before swapping")
print("a = ",a)
print("b = ",b)

a = a+b
b = a-b
a = a-b

print("After swapping")
print("a = ",a)
print("b = ",b)
