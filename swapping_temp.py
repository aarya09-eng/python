#swapping using third variable

a = int(input("Enetr the first number = "))
b = int(input("Enetr the second number = "))

print("\nBefore swapping")
print("a = ",a)
print("b = ",b)

temp = a
a = b
b = temp

print("After swapping")
print("a = ",a)
print("b = ",b)

print("a = ",a," b =",b)