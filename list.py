'''
Lists are used to store multiple items in a single variable.
List items are ordered, changeable, and allow duplicate values.
List items are indexed, the first item has index [0], the second item has index [1] etc.
'''

# creating an list

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

print(a)

list1 = ["apple","mango","cheery","kiwi"]
list2 = [12,54,73,98,67]
list3 = [43.7,87.5,56.8,98.76]
list4 = [True, False, False]

print(list1)
print(type(list2))
print(len(list3))
print(len(list4))

thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist)

# indexing an list

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

print(a[4])
print(a[-3])
print(a[1:])
print(a[2:5])
print(a[:6])
print(a[::3])
print(a[::-1])
print(a[-2:-8])

# in and not in operator 

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

if "cheery" in a:
    print("Yes, cheery is present")
else:
    print("no,cheery is not present")


print("new" in a)
print("new" not in a)
print("apple" in a)
print("appl" not in a)

# change list items

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

a[2] = "new word"
print(a)

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

a[2:5] = ["remove",100]
print(a)

a = ["apple","mango","cheery","banana","kiwi"]

a.sort(reverse=True)
print(a)

# Adding items to a list

a = ["apple","mango","cheery","banana","kiwi"]

a.append("new item")
print(a)

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

a.insert(3,"insert at 3")
print(a)

# removing item from list

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

a.remove("mango")               # The remove() method removes the specified item.
print(a)

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

a.pop()                # The pop() method removes the specified index or the last item. 
a.pop(3)
print(a)

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

del a[2]               #The del keyword also removes the specified index:
print(a)

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

del a           #The del keyword can also delete the list completely.
print(a)

# looping through a list

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

for i in a:
    print(i)

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

for i in range(len(a)):
    print(a[i])

a = ["apple","mango",45,"cheery",56.4,"banana",23,"kiwi"]

i = 0
while i<len(a):
    print(a[i])
    i += 1

# list comprehension

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)

print(newlist)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x for x in fruits if "a" in x]

print(newlist)

# sort list

a = ["apple","mango","cheery","banana","kiwi"]

a.sort()
print(a)

thislist = [100, 50, 65, 82, 23]

thislist.sort()
print(thislist)

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)

# copy list

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]

new = thislist.copy()
print(new)

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]

newlist = list(thislist)
print(newlist)

thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)

# join two list

list1= ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list2.extend(list1)
print(list2)

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list1.append(list2)
print(list1)

'''
append()	Adds an element at the end of the list
clear()	Removes all the elements from the list
copy()	Returns a copy of the list
count()	Returns the number of elements with the specified value
extend()	Add the elements of a list (or any iterable), to the end of the current list
index()	Returns the index of the first element with the specified value
insert()	Adds an element at the specified position
pop()	Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	Sorts the list
'''