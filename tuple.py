'''
Tuples are used to store multiple items in a single variable.

Tuple is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, and Dictionary, all with different qualities and usage.

A tuple is a collection which is ordered and unchangeable.

Tuples are written with round brackets.
'''

# creating an tuple 

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

print(txt)
print(type(txt))

# accesing elements of the tuple 

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

print(txt[1])
print(txt[4])
print(txt[-2])


# slicing an tuple
 
txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45) 

print(txt[1:])
print(txt[:6])
print(txt[1:4])
print(txt[::3])
print(txt[2:8:2])
print(txt[:-4])
print(txt[-2:-7:-1])
print(txt[::-1])

# in and not in keyword 

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

print("apple" in txt)
print("fruit" in txt)

print("apple" not in txt)
print("fruit" not in txt)

# change tuple items 

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

txt = list(txt)
txt.append("new word")
txt = tuple(txt)
print(txt)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

txt = list(txt)
txt[3] = "new three"
txt = tuple(txt)
print(txt)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

txt = list(txt)
txt[1:5] = "new"
txt = tuple(txt)
print(txt)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

txt = list(txt)
txt.remove("cheery")
txt = tuple(txt)
print(txt)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

txt = list(txt)
del txt
txt = tuple(txt)
print(txt)

# remove items from tuple

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

txt = list(txt)
txt.remove('apple')
txt = tuple(txt)
print(txt)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

txt = list(txt)
txt.pop()
txt = tuple(txt)
print(txt)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

txt = list(txt)
txt.pop(4)
txt = tuple(txt)
print(txt)

# looping through a tuple

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

for i in txt:
    print(i)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

for i in range(len(txt)):
    print(txt[i])

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

i = 0
while i < len(txt):
    print(txt[i])
    i += 1

# unpacking a tuple

txt = ("apple","banana","kiwi")

(a,b,c) = txt

print(a)
print(b)
print(c)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

(a,b,*c) = txt

print(a)
print(b)
print(c)

txt = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

(a,*b,c) = txt

print(a)
print(b)
print(c)

# joining two tuples

t1 = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)
t2 = ("orange","melon",45,"grapes","papaya",34,"watermelon",56.78)

t3 = t1+t2
print(t3)

t1 = ("apple","banana",54,"cheery","mango",74,"kiwi",67.45)

new = t1*5
print(new)

'''
count()	Returns the number of times a specified value occurs in a tuple
index()	Searches the tuple for a specified value and returns the position of where it was found
'''